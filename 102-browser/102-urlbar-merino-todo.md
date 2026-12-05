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

- Patch: none（已轉 `prefs_only`）
- Prefs: `102-urlbar-merino-prefs.json`
- 補齊 ESR 153 Urlbar Merino OHTTP／Weather 端點（`browser.urlbar.merino.*`）、SERP 事件遙測分類（`browser.search.serpEventTelemetryCategorization.enabled=false`）、線上 QuickSuggest（`quicksuggest.online.enabled=false`）與新增 featureGates（`mdn` / `yelp` / `yelpRealtime` / `fakespot` / `importantDates` / `market` / `clipboard` / `trustPanel` 與 `suggest.*`）。

## Audit

### Callchain summary
- Entry: `UrlbarPrefs.sys.mjs` / `MerinoClient.sys.mjs`、`SearchSERPTelemetryChild.sys.mjs:17,1594`、`SERPCategorization.sys.mjs:27,143`
- Upstream callers: Urlbar keystrokes、SERP navigation actor
- Downstream callees: `ohttp-gateway-merino.services.mozilla.com`、`merino.services.mozilla.com`、Glean SERP categorization telemetry
- Identified background triggers: `firefox.js:924` 原生 `browser.search.serpEventTelemetryCategorization.enabled=true`、Merino OHTTP 端點預設非空

### Decision tree result
- Network?: yes（Merino OHTTP/Weather API、SERP telemetry）
- UI entry?: yes（Urlbar 建議，依 P2 保留本地歷史／書籤建議，關閉遠端建議）
- Branch: `prefs_only`（經 `trace_dag.py` `102-urlbar-merino.trace.json` 驗證：93 檔掃描、18 處命中，`UrlbarPrefs` 與 `SERPCategorization.sys.mjs:143` 均受原生 pref 閘控）
- Status: `prefs_only`

### Layer choice
- Selected layer: pending（預期 `prefs_only`）
- Rationale: `SERPCategorization.sys.mjs:143` 與 `MerinoClient.sys.mjs` 均於入口讀取原生 pref 與端點；待 `102-urlbar-merino.trace.json` 核對無旁路後轉 `prefs_only`。

## Changelog

### 2026-12-03 - Initial audit todo

- Verified `153.8.0esr` `SearchSERPTelemetryChild.sys.mjs:17,1594`, `SERPCategorization.sys.mjs:27,143`, `firefox.js:924`, and Merino OHTTP URLs.
