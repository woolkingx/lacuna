---
number: 112
directory: extensions
module: extensions
status: prefs_only
last_updated: 2026-10-15T15:29:00+08:00
---

# 112-extensions

## Conclusion

- Patch: none
- Prefs: 112-extensions-prefs.json
- Extension system prefs (update checking, signature enforcement, etc). No source patch needed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／11項coverage：**JSON全部11個false與template單一同值／bool一致，無值修改。兩autofill enabled reader實際在 `toolkit/components/formautofill/FormAutofill.sys.mjs:17,25,247,262`，不是舊browser/extensions subtree。`toolkit/mozapps/extensions/AddonManager.sys.mjs` 仍讀update／autoUpdateDefault／system-update controls；`toolkit/mozapps/extensions/internal/AddonRepository.sys.mjs:604` 在cache disabled時先return。background check與per-addon default不是同一層；`toolkit/mozapps/extensions/content/aboutaddons-utils.mjs:664` 的manual update仍用USER_REQUESTED reason，不把關閉auto寫成禁止manual。
- **UI／API資格：**abuse-report reader在 `toolkit/mozapps/extensions/content/aboutaddons-utils.mjs:32,517`，native recommendations UI reader在 `toolkit/mozapps/extensions/content/aboutaddons.mjs:33,93`；這不替另一aboutaddons customguard或blocklist實作宣稱完成。`toolkit/mozapps/extensions/AddonManagerWebAPI.cpp:37+` 的privacy.resistFingerprinting.block_mozAddonManager=false是不啟用此API block，仍受HTTPS／host／principal gate約束，不是全站任意API或已啟用fingerprinting defence的證據。
- **簽章build條件：**`toolkit/mozapps/extensions/internal/AddonSettings.sys.mjs:33–48` 在MOZ_REQUIRE_SIGNING強制情形與可讀pref情形分支；不能宣稱false在所有official builds均有效。Observed version_display=153.4.0esr、`toolkit/moz.configure:2036+` 的ESR預設不force signing，project mozconfig亦export MOZ_REQUIRE_SIGNING空值及既有unsigned scopes；這支持原配置意圖，不是已測產物AppConstants或任意unsigned addon均可安裝的證明。
- **結論／UNKNOWN：**保留prefs_only與f78d原本文，只追加本段及last_updated；原無patch_created／security_audit日期故不新增。未發現此11-key既有scope的具體153 reader缺口，aboutaddons／blocklist的pending不使這些native值自動失效。未改source／pref／policy、未build或runtime test；實際profile／build overrides／manual-install outcome未知，不作所有addon聯網封鎖或全OS安全保證。
