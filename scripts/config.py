"""ETF pair configs for True Decay. Keep leverage ratios identical to Apps Script data.gs."""

# Each group: sheet/group name, display names [underlying, bull, bear],
# Yahoo tickers [underlying, bull, bear], leverage [1, bull, bear].
# A group may have only one ETF: names/tickers/leverage [underlying, etf].
#
# Leverage changes (optional, per asset index 1 or 2):
#   "leverage_before": {1: (old, "YYYY-MM-DD")}
#       one change; steps ending before that date use old, from that date the current ratio.
#   "leverage_history": {1: [(None, first), ("YYYY-MM-DD", next), ...]}
#       any number of changes; each date is the first day whose daily step uses the new ratio.
#       The last entry must equal leverage_ratios for that asset.
ETF_GROUPS = [
    {
        # Benchmark: QQQ adj_close, a total-return proxy for Nasdaq-100.
        # ^NDX is a price index and excludes dividends. See prices/README.md.
        "name": "TQQQ",
        "asset_names": ["QQQ", "TQQQ", "SQQQ"],
        "yahoo": ["QQQ", "TQQQ", "SQQQ"],
        "leverage_ratios": [1, 3, -3],
    },
    {
        # Benchmark: QQQ adj_close (total-return proxy), same as TQQQ / SQQQ.
        "name": "QLD",
        "asset_names": ["QQQ", "QLD", "QID"],
        "yahoo": ["QQQ", "QLD", "QID"],
        "leverage_ratios": [1, 2, -2],
    },
    {
        # Benchmark: ^SP500TR, the S&P 500 Total Return Index (dividends reinvested).
        # SPY adj_close is close but not identical. See prices/README.md.
        "name": "SSO",
        "asset_names": ["S&P 500 TR", "SSO", "SDS"],
        "yahoo": ["^SP500TR", "SSO", "SDS"],
        "leverage_ratios": [1, 2, -2],
    },
    {
        "name": "UPRO",
        "asset_names": ["S&P 500 TR", "UPRO", "SPXS"],
        "yahoo": ["^SP500TR", "UPRO", "SPXS"],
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
        # GraniteShares raised TSDD from -1.5x to -2x; the press release of
        # 2024-01-22 gives no separate effective date. Prices show about -1.5x
        # before 2024-01-22 and about -2x from the 2024-01-22 close, so
        # 2024-01-22 is the first daily step that uses -2.
        "leverage_before": {1: (1.5, "2024-04-02"), 2: (-1.5, "2024-01-22")},
    },
    {
        "name": "CONL",
        "asset_names": ["COIN", "CONL", "CONI"],
        "yahoo": ["COIN", "CONL", "CONI"],
        "leverage_ratios": [1, 2, -1],  # CONI is -1 in live Apps Script; do not change
        # GraniteShares raised CONL from 1.5x to 2x (press release 2024-01-22).
        # 2024-01-22 is the first daily step that uses 2. CONI is unchanged.
        "leverage_before": {1: (1.5, "2024-01-22")},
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
        # GraniteShares raised NVDL from 1.5x to 2x (press release 2024-01-22).
        # 2024-01-22 is the first daily step that uses 2. NVDX is unchanged.
        "leverage_before": {1: (1.5, "2024-01-22")},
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
    {
        # SPXL / SPXU: +3x / -3x S&P 500. Benchmark ^SP500TR, same as SSO / SDS and UPRO / SPXS.
        "name": "SPXL",
        "asset_names": ["S&P 500 TR", "SPXL", "SPXU"],
        "yahoo": ["^SP500TR", "SPXL", "SPXU"],
        "leverage_ratios": [1, 3, -3],
    },
    {
        # SH and SPDN are both -1x S&P 500. Grouped so one telegram-cache file serves both.
        # Benchmark ^SP500TR, same as the other S&P 500 groups.
        "name": "SH",
        "asset_names": ["S&P 500 TR", "SH", "SPDN"],
        "yahoo": ["^SP500TR", "SH", "SPDN"],
        "leverage_ratios": [1, -1, -1],
    },
    {
        "name": "MUU",
        "asset_names": ["MU", "MUU", "MUD"],
        "yahoo": ["MU", "MUU", "MUD"],
        "leverage_ratios": [1, 2, -1],
    },
    {
        # MUZ is -2x MU. No partner in this group: one underlying, one ETF.
        "name": "MUZ",
        "asset_names": ["MU", "MUZ"],
        "yahoo": ["MU", "MUZ"],
        "leverage_ratios": [1, -2],
    },
    {
        # SVIX (Volatility Shares -1x Short VIX Futures ETF): benchmark is the
        # Short VIX Futures Index (SHORTVOL), an excess-return index. SVIX seeks
        # daily results that correspond to SHORTVOL, so its ratio versus
        # SHORTVOL is 1. No leverage change found since launch (2022-03-30).
        "name": "SVIX",
        "asset_names": ["SHORTVOL", "SVIX"],
        "yahoo": ["^SHORTVOL", "SVIX"],
        "leverage_ratios": [1, 1],
    },
    {
        # FAS / FAZ track the Financial Select Sector Index (Russell 1000 Financial Services
        # Index before 2022-08-01). XLF is the proxy.
        "name": "FAS",
        "asset_names": ["XLF", "FAS", "FAZ"],
        "yahoo": ["XLF", "FAS", "FAZ"],
        "leverage_ratios": [1, 3, -3],
    },
    {
        # SKF -2x and SEF -1x financials. XLF is the proxy.
        "name": "SKF",
        "asset_names": ["XLF", "SKF", "SEF"],
        "yahoo": ["XLF", "SKF", "SEF"],
        "leverage_ratios": [1, -2, -1],
    },
    {
        # Official index: NYSE Arca Gold Miners Index. Yahoo ^GDM has almost no history,
        # so GDX is the proxy. Leverage history (multiple changes are supported):
        # NUGT 2x -> 3x from 2011-12-01, back to 2x from 2020-04-01 (after the 2020-03-31 close).
        "name": "NUGT",
        "asset_names": ["GDX", "NUGT", "DUST"],
        "yahoo": ["GDX", "NUGT", "DUST"],
        "leverage_ratios": [1, 2, -2],
        "leverage_history": {
            1: [(None, 2), ("2011-12-01", 3), ("2020-04-01", 2)],
            2: [(None, -2), ("2011-12-01", -3), ("2020-04-01", -2)],
        },
    },
    {
        # Official benchmark: Bloomberg Silver Subindex. SLV is the proxy.
        "name": "AGQ",
        "asset_names": ["SLV", "AGQ", "ZSL"],
        "yahoo": ["SLV", "AGQ", "ZSL"],
        "leverage_ratios": [1, 2, -2],
    },
    {
        "name": "MSFU",
        "asset_names": ["MSFT", "MSFU", "MSFD"],
        "yahoo": ["MSFT", "MSFU", "MSFD"],
        "leverage_ratios": [1, 2, -1],
        # Direxion raised MSFU from 1.5x to 2x effective 2024-04-02. MSFD stayed -1x.
        "leverage_before": {1: (1.5, "2024-04-02")},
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
    # Former benchmarks, kept in the daily archive after 2026-12-23:
    # SPY was the S&P 500 benchmark, ^NDX the Nasdaq-100 benchmark.
    # S&P 500 groups now use ^SP500TR; Nasdaq-100 groups now use QQQ adj_close.
    "SPY",
    "^NDX",
    # VIX futures benchmarks and products (2026-12-23). Yahoo daily history for
    # these benchmarks is only the latest day, so the archives start 2026-12-22.
    # Not in ETF_GROUPS: no decay report until the archives are long enough.
    # Do not substitute ^VIX, ^SHORTVOL, ^LONGVOL for the S&P indexes, or a
    # series built from individual contracts.
    # ^SPVXSP = S&P 500 VIX Short-Term Futures Index (excess return; ProShares
    #   names SPVXSPID). Benchmark of SVXY (-0.5x since 2018-02-28, -1x before),
    #   UVXY (1.5x since 2018-02-28, 2x before) and VIXY (1x).
    # ^SPVXMP = S&P 500 VIX Mid-Term Futures Index (excess return).
    # ^LONGVOL = Long VIX Futures Index, benchmark of UVIX (2x).
    # VXX tracks the total-return SPVXSTR and VXZ the total-return SPVXMTR
    #   (Barclays pages). Yahoo has no symbol for either TR index, so their
    #   excess-return versions above are archived instead; the two differ by
    #   T-bill interest.
    # ETFs archived because later reports need their prices.
    "^SPVXSP",
    "^SPVXMP",
    "^LONGVOL",
    "SVXY",
    "VIXY",
    "UVXY",
    "VXX",
    "UVIX",
    "VXZ",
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
