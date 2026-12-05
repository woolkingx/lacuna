---
number: 112
directory: extensions
module: systemaddon
status: patch_created
patch_file: 112-systemaddon.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-01-11
---

# 112-extensions-systemaddon

## Conclusion

- Patch: 112-systemaddon.patch
- Prefs: none
- System addons auto-update from Mozilla servers without user action. Patch intercepts XPIInstall system addon update mechanism to prevent background downloads.

### 2026-12-02 - 決策確認並依 ESR 153 重建 patch

- **決策與 Prefs：** 維持 `XPIInstall.updateSystemAddons()` 入口早退 guard（回傳 resolved `undefined`），`patch.extensions.systemaddon.enabled = true` 由 `112-extensions/112-locale-trigger-prefs.json` 承載（搭配 `112-extensions-prefs.json` 的 `extensions.systemAddon.update.enabled = false`）。
- **ESR 153 patch 重建與驗證：** 對 `firefox-esr-153.x`（`508788b6f83`）`toolkit/mozapps/extensions/internal/XPIInstall.sys.mjs` 由 scoped `git diff`（`diff --check` 無錯誤）重建 `112-systemaddon.patch`（對齊 ESR 153 blob index 與行號），隨後以 `git apply -R` 還原 source（SHA256 `e002d26ed8e4c9e77bca2efddca2b8c6b99d0a9eed6468d93979faf7ab24e3e4` 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/112-systemaddon-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚未實際套用與 build，runtime/set 保留與網路行為仍待後續整合與驗收。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／完整入口效果：**artifact在async updateSystemAddons最前，以patch.extensions.systemaddon.enabled（default true）早退；locale-trigger JSON與template274為true。true跳過location lookup／safe-mode check／URL formatting／cleanup／metadata fetch／copy-download／installAddonSet整項工作，false仍走完整native operation，不縮減成只有一個network call的guard。
- **應用／contract：**153實際 `toolkit/mozapps/extensions/internal/XPIInstall.sys.mjs:4446–4609` 已完整讀取、等於HEAD，沒有custom guard；forward scoped cached apply-check=0、reverse=1。async裸return是resolved undefined，與 `toolkit/mozapps/extensions/internal/XPIProvider.sys.mjs:3651–3655` 的return-wrapper及AddonManager await caller相容；不是另造return物件／success payload。
- **native mitigation與activation：**`toolkit/mozapps/extensions/AddonManager.sys.mjs:1354–1361,1438–1445` 的systemUpdateEnabled在現有native false下已skip已知normal background caller。production搜尋只見該caller／wrapper／comment，未發現已啟動的bypass，也未觀測傳輸；不把method具network capability寫成現在必然下載。但這不等於custom whole-entry guard已整合，也不能刪去它會跳過的本機副作用。
- **狀態／歷史／UNKNOWN：**fixed140 baseline未加guard，patched working140有；這是153尚待整合project effect，不宣稱upstream153新刪除。JS-only Services.prefs無103 StaticPrefs依賴；依schema exists且applied改audit_pending。保留f78d原本文／patch_created:2026-01-11，原無security_audit不新增；只追加註解與status／last_updated，未改source／patch／pref／policy、未apply/build/runtime test。不藉此決定packaged addon mounting、一般manual install/update或shutdown策略；實際profile／systemaddon location／network outcome未驗收。

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。
