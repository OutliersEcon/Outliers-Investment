/**
 * CACHING MODULE (GitHub-backed)
 * Cache telegram text fetched from Outliers-Investment telegram-cache/
 */

function getCachedOrGenerateReport(
  etfName,
  daysToShow,
  monthsToShow,
  yearsToShow,
  includeCoffeeLink
) {
  const cache = CacheService.getScriptCache();
  const cacheKey = "report_" + etfName;
  const cachedReport = cache.get(cacheKey);
  if (cachedReport != null) {
    Logger.log("Cache exists for " + cacheKey);
    return cachedReport;
  }
  Logger.log("Cache miss for " + cacheKey + ", fetching from GitHub");
  const report = generateComprehensiveDecayReportFromGitHub(
    etfName,
    daysToShow || 6,
    monthsToShow || 6,
    yearsToShow || 6,
    includeCoffeeLink !== false
  );
  if (report.length <= 100000) {
    cache.put(cacheKey, report, 21600);
  }
  return report;
}

function preloadReportsToCache(mode) {
  const groups = [
    "TQQQ", "QLD", "SOXL", "TMF", "UPRO", "SSO", "TNA",
    "YINN", "UGL", "TSLL", "USD", "CONL", "TECL",
  ];
  const cache = CacheService.getScriptCache();
  for (var i = 0; i < groups.length; i++) {
    var name = groups[i];
    try {
      var report = generateComprehensiveDecayReportFromGitHub(name, 6, 6, 6, true);
      if (report.length <= 100000) {
        cache.put("report_" + name, report, 21600);
      }
    } catch (err) {
      Logger.log("Error preloading " + name + ": " + err.message);
    }
  }
  return "All reports preloaded to cache from GitHub";
}

function updateCache() {
  return preloadReportsToCache("always");
}
