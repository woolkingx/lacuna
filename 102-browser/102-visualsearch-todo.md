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
- Prefs: `102-browser-prefs.json`（`browser.search.visualSearch.featureGate = false`）
- ESR 153（FF144+）預設於圖片右鍵選單啟用 Google Lens 視覺搜尋；已透過 `browser.search.visualSearch.featureGate = false` 關閉（`nsContextMenu.sys.mjs:2934` 直接以此 pref 閘控，無需額外 patch）。

## Audit

### Observed in ESR 153.8.0
- `browser/app/profile/firefox.js:943`: `pref("browser.search.visualSearch.featureGate", true);`
- `toolkit/components/search/ConfigSearchEngine.sys.mjs:407`: 對應 `SearchUtils.URL_TYPE.VISUAL_SEARCH`。
- 當預設搜尋引擎為 Google（或支援 visualSearch URL 的引擎）時，於圖片右鍵選單提供「Search image with Google Lens」入口並將圖片 URL／資料送往遠端搜尋服務。

### Pending decisions
1. 確認是否需將 `browser.search.visualSearch.featureGate` 設為 `false`（預先於 `prefs_only` 層級關閉右鍵 Google Lens 入口，並檢查是否尚有其他 callers 繞過此 gate）。
2. 使用 `trace_dag.py` 追蹤 `visualSearch` 與右鍵選單 (`nsContextMenu.sys.mjs`) 的完整呼叫鏈後再定案。
