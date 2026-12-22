# Apps Script 改動（尚未部署）

呢個資料夾係準備好、可以貼上／用 clasp 部署嘅版本。
**代理人無瀏覽器，唔會自稱已經部署。** 請你喺 Google Apps Script 編輯器手動更新。

專案：https://script.google.com/home/projects/1ISNq1ziSYp8WVqF_FK88cKrvv89XC01Bw42qxSY22sBOT7Cayd13ZAM4/edit

## 目標

Telegram bot 改為讀本 repo 嘅 telegram-cache/{GROUP}.txt（由 GitHub Action 每日更新），不再依賴易錯嘅 Google Sheets 價格。

回覆文字格式同舊 generateComprehensiveDecayReport 一致（bull + bear，連 coffee link）。

## 部署步驟

1. 打開上面 Apps Script 專案。
2. 新增或取代檔案：
   - github_source.gs（本目錄）
   - 用 cache.gs 取代舊 cache（或合併 getCachedOrGenerateReport）
   - 用 telegram_commands_snippet.gs 更新 handleTextCommand（加入 USD/SSG、CONL/CONI、TECL/TECS）
3. Script Properties 可保留 Telegram token；Sheets ID 可留低畀 users 日誌，但價格路徑唔再需要。
4. 部署 → 管理部署 → 新版本（網頁應用程式），確保 DEPLOY_ID / webhook 仍然指向最新 deployment。
5. 喺 Telegram 打 /TQQQ 同 /USD 試；再用 admin /CACHE（若保留）清 cache。
6. 可停用舊嘅 time-driven triggers：copyAllETFData、uploadAllIndividualETFReports、resetAllUpdateFlags（改由 GitHub Action 負責）。

## 原始備份

Box 路徑：/workspace/true-decay/apps-script-backup/（2026-08-21 備份）。Live 專案可能更新；部署前請對照 live。
