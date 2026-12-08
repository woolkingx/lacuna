---
number: 112
directory: extensions
module: extension-error-guards
status: patch_created
patch_file: 112-extension-error-guards.patch
last_updated: 2026-12-08T19:25:00+08:00
patch_created: 2026-12-08
---

# 112-extensions-extension-error-guards

## Conclusion

- Patch: `112-extension-error-guards.patch`
- Prefs: `112-extension-error-guards-prefs.json` (`patch.extensions.closed_conduit_guard.enabled: true`, `patch.extensions.top_non_pb_window_guard.enabled: true`)
- Eliminates two expected-state console errors cleanly behind reversible `patch.extensions.*` switches:
  1. Skips `sendRemoveListener` IPC in `ExtensionChild.sys.mjs` `ProxyAPIImplementation.removeListener()` when `ChildAPIManager.close()` already cleared `conduit.actor`.
  2. Returns `null` from `ext-tabs-base.js` `get topNonPBWindow()` when `Services.wm.getMostRecentNonPBWindow("navigator:browser")` throws `Cr.NS_ERROR_FAILURE` (all non-private browser windows closed).

## Patch Implementation

### Files modified
- `toolkit/components/extensions/ExtensionChild.sys.mjs` — cleans local listener maps and returns before `conduit.sendRemoveListener()` when `patch.extensions.closed_conduit_guard.enabled` is `true` and `!this.childApiManager.conduit?.actor`.
- `toolkit/components/extensions/parent/ext-tabs-base.js` — catches `Cr.NS_ERROR_FAILURE` in `topNonPBWindow` getter and returns expected `null` when `patch.extensions.top_non_pb_window_guard.enabled` is `true`.

### Pref controls
- `patch.extensions.closed_conduit_guard.enabled` (boolean, default `true`)
- `patch.extensions.top_non_pb_window_guard.enabled` (boolean, default `true`)

## Changelog

### 2026-12-08 - Switch-gated runtime expected-value guards for ExtensionChild and ext-tabs-base

- Created `112-extension-error-guards.patch` and `112-extension-error-guards-prefs.json`.
