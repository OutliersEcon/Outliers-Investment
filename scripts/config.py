"""ETF pair configs for True Decay. Keep leverage ratios identical to Apps Script data.gs."""

# Each group: sheet/group name, display names [underlying, bull, bear],
# Yahoo tickers [underlying, bull, bear], leverage [1, bull, bear].
ETF_GROUPS = [
    {
        "name": "TQQQ",
        "asset_names": ["Nasdaq 100", "TQQQ", "SQQQ"],
        "yahoo": ["^NDX", "TQQQ", "SQQQ"],
        "leverage_ratios": [1, 3, -3],
    },
    {
        "name": "QLD",
        "asset_names": ["Nasdaq 100", "QLD", "QID"],
        "yahoo": ["^NDX", "QLD", "QID"],
        "leverage_ratios": [1, 2, -2],
    },
    {
        "name": "SSO",
        "asset_names": ["SPY", "SSO", "SDS"],
        "yahoo": ["SPY", "SSO", "SDS"],
        "leverage_ratios": [1, 2, -2],
    },
    {
        "name": "UPRO",
        "asset_names": ["S&P 500", "UPRO", "SPXS"],
        "yahoo": ["SPY", "UPRO", "SPXS"],
        "leverage_ratios": [1, 3, -3],
    },
    {
        "name": "SOXL",
        "asset_names": ["SOXX", "SOXL", "SOXS"],
        "yahoo": ["SOXX", "SOXL", "SOXS"],
        "leverage_ratios": [1, 3, -3],
    },
    {
        "name": "USD",
        "asset_names": ["SOXX", "USD", "SSG"],
        "yahoo": ["SOXX", "USD", "SSG"],
        "leverage_ratios": [1, 2, -2],
    },
    {
        "name": "TNA",
        "asset_names": ["IWM", "TNA", "TZA"],
        "yahoo": ["IWM", "TNA", "TZA"],
        "leverage_ratios": [1, 3, -3],
    },
    {
        "name": "TMF",
        "asset_names": ["TLT", "TMF", "TMV"],
        "yahoo": ["TLT", "TMF", "TMV"],
        "leverage_ratios": [1, 3, -3],
    },
    {
        "name": "UGL",
        "asset_names": ["GLD", "UGL", "GLL"],
        "yahoo": ["GLD", "UGL", "GLL"],
        "leverage_ratios": [1, 2, -2],
    },
    {
        "name": "TSLL",
        "asset_names": ["TSLA", "TSLL", "TSDD"],
        "yahoo": ["TSLA", "TSLL", "TSDD"],
        "leverage_ratios": [1, 2, -2],
    },
    {
        "name": "CONL",
        "asset_names": ["COIN", "CONL", "CONI"],
        "yahoo": ["COIN", "CONL", "CONI"],
        "leverage_ratios": [1, 2, -1],  # CONI is -1 in live Apps Script; do not change
    },
    {
        "name": "YINN",
        "asset_names": ["FXI", "YINN", "YANG"],
        "yahoo": ["FXI", "YINN", "YANG"],
        "leverage_ratios": [1, 3, -3],
    },
    {
        "name": "TECL",
        "asset_names": ["XLK", "TECL", "TECS"],
        "yahoo": ["XLK", "TECL", "TECS"],
        "leverage_ratios": [1, 3, -3],
    },
    {
        # Both are +2x daily NVDA. Grouped so one telegram-cache file serves both.
        "name": "NVDL",
        "asset_names": ["NVDA", "NVDL", "NVDX"],
        "yahoo": ["NVDA", "NVDL", "NVDX"],
        "leverage_ratios": [1, 2, 2],
    },
]


# Symbols archived daily but NOT used by any published decay report yet.
# ^BCBCLI = Bloomberg Commodity Balanced WTI Crude Oil Index, the official
# benchmark of SCO / UCO. Yahoo only started serving it on 2026-12-22, so the
# archive begins there. Do not substitute USO. Stored as BCBCLI_index_daily.jsonl.
ARCHIVE_ONLY_SYMBOLS = [
    "^BCBCLI",
    # NYSE Semiconductor Index, the official benchmark of SOXL / SOXS.
    # ^ICESEMI = price return (daily history from 2025-10-23).
    # ^ICESEMIT = total return (Direxion names ICESEMIT as the target index).
    # ^ICESEMIN = net total return. Yahoo serves only the latest day for the
    # TR / NTR versions, so those archives start on 2026-12-22.
    # Stored as ICESEMI_index_daily.jsonl, ICESEMIT_index_daily.jsonl,
    # ICESEMIN_index_daily.jsonl. Not in ETF_GROUPS: published SOXL / SOXS
    # reports still use SOXX.
    "^ICESEMI",
    "^ICESEMIT",
    "^ICESEMIN",
]

def all_yahoo_symbols():
    seen = []
    for g in ETF_GROUPS:
        for s in g["yahoo"]:
            if s not in seen:
                seen.append(s)
    for s in ARCHIVE_ONLY_SYMBOLS:
        if s not in seen:
            seen.append(s)
    return seen


def symbol_to_filename(symbol: str) -> str:
    # ^NDX -> NDX_index_daily.jsonl
    if symbol.startswith("^"):
        return f"{symbol[1:]}_index_daily.jsonl"
    return f"{symbol}_daily.jsonl"
