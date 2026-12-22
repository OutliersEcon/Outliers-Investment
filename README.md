# Outliers-Investment — True Decay

公開 True Decay 報告同 Telegram bot 用嘅資料來源。

## 而家點運作

1. GitHub Action 用 Yahoo Finance 拉日線（close）。
2. `scripts/compute_decay_reports.py` 用同舊 Apps Script **完全相同** 嘅公式同期間規則計算。
3. 更新 `reports/*.md`（GitHub Pages）同 `telegram-cache/*.txt`（畀 Telegram bot 讀）。

公式：

`decay = endLETF * (startUnderlying / endUnderlying) ** leverageRatio / startLETF - 1`

## 本機重跑

```bash
python3 scripts/fetch_yahoo_daily.py
python3 scripts/compute_decay_reports.py --write --telegram-dir telegram-cache
```

## Apps Script / Telegram

見 `apps-script/README.md`。2026-12-23 已部署：Telegram 改讀 GitHub `telegram-cache`，舊 Sheets 報告上傳已停用。

## 舊 Google Sheets 流程

已弃用作為資料來源（GOOGLEFINANCE 經常缺欄，而且 copyETFData 只追加新日期、唔修正舊錯；分割後會令歷史同新數據尺度斷層）。驗證細節見 `docs/migration-notes.md`。
