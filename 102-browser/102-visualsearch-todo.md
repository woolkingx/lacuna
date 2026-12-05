---
number: 102
directory: browser
module: visualsearch
status: prefs_only
patch_file: none
last_updated: 2026-12-03T20:22:00+08:00
---

# 102-browser-visualsearch

## Conclusion

- Patch: none
- Prefs: `102-browser-prefs.json` (`browser.search.visualSearch.featureGate = false`)
- ESR 153 (FF144+) enables Google Lens visual search in the image context menu by default; disabled via `browser.search.visualSearch.featureGate = false` (`nsContextMenu.sys.mjs:2934` gates directly on this pref, so no extra patch is needed).

## Audit

### Observed in ESR 153.8.0
- `browser/app/profile/firefox.js:943`: `pref("browser.search.visualSearch.featureGate", true);`
- `toolkit/components/search/ConfigSearchEngine.sys.mjs:407`: maps to `SearchUtils.URL_TYPE.VISUAL_SEARCH`.
- When the default search engine is Google (or an engine supporting visualSearch URLs), the image context menu shows "Search image with Google Lens" and sends the image URL/data to the remote search service.

### Pending decisions
1. Confirm whether `browser.search.visualSearch.featureGate` should be set to `false` (proactively disable the context-menu Google Lens entry at the `prefs_only` layer and verify whether any other callers bypass this gate).
2. Trace the full call chain between `visualSearch` and the context menu (`nsContextMenu.sys.mjs`) with `trace_dag.py` before finalizing.
