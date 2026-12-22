# True Decay 遷移驗證筆記

## 舊流程

1. Google Sheet（原始）用 GOOGLEFINANCE 各自拉 underlying / bull / bear。
2. Apps Script copyETFData 只把「三欄齊全而且日期尚未存在」嘅新列追加到整理表；**唔會覆寫已存在日期**。
3. report.gs / decay.gs 由整理表計 daily / monthly / yearly decay。
4. Telegram 用 cache + 整理表；GitHub 報告由 Apps Script commit 到本 repo。

## 已證實缺點

| 問題 | 證據 |
|------|------|
| 原始表缺欄 | USD 最後一行缺 SSG；TECL 最後一行只有 XLK |
| TECL 歷史缺 bull | 2022-10-24、2023-02-21、2023-03-27、2025-04-15 等 |
| append-only 唔修正舊錯 | data.gs existingDates.has(dateKey) -> continue |
| SSG 分割斷層 | 整理表喺 2026-11-18 及之前 SSG ≈ raw/Yahoo 一半；2026-11-19 起先吻合。公開報告 2026-11 monthly +76%（錯） |
| QID 分割斷層 | 整理表喺 2026-11-18 及之前 QID ≈ Yahoo 1/4；公開報告 2026-11 monthly +283%（錯） |
| TMV 分割斷層 | 約 2023 年中前整理表 TMV 同 Yahoo 比例約 0.75，之後先對齊；導致 2023 年 decay 失真 |

## 計算驗證

- 由整理表重算全部 26 份已發布報告：26/26 字串完全吻合（公式同期間規則正確）。
- Yahoo close 對 raw Sheet：SSG 等重疊歷史幾乎一致；對 adj_close 不一致 → 採用 close。
- Yahoo 重算 vs 已發布：多數標的日／月線喺 0.02 百分點內；SSG / QID / TMV 等有分割斷層嘅標的，Yahoo 結果先正確。

## 私人 repo

OutliersEcon/Outliers-Investment-Private 最後 push 約 2025-12-15，內容係舊報告鏡像，**唔係現行發布處**；今次唔改動佢。
