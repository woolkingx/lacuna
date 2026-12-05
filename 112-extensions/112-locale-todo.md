---
number: 112
directory: extensions
module: locale
status: patch_created
patch_file: 112-locale.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-01-11
---

# 112-extensions-locale

## Conclusion

- Patch: 112-locale.patch
- Prefs: none
- AddonManager triggers network requests on INTL_LOCALES_CHANGED events to check for locale-specific extension updates. Patch intercepts this automatic trigger.

### 2026-12-02 - 決策確認並依 ESR 153 重建 patch（與 `112-locale-trigger` 同步）

- **決策與 Prefs：** 維持原 `AddonManager.sys.mjs` `INTL_LOCALES_CHANGED` 入口早退 guard（直接攔截於 `AddonRepository.backgroundUpdateCheck()` 之前，避免進 repository 列舉與清 cache）；`patch.extensions.locale_trigger.enabled = true` 由 `112-extensions/112-locale-trigger-prefs.json` 承載，與 `112-locale-trigger-todo.md` 同步註記。
- **ESR 153 patch 重建與驗證：** 實查 ESR 153 `toolkit/mozapps/extensions/` 確認無其他 `INTL_LOCALES_CHANGED` 或未覆蓋的 `backgroundUpdateCheck()` 正式 caller。對 `firefox-esr-153.x`（`508788b6f83`）`toolkit/mozapps/extensions/AddonManager.sys.mjs` 由 scoped `git diff`（`diff --check` 無錯誤）重建 `112-locale.patch`（對齊 ESR 153 blob index 與行號），隨後以 `git apply -R` 還原 source（SHA256 `b0693d36b3b954fa456b5d8c3161623277955d1ea8ef0f1a9fec88870b42b3d6` 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/112-locale-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚未實際套用與 build，runtime/cache 與網路行為仍待後續整合與驗收。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／single-case效果：**artifact只在AddonManager的INTL_LOCALES_CHANGED分支、直接AddonRepository.backgroundUpdateCheck前，以patch.extensions.locale_trigger.enabled（default true）早退；false允許原trigger，無persistent native write。related `112-extensions/112-locale-trigger-prefs.json`與template273為true；該JSON另有SystemAddon值，不在本hunk擴張效果。153 `toolkit/mozapps/extensions/AddonManager.sys.mjs` 等於HEAD，746註冊observer、1124–1127仍直接呼叫，沒有guard；forward scoped cached apply-check=0、reverse=1。不是必須先build才知道是否套用；此處已觀察到未套。
- **native mitigation不等價：**`toolkit/mozapps/extensions/internal/AddonRepository.sys.mjs:650–703` 的這項工作是metadata refresh，不是binary addon install。extensions.update.enabled=false控制另一AddonManager job，不能拿來證明此direct入口被攔；現有cache=false會在約662–665清本機cache再return，可減少此路徑network，但仍有enumeration／clearCache等原guard會避免的副作用。保留完整trigger攔截，不因其它false值就刪去原效果。
- **邊界／狀態：**fixed140舊case亦未加guard，patched working140另有，不稱153新移除。原single-topic guard不改manual update、其它locale observers或其餘AddonManager topics，不推論全部locale相關請求皆被阻擋。這是JS-only Services.prefs，不需103 StaticPrefs group。依schema exists且applied改audit_pending，保留f78d原本文與patch_created:2026-01-11，原無security_audit故不新增。
- **UNKNOWN／本次變更：**只追加本段及status／last_updated，未改source／patch／pref／policy、未build或runtime test；實際profile／cache／locale activation／network outcome未驗收。不將來源有可到達網路能力寫成已觀測傳輸，也不以cache mitigation縮減原goal。

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。
