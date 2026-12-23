# True Decay 價格存檔

## 格式

每個 Yahoo 代號一個 JSONL 檔，每行一筆交易日：

```json
{"date":"2026-12-22","open":null,"high":null,"low":null,"close":123.45,"adj_close":null,"volume":null,"source":"yahoo"}
```

- **計算用 adj_close**（分割及股息／分派調整）。close 仍然保存。
- 舊流程曾用 close，以配合 Google Sheets GOOGLEFINANCE price。2026-12-23 起改用 adj_close，避免把現金分派當成 decay。
- ^NDX 存成 NDX_index_daily.jsonl。^SP500TR 存成 SP500TR_index_daily.jsonl。

## 報告用的基準（2026-12-23 起）

| 組別 | 基準 | 檔案 |
|------|------|------|
| SSO／SDS、UPRO／SPXS、SPXL／SPXU、SH／SPDN | ^SP500TR（S&P 500 總回報指數） | prices/data/SP500TR_index_daily.jsonl |
| TQQQ／SQQQ、QLD／QID | QQQ 的 adj_close（Nasdaq-100 總回報的代替） | prices/data/QQQ_daily.jsonl |
| SVIX | ^SHORTVOL（Short VIX Futures Index，超額回報指數；SVIX 相對它為 1 倍） | prices/data/SHORTVOL_index_daily.jsonl |

- S&P 500（^GSPC）和 Nasdaq-100（^NDX）本身是價格指數，成分股除息時指數會下跌，但不會把股息加回去。槓桿 ETF 每日追蹤的是含股息的回報，所以用價格指數時，股息會被算進 decay。
- ^SP500TR 假設股息在除息日再投資。SPY 的 adj_close 很接近它，但 SPY 已扣除自身費用。
- Nasdaq-100 總回報指數 ^XNDX 在 Yahoo 沒有可用的歷史，所以用 QQQ 的 adj_close 代替。QQQ 已扣除自身費用，收市價也和指數有少許差別。
- 以前 S&P 500 組用 SPY，Nasdaq-100 組用 ^NDX。SPY 和 ^NDX 仍然每日存檔，但不再用作報告基準。
- ETF 價格繼續用 adj_close。

## 2026-12-22 的收市價

- 2026-12-23 香港時間 01:53 的提交（20366da）在美股 12 月 22 日交易時段內寫入了部分代號的 12-22 價格，那些是盤中價。
- 之後 Yahoo 日線的 12-22 close 和 adj_close 一直是空值。下載腳本會跳過 close 是空值的日子，所以盤中價沒有被收市價覆寫。
- 2026-12-23 修正時，以 Yahoo 在 12 月 22 日美東 16:00 收市時的 regularMarketPrice 作為 12-22 收市價，並補上當時缺少 12-22 的代號。開市、最高、最低和成交量用 Yahoo 日線當時的數值。12-22 的 adj_close 等於 close，因為 12-22 之後沒有除息。
- 2026-12-23 香港時間 11:24 再檢查時，Yahoo 日線的 12-22 close 對所有 ETF 和股票仍然是空值。只要仍然是空值，之後的每日更新就不會覆寫這次寫入的收市價。日線補回 close 後，更新會以日線數值覆寫同一天。

## 更新

```bash
python3 scripts/fetch_yahoo_daily.py          # 重拉完整歷史，更新所有日期的 adj_close
python3 scripts/fetch_yahoo_daily.py --full   # 由 2000-01-01 重拉
```

GitHub Action 在美股交易日收市後自動跑。

## 只存檔、未用於報告的指數

| 檔案 | Yahoo 代號 | 說明 |
|------|-----------|------|
| prices/data/BCBCLI_index_daily.jsonl | ^BCBCLI | Bloomberg Commodity Balanced WTI Crude Oil Index，SCO／UCO 的官方基準。 |
| prices/data/ICESEMI_index_daily.jsonl | ^ICESEMI | NYSE Semiconductor Index（價格指數），SOXL／SOXS 的官方基準。Yahoo 由 2025-10-23 開始提供日線。 |
| prices/data/ICESEMIT_index_daily.jsonl | ^ICESEMIT | NYSE Semiconductor Index (TR)，總報酬版本。Direxion 資料表以 ICESEMIT 作為 SOXL／SOXS 的目標指數。Yahoo 目前只有最近一日。 |
| prices/data/ICESEMIN_index_daily.jsonl | ^ICESEMIN | NYSE Semiconductor Index (NTR)，淨總報酬版本。Yahoo 目前只有最近一日。 |

