---
number: 142
directory: toolkit
module: update
status: prefs_only
last_updated: 2026-12-03T00:12:42+08:00
---

# 142-toolkit-update

## Conclusion

- Patch: none (superseded by compile-time `--disable-updater` in mozconfig)
- Prefs: 142-update-prefs.json
- Firefox auto-update connects to aus5.mozilla.org periodically. Disabled at compile time via mozconfig. Runtime prefs provide defense-in-depth.

## Changelog

### 2026-12-03 - 決策確認編譯期停用主防線並修復 runtime DID JSON（結案為 prefs_only）

- **Owner 決策：** 維持 `mozconfig`／`mozconfig.linux` 之編譯期 `--disable-updater`（Windows 另含 `--disable-update-agent`）作為主防線（ESR 153 移除 `toolkit/mozapps/update` 子樹），不復活已退休之 `142-toolkit-update.patch`（`Patch: none`）。
- **Prefs 修復：** 將 `142-toolkit/142-update-prefs.json` 從誤用的 `"prefs"` wrapper 修正為標準 `"preferences"` 包裝，移除已隨舊 patch 退休的 `patch.app.update.enabled` dead key，改放有效之原生 runtime 縱深防禦鍵 `app.update.auto: false` 與 `app.update.service.enabled: false`（與 `142-toolkit-prefs.json` 對齊）。原檔備份於 `.trash/142-update-esr153-20261203/`。
- **狀態與待驗：** 結案轉為 `prefs_only`；尚待批次生成 `prefs-template.js`、build 產物（確認無 updater binary／timer）與 runtime 驗收。

### 2026-03-12 - Patch removed

- Original `142-toolkit-update.patch` obsoleted by compile-time `--disable-updater`
- Runtime prefs retained as defense-in-depth

### 2026-01-09 - Original patch created

- Intercepted UpdateService.sys.mjs (now superseded)

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Primary compile-off有效：**兩root mozconfigs的--disable-updater經build/moz.configure/update-programs.configure:16–22控制MOZ_UPDATER；toolkit/moz.build:37–38不納入整個mozapps/update，因此該子樹components.conf／nsUpdateService.manifest的service／auto timer亦不註冊，package-manifest:383–389及BrowserGlue另有MOZ_UPDATER gates。root另disable-update-agent，Linux該agent非適用平台；沒有因runtime／binary UNKNOWN判compile-off失敗。toolkit/toolkit.mozbuild:59僅bspatch／Zucchini，真正全樹gate不可混用。
- **完整Goal仍未閉合：**原Conclusion明列Runtime prefs provide defense-in-depth，不能只以primary已成立便刪掉這層。自有142-update-prefs.json用prefs而非preferences wrapper，generate_prefs.py:53–55略過；template的custom true實來自master 13-key set。唯一patch.app.update.enabled reader已按既有Mar12設計退休，現行source／authoredpatch無該reader；app.update.enabled亦退休，app.update.auto是download／installation設定（含installation-specific分支），不等於完整禁止checking。因此active runtime-DID／pipeline敘述缺證據，依本次未完成改狀態要求改audit_pending，不是僅因dead key而降級。
- **不更動既有決策：**舊patch明確被compile-off取代，保留該授權歷史而不自動復活guard／新增policy；JSON manual-updates descriptor在MOZ_UPDATER缺席時無About Dialog updater路徑支持，不能宣稱manual仍可用或自行恢復。這些與master-index只管理資料、source效果委派的scope不同，不把本列DID缺口傳染為master全部未完。
- **驗證／保全：**固定三人及parent核對primary與DID兩層後記audit_pending；原f78d完整Goal／body、Jan09 creation／Mar12 removal changelog不改，不從changelog發明patch_created／security_audit。未改configs／source／JSON／template／sibling，未apply／build／runtime tests；有效package／binary／traffic仍未知，不冒稱全OS updater已停。後續需澄清並完成原DID要求，不縮Goal或先修實作再找理由。
