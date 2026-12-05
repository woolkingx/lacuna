---
number: 142
directory: toolkit
module: breakpad
status: prefs_only
last_updated: 2026-10-15T17:24:20+08:00
---

# 142-toolkit-breakpad

## Conclusion

- Patch: none
- Prefs: 142-breakpad-prefs.json
- Breakpad crash reporting prefs. Disables crash report submission to Mozilla. No source patch needed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／pref實際效果：**own JSON與template只有breakpad.reportURL=""；browser/app/profile/firefox.js:1550–1551註解明指about:crashes link，CrashReports.sys.mjs:13–18與toolkit/crashreporter/content/crashes.js:42–53以URL有效性控制report lists／links。它不是upload endpoint；不能以空值本身替原submission-disable Goal宣稱全部transport停用。fixed140有同樣pref角色，未發現153新改名／移除。
- **Goal→既有有效控制，不新選policy：**真正直接對應submission-disable的是已存在且HEAD未變的firefox-patch/mozconfig:23–25及mozconfig.linux:22–24之--disable-crashreporter；toolkit/moz.configure:3474–3482將option映射到MOZ_CRASHREPORTER，toolkit/crashreporter/moz.build:31/100只在enabled分支packaging Native crash components／CrashSubmit／CrashReports。依既有compile-off設定供應建構時，本列未顯示須新增source patch的owned缺口，故保留有界prefs_only；不靠export MOZ_CRASHREPORTER=0字面作獨立全域保證，也不重新決定是否開啟reporter。
- **其他entry／不等同全停：**CrashSubmit.sys.mjs:127+從extra.ServerURL／MOZ_CRASHREPORTER_URL取POST endpoint，Rust config.rs:205/258–263從env／extra取report_url，不讀own reportURL。shared browser的autoSubmit2=false／sendReport=false為不同JS自動／UI defaults，reporter-enabled variant仍有manual consent路徑、Native submit_report預設true／env auto-submit等；不把它們冒稱whole-client gate，不新增endpoint禁令或恢復已關閉的reporter。local dumps／metrics不是上傳證據，Glean／OS另有其owner。
- **配置ready與實際outcome分開：**apply_patches.py:86–88把root config供應到.mozconfig；目前153精確.mozconfig／mozconfig.linux路徑未有檔，不宣稱已用該設定build或反稱所有其他MOZCONFIG路徑不存在。此為shared deployment／build待驗收，不單因未build就把本列metadata blanket降級。source/config readers已核對，實際build flags／binary／profile／network UNKNOWN；未build或runtime test，不宣稱all variants／SDK／全系統無網路。
- **保留與變更：**原Goal／f78d全部body／空值／既有compile-off決策保留，僅更新last_updated並追加本段；未改source／prefs／patch／config／sibling。原無patch_created／security_audit，不匯入鄰列日期。
