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

- Compare ESR 140／153 FxAccounts initialization and dependent-service callers.
- Confirm Send Tab has no independent enable path or unauthenticated fallback.
- Confirm Sync and Monitor remain dependent on FxAccounts.
- Record only coverage changes as `Observed / Inferred / UNKNOWN`; do not redesign the existing gate.

## Changelog

### 2026-12-03 - 配對結案為 no_patch_needed（由 134-identity-prefs.json 單一控制點＋端點清空覆蓋）

- 複查 ESR 153 `FxAccounts.sys.mjs`、`Weave.sys.mjs`、`browser-sync.js`、`AboutProtectionsParent` 與 `LoginBreaches`：在無舊帳號的隨身設定檔下，`identity.fxaccounts.enabled = false` 搭配 `134-identity-prefs.json` 新增的 `pairing.enabled=false` 與 7 項 FxA／TokenServer URL 清空，已完整覆蓋 FxAccounts、Send Tab、Sync 與 Monitor 依賴；與 `134-identity-todo.md`、`134-sync-todo.md` 同步結案為 `no_patch_needed`。
- 原檔備份於 `.trash/134-identity-esr153-20261203/`；實際運行期無連線留待 build 後 live test 驗證。

### 2026-10-14 - ESR 153 dependency-gate recheck required

- Kept the existing FxAccounts disable decision and single-gate principle.
- Changed lifecycle state to `audit_pending` only because the ESR 153 coverage must be rechecked.
- No patch or new preference requested.
