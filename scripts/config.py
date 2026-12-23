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
        # Direxion raised TSLL from 1.5x to 2x effective 2024-04-02.
        "leverage_before": {1: (1.5, "2024-04-02")},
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
    {
        "name": "AAPU",
        "asset_names": ["AAPL", "AAPU", "AAPD"],
        "yahoo": ["AAPL", "AAPU", "AAPD"],
        "leverage_ratios": [1, 2, -1],
        # Direxion raised AAPU from 1.5x to 2x effective 2024-04-02.
        # A daily step ending before that date uses 1.5. AAPD stayed -1x.
        "leverage_before": {1: (1.5, "2024-04-02")},
    },
    {
        "name": "AMZU",
        "asset_names": ["AMZN", "AMZU", "AMZD"],
        "yahoo": ["AMZN", "AMZU", "AMZD"],
        "leverage_ratios": [1, 2, -1],
        "leverage_before": {1: (1.5, "2024-04-02")},
    },
    {
        "name": "GGLL",
        "asset_names": ["GOOGL", "GGLL", "GGLS"],
        "yahoo": ["GOOGL", "GGLL", "GGLS"],
        "leverage_ratios": [1, 2, -1],
        "leverage_before": {1: (1.5, "2024-04-02")},
    },
    {
        "name": "ANTU",
        "asset_names": ["ANT", "ANTU", "ANTY"],
        "yahoo": ["ANT", "ANTU", "ANTY"],
        "leverage_ratios": [1, 2, -2],
    },
    {
        # SPCH is the more heavily traded 2x long SpaceX ETF.
        # SPCF is also +2x and is archived, but this pair uses SPCH and -2x SSPC.
        "name": "SPCH",
        "asset_names": ["SPCX", "SPCH", "SSPC"],
        "yahoo": ["SPCX", "SPCH", "SSPC"],
        "leverage_ratios": [1, 2, -2],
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
    # ProShares Ultra SpaceX, +2x SPCX. Archived for comparison, not a published report.
    "SPCF",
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
