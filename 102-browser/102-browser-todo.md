---
number: 102
directory: browser
module: browser
status: prefs_only
last_updated: 2026-12-08T12:20:00+08:00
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

### 2026-12-08 - Disabled Rust ContextId component and rotation

- Added `"browser.contextual-services.contextId.rust-component.enabled": false` and `"browser.contextual-services.contextId.rotation-in-days": 0` to `102-browser-prefs.json` so `ContextId` does not initialize `RustContextId` at startup (startup-only toggle; restart applies changes cleanly).

### 2026-12-03 - Closed as prefs_only (cleaned retired and duplicate keys, converged master index)

- Closed as `prefs_only` (`Patch: none`) per owner decision: confirmed `102-backup-todo.md` (`patch_created`) and all `102-browser` submodules have converged.
- Cleaned `102-browser-prefs.json`: removed `patch.browser.taskbar.previews.favicon.network` retired with `102-taskbartabs`, and removed duplicate `browser.newtabpage.activity-stream.discoverystream.enabled`.
- Original file backed up in `.trash/102-browser-esr153-20261203/`; integrated generation and actual runtime behavior remain to be verified by integration and post-build live tests.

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

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed:** All 85 effective prefs in the JSON match the generated template in name, type, and value; the raw JSON has two `discoverystream.enabled` entries both set to `false`, which is a same-value duplicate rather than a generated-value conflict. No other feature todo decisions were rewritten based on this.
- **Actual Backup gate gap:** `BrowserGlue` only controls initialization via the master pref during normal startup; the `browser/components/backup/actors/BackupUIParent.sys.mjs` constructor calls `BackupService.init()` directly, and the service's static init lacks the same master gate. The backup visibility calculation in `browser/components/preferences/config/account-sync.mjs` also initializes directly.
- **Observed:** `archiveEnabledStatus` / `restoreEnabledStatus` in `BackupService.sys.mjs` only check their respective prefs, Nimbus/SQLite, and related conditions; `createBackup` / `recoverFromBackupArchive` use their respective statuses and do not use `browser.backup.enabled` as a shared gate. Upstream archive/restore defaults to `true` on non-macOS. Therefore, the current `master=false`, `scheduled=false`, and empty fallback URLs do not close the original portable decision not to retain Backup; this is bounded source bypass evidence, not evidence that runtime backup executed.
- **Status conclusion:** After verification by the fixed team and parent, `prefs_only` -> `audit_pending`. Retained the original 2026-10-14 goal, rules, body text, and current JSON values; per the original decision, remaining work is proving an independent source gate or equivalent existing gate and verifying UI/archive/restore paths rather than adding override prefs. The standalone `102-backup-todo.md` was already `audit_pending` and is not marked complete by this inspection.
- **UNKNOWN:** Actual profile/package delivery, all valid configure/policy combinations, and runtime/network outcomes; no configure, build, or runtime tests were run in this round, and no patches, prefs, or source changes were added.
