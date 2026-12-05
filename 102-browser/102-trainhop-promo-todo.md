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

- Patch: none (converted to `prefs_only`)
- Prefs: `102-newtab-prefs.json`, `102-browser-prefs.json`, `110-dom-prefs.json`
- Supplemented background download, attribution, and promo items added or missed in ESR 153.8.0: `browser.newtabpage.trainhopAddon.xpiBaseURL=""`, `browser.partnerlink.attributionURL=""`, `places.semanticHistory.featureGate=false`, `browser.preonboarding.enabled=false`, `browser.promo.pin.enabled=false`, `browser.vpn_promo.enabled=false`, `browser.preferences.moreFromMozilla=false`, `browser.uitour.url=""`, `browser.send_pings=false`, `dom.security.https_only_mode_send_http_background_request=false`.

## Audit

### Callchain summary
- Entry: `AboutNewTabResourceMapping.sys.mjs:15,768` (`updateTrainhopAddonState`), `PartnerLinkAttribution.sys.mjs:44-50` (`makeRequest`), `PlacesSemanticHistoryManager.sys.mjs:422`, `nsHTTPSOnlyUtils.cpp:69`
- Upstream callers: idle trainhop timer, TopSites/Urlbar click attribution, Places semantic indexing, HTTPS-Only upgrade
- Downstream callees: `archive.mozilla.org/pub/system-addons/newtab/`, `topsites.services.mozilla.com/cid/`, HTTP background probe
- Identified background triggers:
  - `AboutNewTabResourceMapping.sys.mjs:768` checks `if (!lazy.trainhopAddonXPIBaseURL)` and aborts the XPI download when empty.
  - `PartnerLinkAttribution.sys.mjs:47` checks `if (!attributionUrl)` and aborts `sendRequest()` when empty.
  - `nsHTTPSOnlyUtils.cpp:69` gates the background probe via `dom_security_https_only_mode_send_http_background_request()`.

### Decision tree result
- Network?: yes (trainhop XPI download, partnerlink attribution, `<a ping>`, HTTPS-Only background probe)
- UI entry?: partial (preonboarding / promo / moreFromMozilla)
- Branch: pending owner confirmation (`prefs_only`)
- Status: `prefs_only`

### Layer choice
- Selected layer: pending (expected `prefs_only`)
- Rationale: On `153.8.0esr`, all 3 network trigger points above are verified to check native prefs at entry and return immediately when falsy/empty with no bypass.

## Changelog

### 2026-12-03 - Initial audit todo

- Verified `AboutNewTabResourceMapping.sys.mjs:768`, `PartnerLinkAttribution.sys.mjs:44-50`, `PlacesSemanticHistoryManager.sys.mjs:422`, `nsHTTPSOnlyUtils.cpp:69` via `trace_dag.py` (`102-trainhop-promo.trace.json`).
