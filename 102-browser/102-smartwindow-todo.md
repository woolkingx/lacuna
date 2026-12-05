---
number: 102
directory: browser
module: smartwindow
status: prefs_only
patch_file: none
last_updated: 2026-12-03T05:15:00+08:00
---

# 102-browser-smartwindow

## Conclusion

- Patch: none（`153.8.0esr` 原生 prefs 預設 `browser.smartwindow.enabled=false`，已顯式清空 `endpoint` / `worldcup.endpointURL` 並關閉 `worldcup.enabled`；已轉 `prefs_only`）
- Prefs: `102-smartwindow-prefs.json`（及既有 `102-browser-prefs.json`）
- 鎖定 ESR 153 新增之 Smart Window / MLPA AI proxy（`mlpa-prod-prod-mozilla.global.ssl.fastly.net/v1`）與 World Cup Merino 端點（`worldcup.enabled` 原生預設 `true`）。

## Audit

### Callchain summary
- Entry: `AIWindow.sys.mjs:18,900` (`browser.smartwindow.enabled`)、`Utils.sys.mjs:23,778` (`browser.smartwindow.endpoint`)、`WCSMerinoClient.sys.mjs:15` (`browser.smartwindow.worldcup.endpointURL`)
- Upstream callers: `Tools.sys.mjs:109` (`WORLD_CUP_PREF`)、`MemoriesManager.sys.mjs:696`、`isAllowedURL` / `launchWindow`（已由 `trace_dag.py` 產出 `102-smartwindow.trace.json`，7 處命中、7 條 callchain 邊）
- Downstream callees: `mlpa-prod-prod-mozilla.global.ssl.fastly.net/v1`、`merino.services.mozilla.com`
- Identified background triggers: `firefox.js:2284` 原生 `browser.smartwindow.worldcup.enabled=true`

### Decision tree result
- Network?: yes（MLPA AI proxy、Merino World Cup API）
- UI entry?: yes（AI Window、需保留 `browser.smartwindow.enabled=false`）
- Branch: pending owner confirmation (`prefs_only`)
- Status: `prefs_only`

### Layer choice
- Selected layer: pending（預期 `prefs_only`）
- Rationale: `Utils.sys.mjs:775` 以 `XPCOMUtils.defineLazyPreferenceGetter` 讀取 `browser.smartwindow.endpoint`，顯式設定 `""` 且關閉 `enabled` 與 `worldcup.enabled` 即可於入口阻斷；無需新增 patch switch。

## Changelog

### 2026-12-03 - Initial audit todo

- Verified `153.8.0esr` `browser/components/aiwindow/` via `trace_dag.py` (`102-smartwindow.trace.json`) and `firefox.js:2268,2284-2286`.
