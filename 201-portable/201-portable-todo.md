---
number: 201
directory: portable
module: portable
status: patch_created
patch_file: 201-portable.patch
last_updated: 2026-12-03T03:06:15+08:00
patch_created: 2026-01-11
patch_updated: 2026-12-03
---

# 201-portable

## Conclusion

- Patch: 201-portable.patch
- Prefs: 201-portable-prefs.json
- Always-on portable mode: all data stored in `<exe_dir>/data/`. Patch inserts portable path logic at the top of `GetUserDataDirectoryHome()` with auto-creation and logging. No mode toggle; Lacuna is always portable.

## Changelog

### 2026-12-03 - 重建 201-portable.patch 適配 ESR 153 並修正跨平台 UTF-8 log（結案為 patch_created）

- 依 owner 決策重建 `201-portable.patch` 適配 ESR 153 `toolkit/xre/nsXREDirProvider.cpp`（`L1107` `GetUserDataDirectoryHome()`），完整保留永遠隨身模式、`<exe_dir>/data/`、自動建立 `0700` 與 `ALREADY_EXISTS` 處理。
- 修正跨平台編譯格式問題：將 `printf` 中的 `%ls` + `path.get()`（UTF-16 `char16_t*`）改為 `%s` + `NS_ConvertUTF16toUTF8(path).get()`，確保 Windows／Linux／macOS 編譯與 log 一致。
- 原檔備份於 `.trash/201-portable-esr153-20261203/`；`nsXREDirProvider.cpp` 已還原（`sha256` 一致），`git apply --check` 通過；實際編譯與 `<exe_dir>/data/` 隨身執行留待 build 後 live test 驗證。

### 2026-03-14 - Rebuilt patch for ESR 140

- Original delta patch assumed pre-existing portable base code (from firefox-release)
- Regenerated as complete insertion (38 lines) against clean ESR 140 source
- Logic unchanged; verified with `git apply --check`

### 2026-01-18 - Added logging

- Printf logging for portable data directory path

### 2026-01-11 - Initial creation

- Portable mode via `GetUserDataDirectoryHome()` override

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **完整Goal／資產：**保留always-on、無mode toggle、binary/data path、auto-create、Jan18 logging與38行完整insertion；201-portable-prefs.json的preferences={}是intentional，不創造新pref或替代關閉策略。不是僅檢查hunk，亦不把portable改成OS預設profile路徑。
- **應用缺口：**153 target toolkit/xre/nsXREDirProvider.cpp與HEAD一致，forward check exit0只證applicable，reverse exit1是FAIL；原portable block未applied。Native GetUserDataDirectoryHome:1107+仍走OS home/cache並無此portable行為。Fixed140 7f9ec29..實讀同函數也無portable，file reviewer已撤回模糊reverse-checks；working140不能替代fixedupstream或153 integration證據。
- **Path／各分支：**153 Initialize:143–153用XRE_GetBinaryPath→GetParent(mGREBinDir)，故anchor是binary parent，Mac是Contents/MacOS不是.app parent。Artifact在GetUserDataDirectoryHome前段取該dir/data，existing／create0700／ALREADY_EXISTS均return+log，normal/local callers可共用此home；但Clone／Append／Create失敗可fallthrough native，Exists結果/目標是否directory未完整檢查。這些是既有artifact的always-on保證缺口，不冒稱153新增regression、也不自行修復或改fallback政策。
- **邊界／logging：**GetUserDataDirectory:1234+之MOZ_APP_DATA／MOZ_LOCAL_APP_DATA與cached／explicit profile路径在home前或分離處理，不能僅從此home override宣稱所有profiles／cache／任意OS downloads／secrets都contained。保留完整原Goal與explicit manual path邊界，未替owner決定阻擋手動路徑。%ls搭nsString UTF16之跨平台logging風險亦保留待驗，不宣稱已編譯失敗／已觀察runtime外洩。
- **狀態／保全：**三人與parent確認whole Goal尚未完成，patch_created改audit_pending；原f78 body逐字保留，patch_created Jan11／patch_updated Mar14不動，無新security_audit。只有status／last_updated／追加事實，未改source／pref／artifact、未apply／build／runtime tests／profile操作或commit。仍需完整路徑／local-cache／錯誤／logging與交付的授權修復、驗收。
