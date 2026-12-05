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

- Patch: none (`153.8.0esr` native prefs default to `browser.smartwindow.enabled=false`; explicitly cleared `endpoint` / `worldcup.endpointURL` and disabled `worldcup.enabled`; transitioned to `prefs_only`)
- Prefs: `102-smartwindow-prefs.json` (and existing `102-browser-prefs.json`)
- Locks down the Smart Window / MLPA AI proxy (`mlpa-prod-prod-mozilla.global.ssl.fastly.net/v1`) and World Cup Merino endpoint (`worldcup.enabled` defaults to `true` natively) newly added in ESR 153.

## Audit

### Callchain summary
- Entry: `AIWindow.sys.mjs:18,900` (`browser.smartwindow.enabled`), `Utils.sys.mjs:23,778` (`browser.smartwindow.endpoint`), `WCSMerinoClient.sys.mjs:15` (`browser.smartwindow.worldcup.endpointURL`)
- Upstream callers: `Tools.sys.mjs:109` (`WORLD_CUP_PREF`), `MemoriesManager.sys.mjs:696`, `isAllowedURL` / `launchWindow` (generated `102-smartwindow.trace.json` via `trace_dag.py`, 7 hits, 7 callchain edges)
- Downstream callees: `mlpa-prod-prod-mozilla.global.ssl.fastly.net/v1`, `merino.services.mozilla.com`
- Identified background triggers: `firefox.js:2284` native `browser.smartwindow.worldcup.enabled=true`

### Decision tree result
- Network?: yes (MLPA AI proxy, Merino World Cup API)
- UI entry?: yes (AI Window; must keep `browser.smartwindow.enabled=false`)
- Branch: pending owner confirmation (`prefs_only`)
- Status: `prefs_only`

### Layer choice
- Selected layer: pending (expected `prefs_only`)
- Rationale: `Utils.sys.mjs:775` reads `browser.smartwindow.endpoint` via `XPCOMUtils.defineLazyPreferenceGetter`; explicitly setting `""` and disabling `enabled` and `worldcup.enabled` blocks at the entrypoints without adding a patch switch.

## Changelog

### 2026-12-03 - Initial audit todo

- Verified `153.8.0esr` `browser/components/aiwindow/` via `trace_dag.py` (`102-smartwindow.trace.json`) and `firefox.js:2268,2284-2286`.
