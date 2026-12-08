---
number: 134
directory: services
module: identity
status: prefs_only
last_updated: 2026-12-07T20:42:00+08:00
---

# 134-services-identity

## Conclusion

- Patch: none (runtime URL/pairing guards implemented in sibling `134-fxaccounts.patch`)
- Prefs: 134-identity-prefs.json
- Identity service prefs (FxAccounts disable, auth endpoint clearing). Paired with `134-fxaccounts` (`patch.services.fxaccounts.enabled`) and `200-ui/lacuna.js` opt-in linkage (`clearUserPref` restores all 7 cleared URLs and `pairing.enabled` when user opts in; re-clears on re-lock).

- **Decision:** `prefs_only` (`Patch: none`; in `134-identity-prefs.json`, in addition to `identity.fxaccounts.enabled: false`, added `identity.fxaccounts.pairing.enabled: false` and cleared 7 FxA/OAuth/Pairing/TokenServer URL prefs as defense-in-depth, paired with `134-fxaccounts.patch` for null-safe handling and `200-ui` for opt-in recovery).

## Changelog

### 2026-12-07 - Paired 134-identity-prefs.json with 134-fxaccounts.patch and 200-ui opt-in restoration

- Kept all 7 cleared URLs and `identity.fxaccounts.enabled = false` / `pairing.enabled = false` in `134-identity-prefs.json` as defense-in-depth defaults.
- Linked `identity.fxaccounts.enabled` with `patch.services.fxaccounts.enabled` (`134-fxaccounts.patch`) and `200-ui/lacuna.js` so opt-in clears empty user overrides via `Services.prefs.clearUserPref` instead of leaving endpoints permanently broken.

### 2026-12-03 - Completed FxA/Sync endpoint clearing and closed synchronously with fxaccounts/sync as prefs_only

- Following the owner's decision to be thorough, kept `identity.fxaccounts.enabled: false` in `134-identity-prefs.json`, added `identity.fxaccounts.pairing.enabled: false`, and cleared 7 FxA/OAuth/Pairing/TokenServer URL prefs (key names verified against ESR 153 `firefox.js` and `all.js`).
- Closed synchronously with `134-fxaccounts-todo.md` and `134-sync-todo.md`; original files backed up in `.trash/134-identity-esr153-20261203/`. Actual account-free connection blocking and UI hiding remain pending post-build live test verification.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / Single existing control:** JSON only has `identity.fxaccounts.enabled=false`, consistent with the template's single `false`/bool, with no auth endpoint overrides; preserve original Goal and values, and do not fabricate configuration for the original auth endpoint text. Referenced 134-fxaccounts still retains the existing single-gate disable decision and dependency recheck; this round does not modify it and does not re-request a product decision on disabling FxA.
- **Effective parts are not UI bypass:** In 153 `services/fxaccounts/FxAccounts.sys.mjs:601`, `getSignedInUser` awaits `signOut` and returns `null` when disabled, while `setSignedInUser` at 1039 is what rejects sign-in; `services/sync/Weave.sys.mjs:142-146` `enabled` checks the master gate. `browser/base/content/browser-sync.js:603-615` returns when `FXA_ENABLED=false`, before `EnsureFxAccountsWebChannel` at 670; UI initialization cannot be said to bypass independently. Related core/UI sources were verified consistent with HEAD, and fixed140 has the same main gate shape—do not claim 153 newly removed it.
- **Unclosed backend effects:** `current`/`verified`/`session-token` wrappers at `FxAccounts.sys.mjs:816/827/843` read retained `accountState` directly without the same master check; OAuth flow at 1253/1269 can use cache or initiate fetch via `withSessionToken`. `signOut` at 1147-1171, when `localOnly` is unspecified, schedules background `_signOutServer` (1186+), which under credential conditions can revoke session/OAuth and unsubscribe; `false` does not automatically guarantee completely network-free behavior. These are conditional capabilities and cleanup flows, not observed startup requests or proof that all callers will automatically trigger them; full lifecycle/dependency gate coverage for the current original disable goal remains insufficient, so status was changed to `audit_pending` rather than downgrading solely due to sibling pending.
- **Endpoint / permission boundaries:** Auth default is at `modules/libpref/init/all.js:3840`, profile/OAuth/tokenserver defaults at `browser/app/profile/firefox.js:2320/2323/2332`; autoconfig defaults to empty, and `FxAccountsConfig.sys.mjs` around 268 returns when no URL is present—do not claim it will inevitably fetch config. Preserve the existing single control and all original Goals without opting to add endpoint bans, switch to multi-toggle, retire features, or alter remote-cleanup security policy; verification evidence along the existing gate remains pending.
- **UNKNOWN / metadata:** Only modified `status`/`last_updated` and appended this section, preserving original `f78d` body text; originally had no `patch_created`/`security_audit`, so did not import sibling Jan03. Did not modify source/JSON/template/policy, build, or run runtime tests; actual profile, warm credentials, pending operations, SendTab/Monitor, and network results remain unverified—do not claim full FxAccounts/Sync shutdown PASS.
