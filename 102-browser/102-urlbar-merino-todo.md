---
number: 102
directory: browser
module: urlbar-merino
status: prefs_only
patch_file: none
last_updated: 2026-12-03T05:15:00+08:00
---

# 102-browser-urlbar-merino

## Conclusion

- Patch: none (converted to `prefs_only`)
- Prefs: `102-urlbar-merino-prefs.json`
- Supplemented ESR 153 Urlbar Merino OHTTP/Weather endpoints (`browser.urlbar.merino.*`), SERP event telemetry categorization (`browser.search.serpEventTelemetryCategorization.enabled=false`), online QuickSuggest (`quicksuggest.online.enabled=false`), and new featureGates (`mdn` / `yelp` / `yelpRealtime` / `fakespot` / `importantDates` / `market` / `clipboard` / `trustPanel` and `suggest.*`).

## Audit

### Callchain summary
- Entry: `UrlbarPrefs.sys.mjs` / `MerinoClient.sys.mjs`, `SearchSERPTelemetryChild.sys.mjs:17,1594`, `SERPCategorization.sys.mjs:27,143`
- Upstream callers: Urlbar keystrokes, SERP navigation actor
- Downstream callees: `ohttp-gateway-merino.services.mozilla.com`, `merino.services.mozilla.com`, Glean SERP categorization telemetry
- Identified background triggers: `firefox.js:924` native `browser.search.serpEventTelemetryCategorization.enabled=true`, Merino OHTTP endpoints non-empty by default

### Decision tree result
- Network?: yes (Merino OHTTP/Weather API, SERP telemetry)
- UI entry?: yes (Urlbar suggestions; per P2, keep local history/bookmark suggestions and disable remote suggestions)
- Branch: `prefs_only` (verified via `trace_dag.py` `102-urlbar-merino.trace.json`: 93 files scanned, 18 hits; both `UrlbarPrefs` and `SERPCategorization.sys.mjs:143` are gated by native prefs)
- Status: `prefs_only`

### Layer choice
- Selected layer: pending (expected `prefs_only`)
- Rationale: `SERPCategorization.sys.mjs:143` and `MerinoClient.sys.mjs` both read native prefs and endpoints at entry; converted to `prefs_only` after verifying no bypass in `102-urlbar-merino.trace.json`.

## Changelog

### 2026-12-03 - Initial audit todo

- Verified `153.8.0esr` `SearchSERPTelemetryChild.sys.mjs:17,1594`, `SERPCategorization.sys.mjs:27,143`, `firefox.js:924`, and Merino OHTTP URLs.
