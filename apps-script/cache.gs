/**
 * CACHING MODULE (GitHub-backed)
 * Telegram reports are precomputed by GitHub Action from Yahoo Finance
 * and stored at telegram-cache/{GROUP}.txt.
 * Cache key is distinct from the old Sheets-based key so a leftover
 * Sheets report is not served after this change.
 */

function getCachedOrGenerateReport(etfName, daysToShow = 6, monthsToShow = 6, yearsToShow = 6, includeCoffeeLink = true) {
  const cache = CacheService.getScriptCache();
  const cacheKey = "report_github_" + etfName;
  const cachedReport = cache.get(cacheKey);

  if (cachedReport != null) {
    Logger.log("Cache exists for " + cacheKey);
    return cachedReport;
  }

  Logger.log("Cache miss for " + cacheKey + ", fetching from GitHub");
  let report;
  try {
    report = generateComprehensiveDecayReportFromGitHub(
      etfName,
      daysToShow,
      monthsToShow,
      yearsToShow,
      includeCoffeeLink
    );
  } catch (error) {
    Logger.log("GitHub report fetch failed for " + etfName + ": " + error.message);
    return "暫時未能讀取最新 True decay 報告，請稍後再試。";
  }

  if (report.length <= 100000) {
    cache.put(cacheKey, report, 21600);
    Logger.log("Stored " + cacheKey + " in cache (" + report.length + " characters)");
  } else {
    Logger.log("Report for " + cacheKey + " too large for cache (" + report.length + " characters)");
  }

  return report;
}

/**
 * Preload all ETF group reports into cache from GitHub.
 */
function preloadReportsToCache(mode = "checkUpdate") {
  const etfConfigs = getETFConfigs();
  const cache = CacheService.getScriptCache();
  for (const config of etfConfigs) {
    try {
      const report = generateComprehensiveDecayReportFromGitHub(config.name, 6, 6, 6, true);
      const cacheKey = "report_github_" + config.name;
      if (report.length <= 100000) {
        cache.put(cacheKey, report, 21600);
        Logger.log("Preloaded " + config.name + " report into cache (" + report.length + " characters)");
      }
    } catch (error) {
      Logger.log("Error preloading report for " + config.name + ": " + error.message);
    }
  }
  return "All reports preloaded to cache from GitHub";
}

function updateCache() {
  const result = preloadReportsToCache("always");
  console.log({result});
  return result;
}

function readCache(etfName) {
  if (!etfName) {
    etfName = "TQQQ";
  }
  const cache = CacheService.getScriptCache();
  const cacheKey = "report_github_" + etfName;
  const cachedReport = cache.get(cacheKey);
  console.log(cachedReport);
}
