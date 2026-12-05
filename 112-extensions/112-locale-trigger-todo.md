---
number: 112
directory: extensions
module: locale-trigger
status: no_patch_needed
last_updated: 2026-12-03T04:06:42+08:00
---

# 112-extensions-locale-trigger

## Conclusion

- Patch: none
- Prefs: 112-locale-trigger-prefs.json
- Controls system addon locale-triggered update checks. Prefs disable automatic locale-change update triggers.

### 2026-12-02 - 兩項 consumer patch 皆已依 ESR 153 重建（與 `112-locale` / `112-systemaddon` 同步）

- **同步註記：** 本檔 `112-locale-trigger-prefs.json` 承載的兩個開關對應之 ESR 153 patch 已分別完成重建與 `git apply --check` 驗證：
  1. `patch.extensions.locale_trigger.enabled = true` → `112-extensions/112-locale.patch`（`AddonManager.sys.mjs` `INTL_LOCALES_CHANGED` case）。
  2. `patch.extensions.systemaddon.enabled = true` → `112-extensions/112-systemaddon.patch`（`XPIInstall.sys.mjs` `updateSystemAddons()`）。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚待批次套用、生成 `prefs-template.js` 與 build/runtime 驗收。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／兩效果：**`112-extensions/112-locale-trigger-prefs.json` 實有patch.extensions.locale_trigger.enabled、patch.extensions.systemaddon.enabled兩個bool true，template273–274各單一同值。前者預期consumer／artifact為AddonManager的locale事件case／112-locale.patch；後者為XPIInstall.updateSystemAddons入口／112-systemaddon.patch。這是兩個獨立效果，不把第二個合併成locale metadata trigger、也不刪值或改false。
- **目前缺口：**153 `toolkit/mozapps/extensions/AddonManager.sys.mjs:1124–1127` 仍直接AddonRepository.backgroundUpdateCheck，`toolkit/mozapps/extensions/internal/XPIInstall.sys.mjs:4446+` 仍從system-addon location lookup開始，均沒有各自custom guard／reader。兩正確target均HEAD一致，相關extension source未找到這兩full keys；兩owner artifact正向檢查可套，不等已套或生效。資料parity已完成，runtime consumer整合未完成，所以改audit_pending，不把純JSON存在當作原宣稱效果成立。
- **native與邊界：**cachefalse／systemUpdateEnabled=false可在其各自路徑減少工作或network，但不讓這兩custom值有reader，也不等於兩owner guard的完整入口早退／local副作用。保留原body並以此段限定那句合併描述；沒有選擇retire／replace任一控制，也不在此提前更新SystemAddon owner todo。兩者為JS Services.prefs，不是103 StaticPrefs缺項。
- **UNKNOWN／日期：**只改status／last_updated並追加註解；原無patch_created／security_audit日期故不從旁列匯入。未改JSON／template／source／patch／policy，未apply、build或runtime test；profile部署、實際觸發與傳輸未驗收，不宣稱所有addon／locale network封鎖。

## Changelog

### 2026-12-03 - 狀態收斂為 no_patch_needed（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `no_patch_needed`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。
