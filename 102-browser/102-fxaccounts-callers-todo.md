---
number: 102
directory: browser
module: fxaccounts-callers
status: patch_created
patch_file: 102-fxaccounts-callers.patch
last_updated: 2026-12-08T22:42:00+08:00
patch_created: 2026-12-07
patch_updated: 2026-12-08
---

# 102-browser-fxaccounts-callers

## Conclusion

- Patch: 102-fxaccounts-callers.patch
- Prefs: patch.browser.fxaccounts.guard.enabled (default true)
- Synchronizes all browser callers of `FxAccountsConfig` (`sync.js`, `account-sync.mjs`, `browser-sync.js`, `AboutWelcomeParent.sys.mjs`, `opentabs.mjs`, `firefox-view-tabs-setup-manager.sys.mjs`, `UITour.sys.mjs`, `AccountsGlue.sys.mjs`, `AboutLoginsParent.sys.mjs`, `fxaccounts-button.mjs`, `preferences/main.js`) using conjunctive safety gating `guardEnabled && (fxaDisabled || !url)`.
- **2026-12-08 (Batch 5 `OPT-14`):** Restored upstream `if (!(await FxAccounts.canConnectAccount()))` lines in `browser-sync.js` behind additive `_isFxACallerGuarded()` early-returns (`0` deletions in `browser-sync.js`), paired with the new L2 `FxAccounts.canConnectAccount()` guard in `134-services/134-fxaccounts.patch`.

## Audit

### Callchain summary
- `browser/components/preferences/sync.js:109,376,424` and `account-sync.mjs:659` (`about:preferences` startup `FxAccountsConfig.sys.mjs:163` `TypeError` triggers)
- `account-sync.mjs:210,226,242,384-393` (`verifiedManage.getControlConfig()` fallback `href ?? "https://accounts.firefox.com/settings"`)
- `browser/base/content/browser-sync.js:1686,1694,1702,1772,1788,2231,2737,2755,2768`
- `browser/components/aboutwelcome/actors/AboutWelcomeParent.sys.mjs:257`
- `browser/components/firefoxview/opentabs.mjs:878`, `firefox-view-tabs-setup-manager.sys.mjs:584,592`
- `browser/components/uitour/UITour.sys.mjs:523` (`new URL(uri)`)
- `browser/components/AccountsGlue.sys.mjs:414`
- `browser/components/aboutlogins/AboutLoginsParent.sys.mjs:848`, `content/components/fxaccounts-button.mjs:44`
- `browser/components/preferences/main.js:924`

### Decision tree result
- Network? Yes (invokes `FxAccountsConfig.promise*URI` or opens FxA web content)
- UI entry? Yes (preferences, toolbar sync, Firefox View, AboutLogins, AboutWelcome, UITour)
- Branch: C (preserve opt-in flow when `patch.services.fxaccounts.enabled = false && identity.fxaccounts.enabled = true`, abort safely when disabled or URL null)
- Status: `patch_created`

### Layer choice
- Selected layer: L1/L2 browser callers paired with L2 service (`134-fxaccounts.patch`) and `200-ui/lacuna.js` endpoint restoration.
- Rationale: Using conjunctive `guardEnabled && (fxaDisabled || !url)` avoids blocking users who opt in to FxAccounts via `about:preferences#lacuna` while stopping startup URI errors and null-href/hardcoded-settings fallbacks.

## Patch Implementation

### Files modified
- `browser/components/preferences/sync.js` — skips startup/action URI lookups when guarded and ignores null URLs.
- `browser/components/preferences/config/account-sync.mjs` — adds `isFxACallerGuarded()`, suppresses startup `promiseConnectDeviceURI`, returns `{}` in `verifiedManage.getControlConfig()` without falling back to `accounts.firefox.com`, and guards sign-in/re-sign-in/CWTS paths.
- `browser/base/content/browser-sync.js` — adds `gSync._isFxACallerGuarded()` across all 9 `FxAccounts.config.promise*URI` callers.
- `browser/components/aboutwelcome/actors/AboutWelcomeParent.sys.mjs` — returns `null` for `AWPage:FXA_METRICS_FLOW_URI` when guarded.
- `browser/components/firefoxview/opentabs.mjs` & `firefox-view-tabs-setup-manager.sys.mjs` — returns before marking `didFxaTabOpen` or calling `switchToTabHavingURI`/`openTabInWindow(null)`.
- `browser/components/uitour/UITour.sys.mjs` — returns cleanly before `new URL(uri)` when guarded or `uri` is null.
- `browser/components/AccountsGlue.sys.mjs` — returns cleanly when guarded or `url` is null.
- `browser/components/aboutlogins/AboutLoginsParent.sys.mjs` & `fxaccounts-button.mjs` — returns `accountURL: null` when guarded and removes `href` attribute instead of setting `"null"`.
- `browser/components/preferences/main.js` — guards `onGetStarted` before `win.gBrowser.addWebTab(url)`.

### Pref controls
- `patch.browser.fxaccounts.guard.enabled` (boolean, default `true`)

## Changelog

### 2026-12-07 - Initial patch covering all browser FxAccountsConfig callers

- Created `102-fxaccounts-callers.patch` and `102-fxaccounts-callers-prefs.json` using conjunctive safety gating (`guardEnabled && (fxaDisabled || !url)`).
- Verified sequential clean apply ordering alongside `102-translations.patch` on `browser/components/preferences/main.js`.
