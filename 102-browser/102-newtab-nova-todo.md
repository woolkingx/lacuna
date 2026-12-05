---
number: 102
directory: browser
module: newtab-nova
status: prefs_only
patch_file: none
last_updated: 2026-12-03T04:46:30+08:00
---

# 102-browser-newtab-nova

## Conclusion

- Patch: none (`102-newtab.patch` already blocks `DiscoveryStreamFeed.fetchFromEndpoint()`, and `142-toolkit-dap.patch` blocks `DAPSender` at the lower layer; **removed `unifiedAds.adsClient.enabled` and `telemetry.privatePing.dwellTime.enabled` which do not exist in `153.8.0esr`**; moved to `prefs_only`)
- Prefs: `102-newtab-prefs.json`
- Added existing `153.8.0esr` entries: `nova.enabled=false`, `browser.newtab.preload=false`, `default.sites=""`, `discoverystream.attribution.enabled=false`, `showSponsoredCheckboxes=false`, `browser.urlbar.{addons,trending,weather}.featureGate=false`.

## Audit

### Callchain summary
- Entry: `AboutPreferences.sys.mjs:42` & `ActivityStream.sys.mjs:1806` (`nova.enabled`), `NewTabAttributionFeed.sys.mjs:15` (`discoverystream.attribution.enabled`), `browser.newtab.preload`, `UrlbarProvidersManager`
- Upstream callers: `NewTabPagePreloading`, `ActivityStream`, `UrlbarProvidersManager`
- Downstream callees: New Tab feeds / `NewTabAttributionService` (recommended to intercept at the `DAPSender` layer via `142-toolkit-dap`) / URLbar suggestions
- Identified background triggers: tab preloading when `browser.newtab.preload=true`, `nova.enabled=true`, `urlbar.trending.featureGate=true`; also confirmed `unifiedAds.adsClient.enabled` and `telemetry.privatePing.dwellTime.enabled` do not exist in `153.8.0esr` (0 matches, excluded)

### Decision tree result
- Network?: yes (preloading / New Tab experiments / URLbar feature gates)
- UI entry?: yes (New Tab and URLbar)
- Branch: P1 + P2 + P3 (fully gated by existing `102-newtab.patch` + native prefs; no additional patch needed)
- Status: `prefs_only`

### Layer choice
- Selected layer: `prefs_only` (recommended)
- Rationale: Verified via `trace_dag.py` (`102-newtab-nova.trace.json`) and `rg` that after removing the 2 prefs introduced in 154+, all remaining items are native entrypoint switches in `153.8.0esr`.

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine audit

- Verified `nova.enabled`, `discoverystream.attribution.enabled`, `browser.newtab.preload` in `153.8.0esr` via `trace_dag.py` (`102-newtab-nova.trace.json`).
- Confirmed `unifiedAds.adsClient.enabled` and `telemetry.privatePing.dwellTime.enabled` do not exist in `153.8.0esr`; recommended `prefs_only` awaiting owner approval.
