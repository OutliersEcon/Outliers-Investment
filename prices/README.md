# True Decay 價格存檔

## 格式

每個 Yahoo 代號一個 JSONL 檔，每行一筆交易日：

```json
{"date":"2026-12-22","open":null,"high":null,"low":null,"close":123.45,"adj_close":null,"volume":null,"source":"yahoo"}
```

- **計算用 adj_close**（分割及股息／分派調整）。close 仍然保存。
- 舊流程曾用 close，以配合 Google Sheets GOOGLEFINANCE price。2026-12-23 起改用 adj_close，避免把現金分派當成 decay。
- ^NDX 存成 NDX_index_daily.jsonl。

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
- 限制：若在美股交易時段內手動執行，當日那一行是盤中價；收市後的排程更新會以同一日期覆寫成收市價。

- 三個 NYSE Semiconductor Index 代號同樣列在 ARCHIVE_ONLY_SYMBOLS，由每日 GitHub Action 追加。
- 它們不在 ETF_GROUPS 內，不會產生報告。公開的 SOXL／SOXS 報告仍然以 SOXX 為基準。
- 這裡只存價格數據，不提供以這個指數計算的 SOXL／SOXS 報告。
