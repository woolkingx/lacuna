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

- Patch: none（`102-newtab.patch` 已封鎖 `DiscoveryStreamFeed.fetchFromEndpoint()`，且 `142-toolkit-dap.patch` 於底層封鎖 `DAPSender`；**已移除 `153.8.0esr` 不存在之 `unifiedAds.adsClient.enabled` 與 `telemetry.privatePing.dwellTime.enabled`**；已轉 `prefs_only`）
- Prefs: `102-newtab-prefs.json`
- 補齊 `153.8.0esr` 現存項目：`nova.enabled=false`、`browser.newtab.preload=false`、`default.sites=""`、`discoverystream.attribution.enabled=false`、`showSponsoredCheckboxes=false`、`browser.urlbar.{addons,trending,weather}.featureGate=false`。

## Audit

### Callchain summary
- Entry: `AboutPreferences.sys.mjs:42` & `ActivityStream.sys.mjs:1806` (`nova.enabled`)、`NewTabAttributionFeed.sys.mjs:15` (`discoverystream.attribution.enabled`)、`browser.newtab.preload`、`UrlbarProvidersManager`
- Upstream callers: `NewTabPagePreloading`、`ActivityStream`、`UrlbarProvidersManager`
- Downstream callees: New Tab feeds / `NewTabAttributionService` (已由 `142-toolkit-dap` 建議在 `DAPSender` 層截斷) / URLbar suggestions
- Identified background triggers: `browser.newtab.preload=true` 預載分頁、`nova.enabled=true`、`urlbar.trending.featureGate=true`；另確認 `unifiedAds.adsClient.enabled` 與 `telemetry.privatePing.dwellTime.enabled` 於 `153.8.0esr` 不存在（0 match，不納入）

### Decision tree result
- Network?: yes（預載／New Tab 實驗／URLbar feature gates）
- UI entry?: yes（New Tab 與 URLbar）
- Branch: P1 + P2 + P3（既有 `102-newtab.patch` + 原生 prefs 完整閘控，不需額外 patch）
- Status: `prefs_only`

### Layer choice
- Selected layer: `prefs_only`（建議）
- Rationale: 經 `trace_dag.py` (`102-newtab-nova.trace.json`) 與 `rg` 驗證，剔除 2 項 154+ 才有之 prefs 後，其餘項目均為 `153.8.0esr` 原生入口開關。

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine audit

- Verified `nova.enabled`, `discoverystream.attribution.enabled`, `browser.newtab.preload` in `153.8.0esr` via `trace_dag.py` (`102-newtab-nova.trace.json`).
- Confirmed `unifiedAds.adsClient.enabled` and `telemetry.privatePing.dwellTime.enabled` do not exist in `153.8.0esr`; recommended `prefs_only` awaiting owner approval.
