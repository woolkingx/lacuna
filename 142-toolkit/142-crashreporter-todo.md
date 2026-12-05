---
number: 142
directory: toolkit
module: crashreporter
status: no_patch_needed
last_updated: 2026-12-03T20:22:00+08:00
security_audit: 2026-01-03
---

# 142-toolkit-crashreporter

## Conclusion

- Patch: none
- Prefs: none
- Crash reporter has no autonomous network activity (requires explicit user action to submit). No patch needed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Goal→既有compile-off，不新增決策：**firefox-patch/mozconfig:23–25、mozconfig.linux:22–24的--disable-crashreporter經toolkit/moz.configure:3474–3482映射；toolkit/crashreporter/moz.build:31/72–75/100於enabled分支才建Native reporter／client app／CrashSubmit。toolkit/components/crashes/moz.build:18+另外條件化generated CrashManager、CrashService、RemoteSettingsCrashPull及manifest；BrowserGlue.sys.mjs:959–964亦以AppConstants.MOZ_CRASHREPORTER gate startup。既有設定供應建構時未建立本列需新source patch的缺口，故保留有界no_patch_needed；不是單靠某個UI pref才免於autonomous network。
- **原always-user文字需限定enabled variant：**Rust config.rs:177的auto_submit可由env開啟，logic.rs:109先send_crash_ping、115後才UI／auto分流，settings.rs的submit_report預設true；故原requires explicit user action不能當所有build／mode的普遍定理。fixed140已存在pre-UI ping與Glean ConfigurationBuilder(true)，不是153新漏；153 glean.rs:35–66新增profile/prefs.js healthreport-upload讀取，但無profile／file／key／讀取失敗仍fallback true。template healthreport=false不是所有standalone／pre-profile SDK情境的保證，不在此發明新knob或重啟已停reporter。
- **on-demand metadata／submission不同：**browser/modules/ContentCrashHandlers.sys.mjs:803呼叫toolkit/components/crashes/RemoteSettingsCrashPull.sys.mjs.start，後者31讀browser.crashReports.onDemand（StaticPrefList.yaml:1504 native true）、68–73建立crash-reports-ondemand RS client並get／監聽sync；不是CrashService擁有這個fetch，也不能說shared autoSubmit2=false便阻止所有metadata查詢。此為reporter-enabled的conditional capability，不是已觀測request；上段既有compile／startup gates覆蓋核准配置，不新增onDemand=false或endpoint policy。
- **範圍／UNKNOWN：**shared sendReport／autoSubmit defaults與manual consent、local dump／metric、Glean uploader／ASAN／OS各有界線；保留全部原Goal與既有off決策，不泛稱所有crash變體／全SDK／全系統無網路。實讀相關sources HEAD一致；本輪未供應.mozconfig／build／run，實際binary／profile／deployment／traffic UNKNOWN，不單因shared build未知就降級本列或宣稱產品驗收。
- **metadata：**原f78d完整body、no_patch_needed、security_audit:2026-01-03保留，只更新last_updated與本段；無source／prefs／patch／build-config／sibling變更，未import旁列日期。

### 2026-12-03 - ESR 153.8 On-Demand Crash Pull 縱深防禦待辦

- **Observed：**`toolkit/components/crashes/RemoteSettingsCrashPull.sys.mjs:15,31` 使用 `browser.crashReports.onDemand`（預設 `true`）訂閱 Remote Settings `crash-reports-ondemand` collection；另有 `browser.crashReports.cleanupCheck.enabled = true`。
- **邊界：**目前 `--disable-crashreporter` 於編譯期停用 `toolkit/components/crashes/moz.build`，但 `prefs-template.js` 尚未顯式設定 `browser.crashReports.onDemand = false` 與 `browser.crashReports.cleanupCheck.enabled = false`。
- **Resolved：**已於 `102-browser-prefs.json` 補齊 `browser.crashReports.onDemand = false` 與 `browser.crashReports.cleanupCheck.enabled = false` 作為縱深防禦（維持 `no_patch_needed`）。
