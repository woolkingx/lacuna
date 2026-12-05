---
number: 142
directory: toolkit
module: telemetry-default
status: patch_created
patch_file: 142-toolkit-telemetry-default.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-12
---

# 124-toolkit-telemetry-default

## Conclusion

- Patch: 124-toolkit-telemetry-default.patch
- Prefs: none (compile-time only)
- Forces `TelemetryPrefValue()` in `Preferences.cpp` to return false unconditionally for both Android and non-Android builds. Removes all channel-based conditional logic (nightly/beta/release/RC). Compile-time change; no runtime pref needed.

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。

### 2026-12-02 - 決策確認並依 ESR 153 重建 patch

- **決策：** 維持純編譯期修改（`Prefs: none`），將 `modules/libpref/Preferences.cpp` 內 Android（`Maybe<bool>`）與 Non-Android（`bool`）兩個 `TelemetryPrefValue()` 變體皆固定回傳 `Some(false)` / `false`；不與 `103-preferences` 的 `ReadSavedPrefs` 合併。
- **ESR 153 patch 重建與驗證：** 對齊 `firefox-esr-153.x`（`508788b6f83`）`modules/libpref/Preferences.cpp` L3848–3914（`Unused <<` 改 `(void)` 與行號下移），由 scoped `git diff`（`diff --check` 無錯誤）重建 `142-toolkit-telemetry-default.patch`，隨後以 `git apply -R` 還原 source（SHA256 `476305c99cccecd3550383ffc6690f72f2eb3e9fa9a6d3e2f3234f749de241ec` 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/142-telemetry-default-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；實際套用、編譯期設定與 runtime/Glean/pingsender 仍屬獨立驗收範圍。

### 2026-03-18 - Split from 103-preferences.patch

- Previously duplicated in 103-preferences.patch (same file, different concern)
- Now sole owner of TelemetryPrefValue() hunks in Preferences.cpp

### 2026-03-12 - Initial creation

- Both `TelemetryPrefValue()` variants (Android `Maybe<bool>`, non-Android `bool`) return false

### 2026-05-24 - Migrated from 124-toolkit/ to 142-toolkit/

- Directory collision cleanup (handbook topology debt). Patch file renamed `124-toolkit-telemetry-default.patch` → `142-toolkit-telemetry-default.patch`; YAML number 124 → 142.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／兩variant未套：**artifact正反向check均1，Preferences.cpp與HEAD一致。3848–3867的Android Maybe<bool>仍可因已有pref取Nothing、依MOZ_TELEMETRY_ON_BY_DEFAULT／beta取Some(true)；3882–3914 desktop仍有nightly／aurora／beta、nonofficial default、release-candidate beta等true分支。Unused改(void)等context drift使舊hunks不能直接套，不是效果已被上游等價實現；schema exists-and-applied未滿，改audit_pending。
- **完整Goal／ownership：**原要求Android Some(false)與desktop false兩variant無條件、全部channel／officiality都成立，不能只以目前ESR/release末端false或runtime pref控制替代。Android Setup只在Some時寫Default；desktop Setup:3920–3922寫並Lock的是computed值，可能true，不是全context false鎖。103另屬ReadSavedPrefs／custom pref integration，不合併回去或縮減本列sole TelemetryPrefValue ownership。
- **效果範圍：**這是toolkit.telemetry.enabled初始化邏輯，不是所有SDK／Glean／upload transport的全域關閉證明；不新增runtime knob或policy，未build／驗binary。fixed140原source未套與working140已有patch分開；不把繼承的channel行為說成153新回歸。
- **歷史保全：**以b8cee0544f8舊124 sole-owner split全文及cd420 May24遷移body核對；f78舊March18曾記restore-missing-patch，已由既有b8分工紀錄取代，未回退／改寫現有歷史。保留完整Goal／Mar18 split／Mar12 creation／May24 migration與patch_created:2026-03-12，不發明security_audit。
- **狀態／後續：**固定三人及parent核對後audit_pending；只更新status／last_updated並追加事實，未改source／artifact／prefs／sibling、未apply／build／runtime tests。待完整兩variant／全channel整合與另行授權驗收，不以native目前值宣稱完成。
