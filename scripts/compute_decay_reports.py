#!/usr/bin/env python3
"""Compute True Decay reports.

Formula and period rules match Apps Script decay.gs / report.gs.
Prices are Yahoo adj_close (split- and distribution-adjusted), not close.
If a fund changed its daily leverage multiple, each daily step uses the
multiple that was in effect on the ending date of that step.
A report page lists the fund's leverage changes only when a change falls
inside the periods shown on that page.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import ETF_GROUPS, symbol_to_filename  # noqa: E402


def calculate_decay(start_u, end_u, start_l, end_l, leverage):
    if None in (start_u, end_u, start_l, end_l):
        return None
    if start_u == 0 or end_u == 0 or start_l == 0:
        return None
    return end_l * (start_u / end_u) ** leverage / start_l - 1


def fmt_pct(decay: float) -> str:
    s = f"{decay * 100:.4f}"
    return (("+" if decay >= 0 else "") + s + "%")


def load_price_series(data_dir: Path, symbol: str) -> dict[str, float]:
    path = data_dir / symbol_to_filename(symbol)
    if not path.exists():
        raise FileNotFoundError(path)
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        c = row.get("adj_close")
        if c is None:
            continue
        out[row["date"]] = float(c)
    return out



def leverage_schedule(group: dict, asset_index: int) -> list[tuple[str | None, float]]:
    """Leverage history of one asset as [(first day the ratio applies, ratio), ...].

    The first entry starts at None (the beginning of the data).
    Each later date is the first day whose daily step (ending on that date)
    uses the new ratio.
    """
    current = group["leverage_ratios"][asset_index]
    history = (group.get("leverage_history") or {}).get(asset_index)
    if history:
        sched = [(d, float(v)) for d, v in history]
        if sched[-1][1] != float(current):
            raise ValueError(
                f"{group['name']} asset {asset_index}: leverage_history ends at "
                f"{sched[-1][1]} but leverage_ratios says {current}"
            )
        return sched
    before = (group.get("leverage_before") or {}).get(asset_index)
    if before:
        old, change = before
        return [(None, float(old)), (change, float(current))]
    return [(None, float(current))]


def leverage_on(group: dict, asset_index: int, day: date) -> float:
    """Daily leverage in effect on `day`, the ending date of a step."""
    lev = None
    iso = day.isoformat()
    for start, value in leverage_schedule(group, asset_index):
        if start is None or iso >= start:
            lev = value
        else:
            break
    return lev


def leverage_changes(group: dict, asset_index: int) -> list[tuple[str, float, float]]:
    """Every change as (first day with the new ratio, old ratio, new ratio)."""
    sched = leverage_schedule(group, asset_index)
    out = []
    for (prev_start, prev), (start, new) in zip(sched, sched[1:]):
        if new != prev:
            out.append((start, prev, new))
    return out


def period_decay(rows, i0: int, i1: int, asset_index: int, group: dict):
    """Decay from rows[i0] to rows[i1].

    With a constant leverage this is the original formula.
    If leverage changes inside the window, the benchmark is the product of
    each daily underlying move raised to the leverage in effect that day.
    """
    start = rows[i0]
    end = rows[i1]
    levs = [leverage_on(group, asset_index, rows[i][0]) for i in range(i0 + 1, i1 + 1)]
    if not levs:
        return None
    if any(x != levs[0] for x in levs):
        bench = 1.0
        for i in range(i0 + 1, i1 + 1):
            prev_u = rows[i - 1][1]
            cur_u = rows[i][1]
            if prev_u == 0 or cur_u == 0:
                return None
            bench *= (cur_u / prev_u) ** leverage_on(group, asset_index, rows[i][0])
        start_l = start[asset_index + 1]
        end_l = end[asset_index + 1]
        if start_l == 0 or bench == 0:
            return None
        return (end_l / start_l) / bench - 1
    return calculate_decay(
        start[1], end[1], start[asset_index + 1], end[asset_index + 1], levs[0]
    )


def asset_indices(group: dict) -> list[int]:
    """Asset positions in a group: [1, 2], or [1] for a group with one ETF."""
    return list(range(1, len(group["yahoo"])))


def join_group(data_dir: Path, group: dict) -> list[tuple]:
    """Rows of (date, underlying, asset1[, asset2]) on common trading days."""
    maps = [load_price_series(data_dir, sym) for sym in group["yahoo"]]
    common = sorted(set.intersection(*[set(m) for m in maps]))
    rows = []
    for d in common:
        rows.append((datetime.strptime(d, "%Y-%m-%d").date(), *[m[d] for m in maps]))
    return rows


def last_of_period(rows, key):
    m = {}
    for row in rows:
        m[key(row[0])] = row
    return [m[k] for k in sorted(m)]


def last_of_month(rows):
    return last_of_period(rows, lambda d: (d.year, d.month))


def last_of_year(rows):
    return last_of_period(rows, lambda d: d.year)


def daily_lines(rows, asset_index, group, n=6):
    start = max(0, len(rows) - (n + 1))
    out = []
    for i in range(start + 1, len(rows)):
        dec = period_decay(rows, i - 1, i, asset_index, group)
        if dec is None:
            continue
        c = rows[i]
        label = f"{c[0].year}年{c[0].month}月{c[0].day}日"
        out.append(f"{label}: {fmt_pct(dec)}")
    return out


def index_of(rows, day):
    for i, row in enumerate(rows):
        if row[0] == day:
            return i
    raise KeyError(day)


def monthly_lines(rows, asset_index, group, n=6):
    months = last_of_month(rows)
    out = []
    for i in range(1, len(months)):
        p, c = months[i - 1], months[i]
        dec = period_decay(rows, index_of(rows, p[0]), index_of(rows, c[0]), asset_index, group)
        if dec is None:
            continue
        label = f"{c[0].year:04d}-{c[0].month:02d}"
        out.append(f"{label}: {fmt_pct(dec)}")
    return out[-n:]


def yearly_lines(rows, asset_index, group, n=6):
    years = last_of_year(rows)
    out = []
    for i in range(1, len(years)):
        p, c = years[i - 1], years[i]
        dec = period_decay(rows, index_of(rows, p[0]), index_of(rows, c[0]), asset_index, group)
        if dec is None:
            continue
        label = f"{c[0].year:04d}"
        out.append(f"{label}: {fmt_pct(dec)}")
    return out[-n:]


def displayed_window_start(rows, days=6, months=6, years=6):
    """Earliest date that a displayed period starts from.

    The page shows the last `days` daily steps, the last `months` monthly
    periods and the last `years` yearly periods. Each period starts at the
    close before its first step, so the window start is the earliest of
    those starting dates.
    """
    starts = []
    if len(rows) >= 2:
        starts.append(rows[max(0, len(rows) - (days + 1))][0])
    ms = last_of_month(rows)
    if len(ms) >= 2:
        first = max(1, len(ms) - months)
        starts.append(ms[first - 1][0])
    ys = last_of_year(rows)
    if len(ys) >= 2:
        first = max(1, len(ys) - years)
        starts.append(ys[first - 1][0])
    return min(starts) if starts else None


def fmt_lev(x: float) -> str:
    return f"{x:g}"


def leverage_change_notes(rows, asset_index, group, days=6, months=6, years=6) -> list[str]:
    """Notes for leverage changes inside the periods displayed on this page."""
    changes = leverage_changes(group, asset_index)
    if not changes or not rows:
        return []
    start = displayed_window_start(rows, days, months, years)
    last = rows[-1][0]
    notes = []
    for change, old, new in changes:
        d = datetime.strptime(change, "%Y-%m-%d").date()
        # Inside the displayed window: after its starting close, up to the last date.
        if start is not None and start < d <= last:
            notes.append(
                f"{d.year}年{d.month}月{d.day}日：每日槓桿由 {fmt_lev(old)} 倍改為 {fmt_lev(new)} 倍"
            )
    return notes


def format_markdown(
    asset_name: str, daily, monthly, yearly, days=6, months=6, years=6, lev_notes=None
) -> str:
    # Match Apps Script formatDecayReportAsMarkdown for a single-asset report
    lines = [
        f"# Decay Report for {asset_name}",
        "",
        f"## {asset_name}",
        "",
        f"### 1. 最近{days}個交易日嘅decay",
        "",
    ]
    for x in daily:
        lines.append(f"- {x}")
    lines += ["", f"### 2. 過去{months}個月嘅decay", ""]
    for x in monthly:
        lines.append(f"- {x}")
    lines += ["", f"### 3. 過去{years}年嘅decay", ""]
    for x in yearly:
        lines.append(f"- {x}")
    if lev_notes:
        lines += ["", "### 槓桿比率改動", ""]
        for x in lev_notes:
            lines.append(f"- {x}")
    lines += [
        "",
        "------------------------------",
        "This report was automatically generated by [Outliers Investment](https://outliersecon.github.io/Outliers-Investment/) decay analysis tools.",
        "",
        "如果你覺得呢啲資料有用，想支持我繼續改進呢個工具，可以[請我飲杯咖啡](https://buymeacoffee.com/outliersecon)☕🙏",
        "",
        "[回到報告列表](https://outliersecon.github.io/Outliers-Investment/reports/reports_public)",
        "",
        "[回到主頁](https://outliersecon.github.io/Outliers-Investment/)",
        "",
    ]
    return "\n".join(lines)


def telegram_text(group, rows, days=6, months=6, years=6) -> str:
    """Same wording as generateComprehensiveDecayReport (bull + bear)."""
    parts = []
    for asset_index in asset_indices(group):
        name = group["asset_names"][asset_index]
        d = "\n".join(daily_lines(rows, asset_index, group, days))
        m = "\n".join(monthly_lines(rows, asset_index, group, months))
        y = "\n".join(yearly_lines(rows, asset_index, group, years))
        parts.append(
            f"{name}：\n"
            f"------------------------------\n"
            f"1. 最近{days}個交易日嘅decay：\n{d}\n"
            f"2. 過去{months}個月嘅decay：\n{m}\n"
            f"3. 過去{years}年嘅decay：\n{y}\n"
            f"------------------------------"
        )
    return "\n\n".join(parts)


def build_reports_index(tickers: list[str]) -> str:
    lines = [
        "# True Decay 報告列表",
        "",
        "由 Yahoo Finance 日線（adj_close，分割及分派調整）自動計算。",
        "",
    ]
    for t in sorted(tickers):
        lines.append(f"- [{t}]({t})")
    lines += [
        "",
        "[回到主頁](https://outliersecon.github.io/Outliers-Investment/)",
        "",
    ]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Write reports/*.md")
    ap.add_argument("--telegram-dir", type=str, default="", help="Write telegram text dumps")
    args = ap.parse_args()
    data_dir = ROOT / "prices" / "data"
    reports_dir = ROOT / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    tickers = []
    meta = []
    for group in ETF_GROUPS:
        rows = join_group(data_dir, group)
        if len(rows) < 3:
            raise SystemExit(f"Insufficient joined rows for {group['name']}: {len(rows)}")
        meta.append(
            {
                "group": group["name"],
                "rows": len(rows),
                "first": rows[0][0].isoformat(),
                "last": rows[-1][0].isoformat(),
            }
        )
        if args.telegram_dir:
            tdir = Path(args.telegram_dir)
            tdir.mkdir(parents=True, exist_ok=True)
            (tdir / f"{group['name']}.txt").write_text(
                telegram_text(group, rows) + "\n", encoding="utf-8"
            )
        for asset_index in asset_indices(group):
            name = group["asset_names"][asset_index]
            daily = daily_lines(rows, asset_index, group)
            monthly = monthly_lines(rows, asset_index, group)
            yearly = yearly_lines(rows, asset_index, group)
            notes = leverage_change_notes(rows, asset_index, group)
            md = format_markdown(name, daily, monthly, yearly, lev_notes=notes)
            tickers.append(name)
            out_path = reports_dir / f"{name}.md"
            if args.write:
                prev = out_path.read_text(encoding="utf-8") if out_path.exists() else None
                if prev != md:
                    out_path.write_text(md, encoding="utf-8")
                    print(f"UPDATED {name}")
                else:
                    print(f"UNCHANGED {name}")
            else:
                print(f"OK {name} last={rows[-1][0]} daily0={daily[0] if daily else None}")
    if args.write:
        # Keep the existing public index layout (categories, leverage ratios, Telegram link).
        # Do not replace reports/reports_public.md on each daily run.
        print("KEPT reports_public.md")
    print("META", json.dumps(meta, ensure_ascii=False))


if __name__ == "__main__":
    main()
