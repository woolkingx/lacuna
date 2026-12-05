---
number: 200
directory: ui
module: firststartup
status: disabled
patch_file: 200-firststartup.patch.disabled
last_updated: 2026-10-15T18:45:40+08:00
---

# 200-ui-firststartup

## Conclusion

- Patch: 200-firststartup.patch.disabled (obsolete)
- Prefs: none
- Originally added runtime pref check for Normandy init in FirstStartup.sys.mjs. Superseded by compile-time `MOZ_NORMANDY=False` in 100-custom-normandy-disable.patch, which makes the code path dead. Patch disabled, retained for reference only.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／reference-only成立：**精確artifact為200-ui/200-firststartup.patch.disabled，保留舊app.normandy.enabled runtime hunk；apply_patches.py:36–40只收*.patch並排除disabled，精確檔名比對不符合*.patch，未復活／改名／重新apply此檔。保留disabled，不因封存hunk未套而錯降級。
- **替代有source證據：**獨立100-custom-normandy-disable.patch三targets在目前source reverse-check0；browser/moz.configure:10已False、toolkit/components/moz.build:143 guard、BrowserComponents.manifest:161–163 quit guard均在。AppConstants:126由MOZ_NORMANDY_BOOL投影，FirstStartup的Normandy init/category/metrics以此gate保護；不是單憑計畫文字假定替代完成，也不在本列修改替代artifact其他既有變更。
- **scope／保全：**FirstStartup.sys.mjs本體與HEAD一致，非Normandy的Glean／profile/state／UpdateAgent工作仍有，僅Normandy舊入口dead，不能說整個FirstStartup或所有SDK皆停。實際binary/runtime未驗證，不冒稱部署或traffic PASS。固定三人及parent核對後保留disabled，f78完整原body／Goal不變，只更新last_updated並追加事實，不發明patch_created／security_audit；沒有source／prefs修改或build／runtime tests。
