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
- **ESR 153 recheck:** verify that Sync／Send Tab dependencies still have no bypass of the FxAccounts gate. Until recheck completes, lifecycle status is `audit_pending`.

## Recheck Scope

- Compare ESR 140／153 Sync initialization, Send Tab entrypoints, and dependent callers.
- **140→153 pref migration note:** recheck removed `identity.fxaccounts.oauth.enabled` and changed `services.sync.prefs.sync.*` entries, plus new Nimbus rollout and harmful-addon sync entries; old Sync allowlists must not be copied without checking the new surface.
- Confirm no independent Sync／Send Tab enable pref, provider, or fallback path bypasses FxAccounts.
- Record only coverage changes as `Observed / Inferred / UNKNOWN`; do not reopen the product decision.

## Changelog

### 2026-12-03 - 配對結案為 no_patch_needed（由 134-identity-prefs.json 單一控制點＋TokenServer 清空覆蓋）

- 複查 ESR 153 `WeaveService.enabled`、`SyncScheduler`、`SyncedTabs` 與 `browser-sync.js` Send Tab：在 `identity.fxaccounts.enabled = false` 並於 `134-identity-prefs.json` 清空 `identity.sync.tokenserver.uri` 等 7 項 FxA／Sync URL 後，無須新增 Sync patch；與 `134-identity-todo.md`、`134-fxaccounts-todo.md` 同步結案為 `no_patch_needed`。
- 原檔備份於 `.trash/134-identity-esr153-20261203/`；實際無 Sync 排程與無 Send Tab 連線留待 build 後 live test 驗證。

### 2026-10-14 - ESR 153 dependency-gate recheck required

- Kept the existing FxAccounts single-gate decision for Sync and Send Tab.
- Changed lifecycle state to `audit_pending` only because ESR 153 coverage must be rechecked.
- No patch or new preference requested.
