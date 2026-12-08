---
number: 142
directory: toolkit
module: rfp-loadcontext-guard
status: patch_created
patch_file: 142-toolkit-rfp-loadcontext-guard.patch
last_updated: 2026-12-08T19:25:00+08:00
patch_created: 2026-12-08
---

# 142-toolkit-rfp-loadcontext-guard

## Conclusion

- Patch: `142-toolkit-rfp-loadcontext-guard.patch`
- Prefs: `142-toolkit-rfp-loadcontext-guard-prefs.json` (`patch.toolkit.rfp_loadcontext_guard.enabled: true`)
- Guards `RFPHelper._handleHttpOnModifyRequest()` (`toolkit/components/resistfingerprinting/RFPHelper.sys.mjs:211`) when non-content background HTTP requests (such as extension fetches while `privacy.fingerprintingProtection = true` under non-`en` locales with `privacy.spoof_english = 0`) provide `notificationCallbacks` lacking `Ci.nsILoadContext`, catching `Cr.NS_NOINTERFACE` and yielding the expected `null` so line 212's existing `!loadContext || !loadContext.isContent` guard returns cleanly.

## Patch Implementation

### Files modified
- `toolkit/components/resistfingerprinting/RFPHelper.sys.mjs` — catches `Cr.NS_NOINTERFACE` from `notificationCallbacks.getInterface(Ci.nsILoadContext)` and sets `loadContext = null` when `patch.toolkit.rfp_loadcontext_guard.enabled` is `true` (default).

### Pref controls
- `patch.toolkit.rfp_loadcontext_guard.enabled` (boolean, default `true`)

## Changelog

### 2026-12-08 - Initial expected-value guard for RFPHelper nsILoadContext lookup

- Created `142-toolkit-rfp-loadcontext-guard.patch` and `142-toolkit-rfp-loadcontext-guard-prefs.json` (`patch.toolkit.rfp_loadcontext_guard.enabled = true`).
