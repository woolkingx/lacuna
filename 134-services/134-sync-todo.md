---
number: 134
directory: services
module: sync
status: no_patch_needed
last_updated: 2026-12-03T02:42:59+08:00
security_audit: 2026-01-03
---

# 134-services-sync

## Conclusion

- Patch: none
- Prefs: none (controlled via FxAccounts disable)
- **Existing product decision remains:** Sync is controlled by `identity.fxaccounts.enabled = false`; no new Sync decision is requested.
- **ESR 153 recheck:** verify that Sync/Send Tab dependencies still have no bypass of the FxAccounts gate. Until recheck completes, lifecycle status is `audit_pending`.

## Recheck Scope

- Compare ESR 140/153 Sync initialization, Send Tab entrypoints, and dependent callers.
- **140→153 pref migration note:** recheck removed `identity.fxaccounts.oauth.enabled` and changed `services.sync.prefs.sync.*` entries, plus new Nimbus rollout and harmful-addon sync entries; old Sync allowlists must not be copied without checking the new surface.
- Confirm no independent Sync/Send Tab enable pref, provider, or fallback path bypasses FxAccounts.
- Record only coverage changes as `Observed / Inferred / UNKNOWN`; do not reopen the product decision.

## Changelog

### 2026-12-03 - Closed as no_patch_needed (covered by 134-identity-prefs.json single control point + TokenServer clearing)

- Re-checked ESR 153 `WeaveService.enabled`, `SyncScheduler`, `SyncedTabs`, and `browser-sync.js` Send Tab: with `identity.fxaccounts.enabled = false` and 7 FxA/Sync URLs including `identity.sync.tokenserver.uri` cleared in `134-identity-prefs.json`, no new Sync patch is needed; closed synchronously with `134-identity-todo.md` and `134-fxaccounts-todo.md` as `no_patch_needed`.
- Original files backed up in `.trash/134-identity-esr153-20261203/`; actual absence of Sync scheduling and Send Tab connections remains pending post-build live test verification.

### 2026-10-14 - ESR 153 dependency-gate recheck required

- Kept the existing FxAccounts single-gate decision for Sync and Send Tab.
- Changed lifecycle state to `audit_pending` only because ESR 153 coverage must be rechecked.
- No patch or new preference requested.
