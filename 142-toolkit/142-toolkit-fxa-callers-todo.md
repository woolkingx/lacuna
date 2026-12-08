---
number: 142
directory: toolkit
module: fxa-callers
status: patch_created
patch_file: 142-toolkit-fxa-callers.patch
last_updated: 2026-12-07T20:48:00+08:00
patch_created: 2026-12-07
---

# 142-toolkit-fxa-callers

## Conclusion

- Patch: 142-toolkit-fxa-callers.patch
- Prefs: patch.toolkit.fxa_callers.guard.enabled (default true)
- Guards `SpecialMessageActions.sys.mjs` and `FirefoxRelay.sys.mjs` when `FxAccountsConfig` returns `null` or FxAccounts is disabled (`guardEnabled && (fxaDisabled || !url)`), preserving opt-in sign-in flows when re-enabled.

## Audit

### Callchain summary
- `toolkit/components/messaging-system/lib/SpecialMessageActions.sys.mjs:449` (`fxaSignInFlow`), `L915` (`SHOW_FIREFOX_ACCOUNTS`)
- `toolkit/components/satchel/integrations/FirefoxRelay.sys.mjs:866` (`enableIntegration`)

### Decision tree result
- Network? Yes (invokes `FxAccounts.config.promiseConnectAccountURI` and opens FxA tab)
- UI entry? Yes (onboarding / Relay prompt click actions)
- Branch: C (preserve opt-in flow when `patch.services.fxaccounts.enabled = false && identity.fxaccounts.enabled = true`, abort safely when disabled or URL null)
- Status: `patch_created`

### Layer choice
- Selected layer: L2/L3 toolkit caller adapters (`SpecialMessageActions`, `FirefoxRelay`) paired with L2 service guard (`134-fxaccounts.patch`).
- Rationale: Uses conjunctive guard `guardEnabled && (fxaDisabled || !url)` so `guard.enabled = true` protects disabled/null cases without ever blocking explicit FxA opt-in.

## Patch Implementation

### Files modified
- `toolkit/components/messaging-system/lib/SpecialMessageActions.sys.mjs` — returns `false` in `fxaSignInFlow()` and breaks in `SHOW_FIREFOX_ACCOUNTS` when guarded.
- `toolkit/components/satchel/integrations/FirefoxRelay.sys.mjs` — returns early before `openWebLinkIn(fxaUrl, "tab")` when guarded.

### Pref controls
- `patch.toolkit.fxa_callers.guard.enabled` (boolean, default `true`)

## Changelog

### 2026-12-07 - Initial patch for toolkit FxAccounts caller safety

- Created `142-toolkit-fxa-callers.patch` and `142-toolkit-fxa-callers-prefs.json` using conjunctive null/disabled gating (`guardEnabled && (fxaDisabled || !url)`).
