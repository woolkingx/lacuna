---
number: 102
directory: browser
module: browser
status: prefs_only
last_updated: 2026-12-03T01:51:13+08:00
---

# 102-browser

## Conclusion

- Patch: none for the `102-browser` master index.
- Prefs: `102-browser-prefs.json` (historical 85-key master baseline plus the three current Backup guard entries; current artifact has 88 unique keys).
- Master index for browser-level prefs (speculative connect, Places, misc). Existing browser-level policy remains prefs/index-owned; no new browser-wide source patch or global master switch is authorized.
- **Portable product decision (2026-10-14):** Browser Backup is not retained. Lacuna's profile is already portable; creating a second archive containing profile data is redundant and increases sensitive-copy risk.
- Backup is now an explicit delegated child exception: see [`102-backup-todo.md`](102-backup-todo.md), [`102-backup.patch`](102-backup.patch), and the Backup entries in [`102-browser-prefs.json`](102-browser-prefs.json). The child artifact is structurally verified but does not establish integrated build, runtime, network, or product acceptance.
- Existing native policy remains authoritative: `browser.backup.enabled=false`, `browser.backup.scheduled.enabled=false`, and backup fallback download URLs are empty. The Backup child guards do not redefine those native prefs or create a master transport switch.
- `browser.backup.archive.enabled` and `browser.backup.restore.enabled` remain independent native status paths. Their manual/shared behavior is owned by the Backup child plan; no additional browser-master override is added.

## Changelog

### 2026-12-03 - 結案為 prefs_only（清理退休與重複 key 並收斂主索引）

- 依 owner 決策結案為 `prefs_only`（`Patch: none`）：確認 `102-backup-todo.md`（`patch_created`）與全部 `102-browser` 子模組皆已收斂。
- 清理 `102-browser-prefs.json`：移除已隨 `102-taskbartabs` 退休的 `patch.browser.taskbar.previews.favicon.network`，並去除重複的 `browser.newtabpage.activity-stream.discoverystream.enabled`。
- 原檔備份於 `.trash/102-browser-esr153-20261203/`；整合生成與實際 runtime 行為留待統合及 build 後 live test 驗證。

### 2026-10-14 - Disable Browser Backup for portable product scope

- Recorded the product decision not to retain Firefox Browser Backup in the portable Lacuna profile.
- Kept the existing prefs-only disablement; no source patch or redundant override was added.
- Deferred archive/restore changes unless bounded source verification proves an independent bypass; any confirmed bypass requires its own source gate patch, not merely an added pref.

### 2026-10-29 - Master index reconciliation

- Read back the existing [`102-browser` research report](../docs/report/2026-10-26-esr-153-102-browser-research-report.md) and the enhancement scout/plan.
- Kept the master as a prefs/index scope with no `102-browser.patch`.
- Reconciled Backup as a delegated child artifact; sibling 102 todos remain independent.
- Recorded the current 88-key artifact distinction without rewriting the historical 85-key research baseline.
- Kept `audit_pending`: generated/effective prefs, integrated build, runtime manual/shared flows, captured network behavior, and product acceptance remain UNKNOWN.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**JSON 的 85 個 effective pref 均與 generated template 名稱／型別／值一致；raw JSON 的 discoverystream.enabled 有兩個同為 false 的 key，屬同值重複，非 generated 值衝突。沒有藉此改寫其他 feature todo 的決策。
- **實際 Backup gate 缺口：**BrowserGlue 只在 normal startup 以 master pref 控制初始化；`browser/components/backup/actors/BackupUIParent.sys.mjs` constructor 直接呼叫 `BackupService.init()`，service 的 static init 沒有相同 master gate。`browser/components/preferences/config/account-sync.mjs` 的 backup visible 計算亦直接 init。
- **Observed：**`BackupService.sys.mjs` 的 archiveEnabledStatus／restoreEnabledStatus 僅檢查各自 pref、Nimbus／SQLite 等條件；createBackup／recoverFromBackupArchive 使用各自 status，不以 browser.backup.enabled 為共同 gate。非 macOS upstream archive／restore 預設 true。因此目前 master=false、scheduled=false 與 fallback URLs 空值未閉合原 portable 不保留 Backup 的決策；這是有界 source bypass 證據，不是已執行 runtime 備份。
- **狀態結論：**固定 team 與 parent 核對後 `prefs_only` → `audit_pending`。保留原 2026-10-14 goal／rules／本文及現在 JSON 值；依原決策，剩餘工作是獨立 source gate／等效既有 gate 證明及 UI／archive／restore 路徑核對，不以新增 override pref 代替。獨立 `102-backup-todo.md` 原已 audit_pending，不因本次檢查改為完成。
- **UNKNOWN：**實際 profile／package delivery、所有有效 configure／policy 組合及 runtime／network outcome；本輪未 configure／build／runtime test，未新增 patch、pref 或改動 source。
