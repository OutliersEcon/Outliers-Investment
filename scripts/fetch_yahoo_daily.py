#!/usr/bin/env python3
"""Fetch Yahoo Finance daily OHLC, including adj_close, into JSONL.

Decay reports use adj_close. Yahoo revises earlier adj_close after a dividend
or distribution, so each run re-downloads the full history and refreshes
adj_close on every stored date. A bar whose close is still null is skipped,
so a previously stored completed day is kept.
"""
from __future__ import annotations

import argparse
import json
import ssl
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import ARCHIVE_ONLY_SYMBOLS, ETF_GROUPS, all_yahoo_symbols, symbol_to_filename  # noqa: E402

UA = "Mozilla/5.0 (compatible; OutliersTrueDecay/1.0; +https://github.com/OutliersEcon/Outliers-Investment)"


def yahoo_chart(symbol: str, period1: int, period2: int) -> dict:
    params = urllib.parse.urlencode(
        {
            "period1": period1,
            "period2": period2,
            "interval": "1d",
            "events": "div|split",
            "includeAdjustedClose": "true",
        }
    )
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(symbol)}?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def bars_from_chart(payload: dict) -> list[dict]:
    result = (payload.get("chart") or {}).get("result") or []
    if not result:
        err = (payload.get("chart") or {}).get("error")
        raise RuntimeError(f"Yahoo chart error: {err}")
    r0 = result[0]
    ts = r0.get("timestamp") or []
    quote = ((r0.get("indicators") or {}).get("quote") or [{}])[0]
    adj = ((r0.get("indicators") or {}).get("adjclose") or [{}])[0]
    closes = quote.get("close") or []
    opens = quote.get("open") or []
    highs = quote.get("high") or []
    lows = quote.get("low") or []
    vols = quote.get("volume") or []
    adjc = adj.get("adjclose") or [None] * len(ts)
    out = []
    for i, t in enumerate(ts):
        c = closes[i] if i < len(closes) else None
        if c is None:
            continue
        day = datetime.fromtimestamp(t, tz=timezone.utc).strftime("%Y-%m-%d")
        out.append(
            {
                "date": day,
                "open": opens[i] if i < len(opens) else None,
                "high": highs[i] if i < len(highs) else None,
                "low": lows[i] if i < len(lows) else None,
                "close": c,
                "adj_close": adjc[i] if i < len(adjc) else None,
                "volume": vols[i] if i < len(vols) else None,
                "source": "yahoo",
            }
        )
    # de-dupe by date keeping last
    by = {}
    for row in out:
        by[row["date"]] = row
    return [by[k] for k in sorted(by)]


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def merge_by_date(existing: list[dict], new_rows: list[dict]) -> list[dict]:
    by = {r["date"]: r for r in existing}
    for r in new_rows:
        by[r["date"]] = r
    return [by[k] for k in sorted(by)]


def fetch_symbol(symbol: str, data_dir: Path, full: bool = False) -> dict:
    path = data_dir / symbol_to_filename(symbol)
    existing = load_jsonl(path)
    now = int(datetime.now(tz=timezone.utc).timestamp())
    # Always pull the full history. adj_close for earlier dates changes when
    # Yahoo applies a later distribution, and a 40-day window would leave the
    # older adj_close on the previous adjustment basis.
    period1 = int(datetime(2000, 1, 1, tzinfo=timezone.utc).timestamp())
    _ = full  # --full is kept for compatibility; incremental mode now does the same.
    payload = yahoo_chart(symbol, period1, now + 86400)
    new_rows = bars_from_chart(payload)
    merged = merge_by_date(existing, new_rows)
    changed = merged != existing
    if changed:
        write_jsonl(path, merged)
    return {
        "symbol": symbol,
        "path": str(path.relative_to(ROOT)),
        "rows": len(merged),
        "first": merged[0]["date"] if merged else None,
        "last": merged[-1]["date"] if merged else None,
        "changed": changed,
        "fetched": len(new_rows),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true", help="Re-download from 2000-01-01")
    ap.add_argument("--symbol", action="append", default=[], help="Only these Yahoo symbols")
    ap.add_argument("--sleep", type=float, default=0.35)
    args = ap.parse_args()
    data_dir = ROOT / "prices" / "data"
    symbols = args.symbol or all_yahoo_symbols()
    results = []
    errors = []
    warnings = []
    for i, sym in enumerate(symbols):
        try:
            r = fetch_symbol(sym, data_dir, full=args.full)
            results.append(r)
            print(json.dumps(r, ensure_ascii=False))
        except Exception as e:
            err = {"symbol": sym, "error": str(e)}
            if sym in ARCHIVE_ONLY_SYMBOLS and not args.symbol:
                # Archive-only symbols are not used by any report; keep the
                # existing file and do not fail the daily report update.
                err["archive_only_warning"] = True
                warnings.append(err)
            else:
                errors.append(err)
            print(json.dumps(err, ensure_ascii=False), file=sys.stderr)
        if i + 1 < len(symbols):
            time.sleep(args.sleep)
    summary = {
        "ok": len(results),
        "errors": len(errors),
        "changed": sum(1 for r in results if r.get("changed")),
        "error_detail": errors,
        "archive_warnings": warnings,
    }
    print("SUMMARY", json.dumps(summary, ensure_ascii=False))
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
