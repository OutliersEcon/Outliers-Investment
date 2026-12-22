# True Decay 價格存檔

## 格式

每個 Yahoo 代號一個 JSONL 檔，每行一筆交易日：

```json
{"date":"2026-12-22","open":null,"high":null,"low":null,"close":123.45,"adj_close":null,"volume":null,"source":"yahoo"}
```

- **計算只用 close**（分割調整、唔用股息調整）。
- 這同舊 Google Sheets GOOGLEFINANCE price 口徑一致；adj_close 只作參考存檔。
- ^NDX 存成 NDX_index_daily.jsonl。

## 更新

```bash
python3 scripts/fetch_yahoo_daily.py          # 增量（重拉最近約 40 日）
python3 scripts/fetch_yahoo_daily.py --full   # 由 2000-01-01 重拉
```

GitHub Action 在美股交易日收市後自動跑。
