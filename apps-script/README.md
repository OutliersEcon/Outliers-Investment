# Apps Script 改動（已部署）

專案：LETF bot (reborn)
https://script.google.com/home/projects/1ISNq1ziSYp8WVqF_FK88cKrvv89XC01Bw42qxSY22sBOT7Cayd13ZAM4/edit

2026-12-23 已用 clasp 將以下改動推上專案，並建立版本 38。原有 37 個網頁應用程式部署全部改指向版本 38，所以無論 Telegram webhook 指向邊一個部署，都會用新程式。

## 改動

- `cache.gs`：`getCachedOrGenerateReport` 改為讀取本 repo 的 `telegram-cache/{GROUP}.txt`，不再用 Google Sheets 價格計報告。快取鍵改為 `report_github_{GROUP}`，避免繼續送出舊 Sheets 快取。快取仍是 6 小時。
- `github_source.gs`：從 GitHub raw 讀取預先計好的 bull + bear 報告，並補回原本的咖啡連結。
- `GitHub-report.gs`：`uploadETFReportToGitHub` 開頭直接跳過，避免舊的 Sheets 上傳覆蓋 Yahoo 報告。
- Telegram 指令沒有增加。`/start` 列出的指令維持原樣。
- 用戶紀錄仍然寫入 raw sheet 的 `users` 分頁。

價格計算由 GitHub Action 負責，公式與期間規則不變。
