---
number: 102
directory: browser
module: sessionstore
status: no_patch_needed
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-03
---

# 102-browser-sessionstore

## Conclusion

Research report: [`2026-10-29-esr-153-102-browser-sessionstore-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-sessionstore-research-report.md)

- Patch: none
- Prefs: none
- Session store is local-only (saves/restores tabs). No network activity. No patch needed.

### 2026-10-29 - Parent research integration

- Parent integrated two completed read-only reviews into [`2026-10-29-esr-153-102-browser-sessionstore-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-sessionstore-research-report.md).
- Retained `no_patch_needed`; no sessionstore source or pref change is indicated.
- Bounded the conclusion to local profile persistence, logging, packaged-resource validation, and restore orchestration.
- Preserved the distinction between sessionstore-owned local I/O and restore-triggered page navigation/speculative connections.
- Retained UNKNOWNs for exact call-chain coverage, effective prefs, runtime/profile/network behavior, and global telemetry.
- No build, runtime, or network acceptance is claimed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**固定 team 與 parent 有界比較140／153 sessionstore（28個目前production檔／19項delta）：SessionFile／Writer／Saver／Startup 為 profile JSON／本地磁碟；SessionLogger 為 LogManager file logging，SessionWindowUI／closed-tab helpers 處理使用者還原，PageWireframes 為本地 SVG。validateState 的 fetch 指向 packaged resource:///modules/sessionstore/session.schema.json，並非外部service。未找到新增自主 remote-service sink。
- **既有 I/O 限制：**140／153 都有 restoreTabContent／_restoreTabEntry 導航，以及 prepareConnectionToHost／hover speculative connect。這些分頁內容／連線路徑表示原 No network activity 不能作為絕對無網路證明；本輪不因此禁止既有還原功能或另立policy。現有 speculative parallel-limit=0、Places／URLbar flags=false 是pref證據，非本項runtime proof。
- **153 helper 核對：**SessionStore 的 setIcon 呼叫對應實際 `browser/components/tabbrowser/content/tabbrowser.js`，該 helper 在 assignment 前只允許 chrome／about／resource／data。舊 iconLoadingPrincipal 參數移除是上游API變動；錯用140行號／舊tabbrowser路徑的review引用已排除並更正，未當成153證據。
- **狀態結論／UNKNOWN：**保留 `no_patch_needed`，本次沒有證實新module regression或未完source工作。原 f78d goal／rules／本文及 security_audit 日期保留，只追加本段及更新 last_updated；未 build／runtime／profile／network test，page activity及global Glean transport outcome未知，未改source／pref。
