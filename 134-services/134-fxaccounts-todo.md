---
number: 134
directory: services
module: fxaccounts
status: no_patch_needed
last_updated: 2026-12-03T02:42:59+08:00
security_audit: 2026-01-03
---

# 134-services-fxaccounts

## Conclusion

- Patch: none
- Prefs: none (controlled via 134-identity-prefs.json)
- **Existing product decision remains:** `identity.fxaccounts.enabled = false` is the single control point; no new product decision is requested.
- **ESR 153 recheck:** verify that FxAccounts, Sync, Send Tab, and Monitor still cannot bypass this gate. Until recheck completes, lifecycle status is `audit_pending`.

## Recheck Scope

- Compare ESR 140/153 FxAccounts initialization and dependent-service callers.
- Confirm Send Tab has no independent enable path or unauthenticated fallback.
- Confirm Sync and Monitor remain dependent on FxAccounts.
- Record only coverage changes as `Observed / Inferred / UNKNOWN`; do not redesign the existing gate.

## Changelog

### 2026-12-03 - Closed as no_patch_needed (covered by 134-identity-prefs.json single control point + endpoint clearing)

- Re-checked ESR 153 `FxAccounts.sys.mjs`, `Weave.sys.mjs`, `browser-sync.js`, `AboutProtectionsParent`, and `LoginBreaches`: under a portable profile without legacy accounts, `identity.fxaccounts.enabled = false` combined with `pairing.enabled = false` and clearing 7 FxA/TokenServer URLs added in `134-identity-prefs.json` fully covers FxAccounts, Send Tab, Sync, and Monitor dependencies; closed synchronously with `134-identity-todo.md` and `134-sync-todo.md` as `no_patch_needed`.
- Original files backed up in `.trash/134-identity-esr153-20261203/`; actual zero runtime network connections remain pending post-build live test verification.

### 2026-10-14 - ESR 153 dependency-gate recheck required

- Kept the existing FxAccounts disable decision and single-gate principle.
- Changed lifecycle state to `audit_pending` only because the ESR 153 coverage must be rechecked.
- No patch or new preference requested.
