---
number: 102
directory: browser
module: profiles
status: patch_created
patch_file: 102-profiles.patch
last_updated: 2026-12-03T20:22:00+08:00
patch_created: 2026-12-03
---

# 102-browser-profiles

Research provenance: [`2026-10-26-esr-153-102-profiles-research-report.md`](../docs/report/2026-10-26-esr-153-102-profiles-research-report.md)

## Conclusion

- **決策結果**：`patch_created`（[`102-profiles.patch`](./102-profiles.patch) + [`102-profiles-prefs.json`](./102-profiles-prefs.json)）。
- **新增 Patch Switch**：`"patch.browser.profiles.enabled": false`（搭配 `"browser.profiles.enabled": false`）。
- **核心理由**：ESR 153 即使設定 `browser.profiles.enabled = false`，`SelectableProfileService.#init()` 仍會在檢查 `isEnabled` 前呼叫 `await ProfilesDatastoreService.storeID`，觸發 `ProfilesDatastoreService.#initConnection()` → `maybeCreateStoreID()` → 建立 `Profile Groups/` 與 `<storeID>.sqlite` 單一共享 DB。此舉違反 Lacuna 隨身版「依不同目錄獨立隔離、不混用共享 DB」原則，且單靠原生 pref 擋不住。
- **Patch 實作**：
  - `toolkit/profile/ProfilesDatastoreService.sys.mjs`：於 `#init()` 與 `getStartupMigrationConnection()` 檢查 `patch.browser.profiles.enabled`（fallback `true`），為 `false` 時直接退出，徹底阻斷 `storeID`、`Profile Groups/` 與 `<storeID>.sqlite` 建立。
  - `browser/components/profiles/SelectableProfileService.sys.mjs`：於 `#getEnabledState()` 與 `#init()` 開頭檢查 `patch.browser.profiles.enabled`，為 `false` 時直接回傳 `false`／退出，避免預先註冊 Nimbus observer 或觸發 datastore 初始化。
  - 傳統 `profiles.ini`、`-P` / `-profile`、`about:profiles` 與 `201-portable` 獨立目錄機制完全保留且不受影響。

## Scope to verify later

- Trace the `browser.profiles.enabled` gate, profile selector／creation UI, startup initialization, and all caller conditions in ESR 153.
- Check whether the gate is overridden by channel, enterprise policy, distribution policy, or profile state.
- Separate local profile management from FxA／Sync, Backup archive／restore, containers, and portable profile handling.
- Compare LibreWolf, Mullvad, and Tor 153 profile treatment; do not infer from their unrelated Backup or FxA settings.
- Check whether an old ESR 140 channel-dependent pref or policy remains in Lacuna and whether it has stale polarity or precedence.
- Record `Observed`, `Inferred`, and `UNKNOWN`; no implementation until the product scope is explicit.

## Decision boundary

- Do not disable or enable Profiles solely because ESR 153 changes the upstream default.
- If Lacuna's portable profile model makes profile management redundant or risky, record that as a separate product decision before adding a pref or lock.
- Do not infer account／Sync／Backup behavior from the Profiles gate.

## Acceptance

- ESR 153 profile-management entrypoints and effective pref precedence are classified.
- Profile management is separated from Backup, FxA／Sync, containers, and portable-profile behavior.
- Any Lacuna action is supported by an explicit product decision and bounded source verification.

## Changelog

### 2026-12-03 - 建立 102-profiles.patch 並新增 patch switch 徹底關閉單一共享 DB

- 確認僅靠 `browser.profiles.enabled = false` 無法阻擋 `SelectableProfileService.#init()` 先行呼叫 `ProfilesDatastoreService.storeID` 並建立 `Profile Groups/<storeID>.sqlite` 共享 DB。
- 改採 `patch_created`：建立 `102-profiles.patch`（於 `ProfilesDatastoreService.sys.mjs` 與 `SelectableProfileService.sys.mjs` 加入 `patch.browser.profiles.enabled` switch，預設 fallback `true`），並在 `102-profiles-prefs.json` 設 `"patch.browser.profiles.enabled": false`。
- 驗證 `sha256` 還原一致與 `git apply --check` 通過；傳統 `profiles.ini`／`-P`／`-profile`／`201-portable` 獨立目錄維持不變。

### 2026-12-03 - 決策採 prefs_only 關閉上游 Selectable Profiles（禁止共享 DB）

- 依 owner 建築決策採 `prefs_only`，建立 `102-profiles-prefs.json` 設定 `"browser.profiles.enabled": false`（`patch_file: none`）。
- 確認 Mozilla Selectable Profiles 的共享 SQLite datastore（`storeID`）會將多設定檔資訊混在同一 DB，不符合隨身版「依不同目錄完全隔離」原則；未來若有隨身多設定檔需求將另案以獨立目錄模型設計。
- 原檔備份於 `.trash/102-profiles-esr153-20261203/`；統合階段可視需要於 `200-ui` 評估 `BlockAboutProfiles`。

### 2026-10-15 - Recorded ESR 153 Profiles preference migration

- Added a dedicated todo because `browser.profiles.enabled` changes scope between ESR 140 and ESR 153.
- Deferred product decision and implementation pending bounded caller and policy analysis.

### 2026-12-03 - ESR 153.8 Nimbus Profiles Datastore 同步與 Arkenfox 跨 Profile 警告待辦

- **Observed 缺口：**`153.8.0esr` 新增以下預設為 `true` 的 prefs 尚未納入 `prefs-template.js`：
  - `nimbus.profilesdatastoreservice.read.enabled`
  - `nimbus.profilesdatastoreservice.sync.enabled`
  - `services.sync.prefs.sync.nimbus.rollouts.enabled`
- **Resolved：**已於 `102-profiles-prefs.json` 補齊 `nimbus.profilesdatastoreservice.{read,sync}.enabled = false` 與 `services.sync.prefs.sync.nimbus.rollouts.enabled = false`。
