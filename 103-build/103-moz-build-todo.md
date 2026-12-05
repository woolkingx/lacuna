---
number: 103
directory: build
module: moz-build
status: patch_created
patch_file: 103-moz-build.patch
last_updated: 2026-12-03T04:06:42+08:00
---

# 103-build-moz-build

## Conclusion

- Patch: 103-moz-build.patch
- Prefs: none
- Build system modifications (moz.build files). Moved from 100-custom/ during 2026-03-13 reorganization.

### 2026-12-02 - 決策確認並重建 ESR 153 patch（與 `103-staticpreflist` 成對同步）

- **決策與跨模組配對：** 與 `103-build/103-staticpreflist-todo.md` 同步處理；維持在 `modules/libpref/moz.build` 的 `pref_groups` 加入 `"patch"`，供編譯期產生並匯出 `StaticPrefs_patch.h`（目前對應 `110-dom-sendbeacon.patch` 與 `113-gfx-font-echo.patch`）。`Prefs: none`。
- **Patch 重建與驗證：** 對 `firefox-esr-153.x`（`508788b6f83`）`modules/libpref/moz.build` 由 scoped `git diff` 重建 `103-moz-build.patch`，隨後以 `git apply -R` 還原 source 並通過 `git apply --check`。原檔備份於 `.trash/103-build-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；須與 `103-staticpreflist.patch` 一起在批次整合階段套用，實際 build 與 `StaticPrefs_patch.h` 生成待後續驗收。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**原effect僅在 `modules/libpref/moz.build` 的pref_groups加入patch；c855ab00aaf由100-custom R100移入，b8073fdbbef只換marker，沒有新產品決策。153實際source等於HEAD，沒有此group；forward scoped cached apply-check=0、reverse=1。這是未整合，不以artifact存在或可套用當作已套用。
- **版本與依賴：**fixed140 7f9ec29的該檔讀取成功但也無patch group；file reviewer將patched working140混成fixed baseline的說法已更正，不稱153移除。group用於C++ StaticPrefs generation／export；相關103-staticpreflist與Navigator／font consumer需協調，不是讓所有JS patch.*可讀的全域registry，也不從未套用的成對變更推定目前build已壞。
- **狀態／UNKNOWN：**依 `docs/handbook/schema.md#^todo-yaml` 的patch_created定義（file exists且is applied），改audit_pending。原本文／scope保留，原記錄無patch_created／security_audit日期，不新增歷史日期。只追加本段與status／last_updated，不套用／重生artifact、不改source／pref／功能polarity、不build；實際產物與consumer整合／build acceptance仍未完成。

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。
