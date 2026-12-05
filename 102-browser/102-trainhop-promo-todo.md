---
number: 102
directory: browser
module: trainhop-promo
status: prefs_only
patch_file: none
last_updated: 2026-12-03T05:15:00+08:00
---

# 102-browser-trainhop-promo

## Conclusion

- Patch: none（已轉 `prefs_only`）
- Prefs: `102-newtab-prefs.json`、`102-browser-prefs.json`、`110-dom-prefs.json`
- 補齊 ESR 153.8.0 新增與遺漏之背景下載／歸因／推廣項：`browser.newtabpage.trainhopAddon.xpiBaseURL=""`、`browser.partnerlink.attributionURL=""`、`places.semanticHistory.featureGate=false`、`browser.preonboarding.enabled=false`、`browser.promo.pin.enabled=false`、`browser.vpn_promo.enabled=false`、`browser.preferences.moreFromMozilla=false`、`browser.uitour.url=""`、`browser.send_pings=false`、`dom.security.https_only_mode_send_http_background_request=false`。

## Audit

### Callchain summary
- Entry: `AboutNewTabResourceMapping.sys.mjs:15,768` (`updateTrainhopAddonState`)、`PartnerLinkAttribution.sys.mjs:44-50` (`makeRequest`)、`PlacesSemanticHistoryManager.sys.mjs:422`、`nsHTTPSOnlyUtils.cpp:69`
- Upstream callers: idle trainhop timer、TopSites/Urlbar click attribution、Places semantic indexing、HTTPS-Only upgrade
- Downstream callees: `archive.mozilla.org/pub/system-addons/newtab/`、`topsites.services.mozilla.com/cid/`、HTTP background probe
- Identified background triggers:
  - `AboutNewTabResourceMapping.sys.mjs:768` 檢查 `if (!lazy.trainhopAddonXPIBaseURL)`，為空即中止 XPI 下載。
  - `PartnerLinkAttribution.sys.mjs:47` 檢查 `if (!attributionUrl)`，為空即中止 `sendRequest()`。
  - `nsHTTPSOnlyUtils.cpp:69` 由 `dom_security_https_only_mode_send_http_background_request()` 閘控背景探測。

### Decision tree result
- Network?: yes（trainhop XPI 下載、partnerlink 歸因、`<a ping>`、HTTPS-Only 背景探測）
- UI entry?: partial（preonboarding / promo / moreFromMozilla）
- Branch: pending owner confirmation (`prefs_only`)
- Status: `prefs_only`

### Layer choice
- Selected layer: pending（預期 `prefs_only`）
- Rationale: `153.8.0esr` 上述 3 個網路觸發點均已驗證於入口檢查原生 pref 為 falsy/空字串即返回，無旁路。

## Changelog

### 2026-12-03 - Initial audit todo

- Verified `AboutNewTabResourceMapping.sys.mjs:768`, `PartnerLinkAttribution.sys.mjs:44-50`, `PlacesSemanticHistoryManager.sys.mjs:422`, `nsHTTPSOnlyUtils.cpp:69` via `trace_dag.py` (`102-trainhop-promo.trace.json`).
