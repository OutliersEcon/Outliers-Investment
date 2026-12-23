# Outliers-Investment — True Decay

公開 True Decay 報告同 Telegram bot 用嘅資料來源。

## 而家點運作

1. GitHub Action 用 Yahoo Finance 拉日線，並保存 close 同 adj_close。
2. `scripts/compute_decay_reports.py` 用 adj_close 計算。公式同期間規則同舊 Apps Script 相同；若基金中途改過每日槓桿倍數，跨過改動日的期間會按每日當時倍數計算。
3. 更新 `reports/*.md`（GitHub Pages）同 `telegram-cache/*.txt`（畀 Telegram bot 讀）。

公式：

`decay = endLETF * (startUnderlying / endUnderlying) ** leverageRatio / startLETF - 1`

## 本機重跑

```bash
python3 scripts/fetch_yahoo_daily.py
python3 scripts/compute_decay_reports.py --write --telegram-dir telegram-cache
```

## Apps Script / Telegram

Telegram bot 讀取本 repo 的 `telegram-cache/*.txt`。Apps Script 程式碼不存放在這個公開 repo。

## 舊 Google Sheets 流程

已弃用作為資料來源（GOOGLEFINANCE 經常缺欄，而且 copyETFData 只追加新日期、唔修正舊錯；分割後會令歷史同新數據尺度斷層）。驗證細節見 `docs/migration-notes.md`。
