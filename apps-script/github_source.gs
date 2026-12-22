/**
 * Read precomputed True Decay telegram text from the public GitHub repo.
 * Source of truth is now GitHub Action + Yahoo Finance (not Google Sheets prices).
 */
var TRUE_DECAY_GITHUB_RAW_BASE =
  "https://raw.githubusercontent.com/OutliersEcon/Outliers-Investment/main/telegram-cache";

/**
 * Fetch one group report (bull+bear) from GitHub raw.
 * @param {string} groupName - e.g. "TQQQ", "USD", "TECL"
 * @return {string}
 */
function fetchDecayReportFromGitHub(groupName) {
  const url = TRUE_DECAY_GITHUB_RAW_BASE + "/" + encodeURIComponent(groupName) + ".txt";
  const resp = UrlFetchApp.fetch(url, {
    muteHttpExceptions: true,
    followRedirects: true,
    headers: { "Cache-Control": "no-cache" },
  });
  const code = resp.getResponseCode();
  const body = resp.getContentText();
  if (code !== 200 || !body || body.indexOf("404") === 0) {
    throw new Error("GitHub fetch failed for " + groupName + " HTTP " + code);
  }
  return body.replace(/\s+$/, "");
}

/**
 * Same user-facing text as old generateComprehensiveDecayReport, including coffee link.
 */
function generateComprehensiveDecayReportFromGitHub(
  sheetName,
  daysToShow,
  monthsToShow,
  yearsToShow,
  includeCoffeeLink
) {
  let report = fetchDecayReportFromGitHub(sheetName);
  if (includeCoffeeLink !== false && report.indexOf("buymeacoffee.com/outliersecon") === -1) {
    report +=
      "\n\n🙏 如果你覺得呢啲資料有用，想支持我繼續改進呢個工具，可以請我飲杯咖啡：\n" +
      "https://buymeacoffee.com/outliersecon";
  }
  return report;
}