- 來源：Yahoo Finance chart API（v8），欄位同其他日線檔一樣，計算時用 adj_close。
- ^BCBCLI 列在 scripts/config.py 的 ARCHIVE_ONLY_SYMBOLS，由 all_yahoo_symbols() 一併交給每日 GitHub Action 更新，所以會逐日追加。
- 它不在 ETF_GROUPS 內，因此 scripts/compute_decay_reports.py 不會讀它，也不會產生 SCO／UCO 報告。
- 限制：Yahoo 在 2026-12-22 才開始提供 ^BCBCLI，之前沒有歷史；存檔由 2026-12-22 開始累積。不要用 USO 代替。
- 限制：Yahoo 對這個代號只列出 1d、5d 兩個有效範圍，但用日期區間請求時仍可取得現有的 bar。若日後 Yahoo 停止提供，該日就不會有新資料。
- 限制：若在美股交易時段內手動執行，當日那一行是盤中價。收市後的更新只有在 Yahoo 日線已有該日 close 時，才會以同一日期覆寫成收市價。如果 Yahoo 日線的 close 仍然是空值，下載腳本會跳過該日，盤中價就會保留。2026-12-22 的盤中價就是這樣留下來的。

- 三個 NYSE Semiconductor Index 代號同樣列在 ARCHIVE_ONLY_SYMBOLS，由每日 GitHub Action 追加。
- 它們不在 ETF_GROUPS 內，不會產生報告。公開的 SOXL／SOXS 報告仍然以 SOXX 為基準。
- 這裡只存價格數據，不提供以這個指數計算的 SOXL／SOXS 報告。

### VIX 期貨基準和產品（2026-12-23 起只存檔）

| 檔案 | Yahoo 代號 | 說明 |
|------|-----------|------|
| prices/data/SPVXSP_index_daily.jsonl | ^SPVXSP | S&P 500 VIX Short-Term Futures Index（超額回報）。SVXY、UVXY、VIXY 的官方基準；ProShares 招股書所寫的 Bloomberg 代號是 SPVXSPID。VXX 的官方基準是總回報版本 SPVXSTR。 |
| prices/data/SPVXMP_index_daily.jsonl | ^SPVXMP | S&P 500 VIX Mid-Term Futures Index（超額回報）。VXZ 的官方基準是總回報版本 SPVXMTR。 |
| prices/data/LONGVOL_index_daily.jsonl | ^LONGVOL | Long VIX Futures Index，UVIX 的官方基準。 |
| prices/data/SVXY_daily.jsonl | SVXY | ProShares Short VIX Short-Term Futures ETF。 |
| prices/data/VIXY_daily.jsonl | VIXY | ProShares VIX Short-Term Futures ETF。 |
| prices/data/UVXY_daily.jsonl | UVXY | ProShares Ultra VIX Short-Term Futures ETF。 |
| prices/data/VXX_daily.jsonl | VXX | iPath Series B S&P 500 VIX Short-Term Futures ETN。 |
| prices/data/UVIX_daily.jsonl | UVIX | Volatility Shares 2x Long VIX Futures ETF。 |
| prices/data/VXZ_daily.jsonl | VXZ | iPath Series B S&P 500 VIX Mid-Term Futures ETN。 |

- 以上代號列在 scripts/config.py 的 ARCHIVE_ONLY_SYMBOLS，由每日 GitHub Action 追加。抓取失敗時只記警告，不會中止每日報告更新。
- 它們不在 ETF_GROUPS 內，所以不會產生 SVXY、VIXY、UVXY、VXX、UVIX、VXZ 的報告。
- 三個指數在 Yahoo 的日線都只有 2026-12-22 一日，存檔由 2026-12-22 開始累積。Yahoo 的小時線只有最近約 5 個交易日，沒有用來補歷史。不要用 ^VIX、^SHORTVOL 或 ^LONGVOL 代替 S&P 指數，也不要用逐張期貨合約自行拼接指數。
- Yahoo 找不到 SPVXSTR 和 SPVXMTR 這兩個總回報指數，所以 VXX 和 VXZ 暫時只存超額回報版本。總回報版本另外計入國庫券利息。
- Yahoo 另有 ^VXXIDSP、^SPVIXSTER（和 ^SPVXSP 同值），以及 ^SPVXMPI、^SPVXMPIT、^SPVXSPI、^SPVXSPIT。後四個在最近幾個交易日的升跌方向和相關 ETF 相反，不是這些產品的基準，所以沒有存檔。^VXXIDSP 等代號的日線時間戳是下一日 UTC 時間，日期會記成 2026-12-23，所以改用日期正確的 ^SPVXSP 和 ^SPVXMP。
- 六隻 ETF 的 Yahoo 日線在 2026-12-22 的 close 是空值。按先前修正 12-22 的做法，用 Yahoo 在 12 月 22 日美東 16:00 的 regularMarketPrice 作為收市價：SVXY 55.38、VIXY 18.37、UVXY 17.59、VXX 19.20、UVIX 32.75、VXZ 48.12。開市、最高、最低和成交量用 Yahoo 日線當時的數值。12-22 的 adj_close 等於 close。
