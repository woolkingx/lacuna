---
number: 134
directory: services
module: fxaccounts
status: patch_created
patch_file: 134-fxaccounts.patch
last_updated: 2026-12-08T22:40:00+08:00
patch_created: 2026-12-07
patch_updated: 2026-12-08
security_audit: 2026-01-03
---

# 134-services-fxaccounts

## Conclusion

- Patch: 134-fxaccounts.patch
- Prefs: patch.services.fxaccounts.enabled (default true; paired with 134-identity-prefs.json identity.fxaccounts.enabled = false)
- Enforces FxAccounts/Pairing disable in `FxAccounts`, `FxAccountsConfig`, and `FxAccountsPairing` so disabled state or empty endpoint URLs return `false`/`null` cleanly instead of throwing `TypeError: URL constructor` or prompting Primary Password.
- **2026-12-08 (Batch 5 `OPT-14`):** Added `FxAccounts.canConnectAccount()` guard in `services/fxaccounts/FxAccounts.sys.mjs` returning `Promise.resolve(false)` when `patch.services.fxaccounts.enabled || !identity.fxaccounts.enabled` (preserving L3 `guard.enabled` tier in `102-fxaccounts-callers.patch`, where `browser-sync.js` restored upstream `if (!(await FxAccounts.canConnectAccount()))` lines behind additive early-returns).

## Audit

### Callchain summary
- Upstream callers: `browser/components/preferences/sync.js`, `browser/components/preferences/config/account-sync.mjs`, `browser/base/content/browser-sync.js`, `AboutWelcomeParent.sys.mjs`, `UITour.sys.mjs`, `opentabs.mjs`, `firefox-view-tabs-setup-manager.sys.mjs`, `AccountsGlue.sys.mjs`, `AboutLoginsParent.sys.mjs`, `preferences/main.js`, `SpecialMessageActions.sys.mjs`, `FirefoxRelay.sys.mjs`
- L2 owner: `services/fxaccounts/FxAccountsConfig.sys.mjs` (`promise*URI` -> `_buildURL` -> `ensureConfigured`) and `services/fxaccounts/FxAccountsPairing.sys.mjs`

### Decision tree result
- Network? Yes (`fetchConfigDocument`, `FxAccountsPairingChannel`, FxA web flows)
- UI entry? Yes (`about:preferences#sync` and `about:preferences#lacuna` opt-in toggle)
- Branch: C (preserve reachable UI opt-in while blocking background/uninitiated flows)
- Status: `patch_created`

### Layer choice
- Selected layer: L2 (`FxAccountsConfig` / `FxAccountsPairing`), paired with caller guards in `102-fxaccounts-callers.patch` and `142-toolkit-fxa-callers.patch` and UI opt-in endpoint restoration in `200-ui/lacuna.js`.
- Rationale: Blocking only via `identity.fxaccounts.enabled = false` + clearing `identity.fxaccounts.remote.root = ""` caused `FxAccountsConfig._buildURL()` (`FxAccountsConfig.sys.mjs:163`) to execute `new URL(path, "")` and throw `TypeError` on `about:preferences` startup. Adding an L2 switch with hierarchical `patch || !native` check and `null` returns avoids exceptions and preserves self-hosted/default recovery when opted in.

## Patch Implementation

### Files modified
- `services/fxaccounts/FxAccountsConfig.sys.mjs` — adds `_isFxAccountsDisabled()` (`patch.services.fxaccounts.enabled || !identity.fxaccounts.enabled`), short-circuits `promiseSetPasswordURI`, `_buildURL` (before `ensureConfigured()` for disable state; after `ensureConfigured()` for empty `ROOT_URL`), `ensureConfigured`, `updateConfigURLs` (also checking `!config`), `fetchConfigDocument`, and `resetConfigURLs` (preserving cleared defaults while disabled).
- `services/fxaccounts/FxAccountsPairing.sys.mjs` — aborts `FxAccountsPairingFlow.start` before opening a WebSocket when disabled or URI missing, and exits cleanly in `onPairingChannelMessage` when `oauthUri` is `null`.

### Pref controls
- `patch.services.fxaccounts.enabled` (boolean, default `true`)
- Linked with `identity.fxaccounts.enabled` (default `false`), 7 endpoint URLs in `134-identity-prefs.json`, and one-way `patch.ui.preferences.sync.hide` via `200-ui/lacuna.js`.

## Changelog

### 2026-12-07 - Created 134-fxaccounts.patch for hierarchical gating and null-safe contracts

- Promoted from `no_patch_needed` to `patch_created` (`134-fxaccounts.patch` + `134-fxaccounts-prefs.json`).
- Eliminated `TypeError: URL constructor:  is not a valid URL.` (`FxAccountsConfig.sys.mjs:163`) when endpoints are cleared.
- Guarded `promiseSetPasswordURI`, `resetConfigURLs`, `updateConfigURLs`, and `FxAccountsPairing` against null/disabled bypasses while allowing opt-in restoration via `200-ui/lacuna.js` (`clearUserPref` on all 7 URLs).

### 2026-12-03 - Closed as no_patch_needed (covered by 134-identity-prefs.json single control point + endpoint clearing)

- Re-checked ESR 153 `FxAccounts.sys.mjs`, `Weave.sys.mjs`, `browser-sync.js`, `AboutProtectionsParent`, and `LoginBreaches`: under a portable profile without legacy accounts, `identity.fxaccounts.enabled = false` combined with `pairing.enabled = false` and clearing 7 FxA/TokenServer URLs added in `134-identity-prefs.json` fully covers FxAccounts, Send Tab, Sync, and Monitor dependencies; closed synchronously with `134-identity-todo.md` and `134-sync-todo.md` as `no_patch_needed`.
- Original files backed up in `.trash/134-identity-esr153-20261203/`; actual zero runtime network connections remain pending post-build live test verification.

### 2026-10-14 - ESR 153 dependency-gate recheck required

- Kept the existing FxAccounts disable decision and single-gate principle.
- Changed lifecycle state to `audit_pending` only because the ESR 153 coverage must be rechecked.
- No patch or new preference requested.
