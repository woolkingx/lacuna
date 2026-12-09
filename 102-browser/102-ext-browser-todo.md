---
number: 102
directory: browser
module: ext-browser
status: patch_created
patch_file: 102-ext-browser.patch
last_updated: 2026-12-08T22:20:00+08:00
patch_created: 2026-12-07
---

# 102-browser-ext-browser

## Conclusion

- Patch: 102-ext-browser.patch
- Prefs: patch.browser.ext_browser.window_guard.enabled (default true)
- Guards `Window.prototype.{getTabs,getHighlightedTabs,activeTab,getTabAtIndex}` and `TabManager.prototype.getWrapper` in `browser/components/extensions/parent/ext-browser.js` via shared module helper `_lacunaShouldGuardWindow()` when `this.window.gBrowserInit` / `gBrowser` or `nativeTab.documentGlobal.gBrowserInit` is undefined on non-tabbrowser or transient windows.

## Audit

### Callchain summary
- Upstream callers: WebExtensions querying tabs/windows (`toolkit/components/extensions/parent/ext-tabs-base.js:2306,2353,2360`) -> `ext-browser.js:1179,1202,1217,1235,1323` (`_lacunaShouldGuardWindow` helper at `L31-43`)
- Failure mode: Non-tabbrowser chrome windows (or transient windows before/after tabbrowser init) lack `gBrowserInit` and `gBrowser`, causing `TypeError: can't access property "isAdoptingTab", this.window.gBrowserInit is undefined`.

### Decision tree result
- Network? No (local WebExtension tab/window API host)
- UI entry? No
- Branch: A/compatibility guard (`patch_created` runtime safety)
- Status: `patch_created`

### Layer choice
- Selected layer: L2 WebExtension parent window/tab wrapper (`ext-browser.js`)
- Rationale: Keeps extension API queries resilient across transient/non-tabbrowser windows while preserving normal browser window tab adoption behavior.

## Patch Implementation

### Files modified
- `browser/components/extensions/parent/ext-browser.js` — guards `getTabs()`, `getHighlightedTabs()`, `activeTab`, `getTabAtIndex()`, and `TabManager.getWrapper()` behind `patch.browser.ext_browser.window_guard.enabled` (`true`) when `gBrowserInit` or `gBrowser` is absent.

### Pref controls
- `patch.browser.ext_browser.window_guard.enabled` (boolean, default `true`)

## Changelog

### 2026-12-07 - Initial patch for ext-browser gBrowserInit/gBrowser window guard

- Added `102-ext-browser.patch` and `102-ext-browser-prefs.json` to eliminate `this.window.gBrowserInit is undefined` errors across extension window/tab enumeration paths.
