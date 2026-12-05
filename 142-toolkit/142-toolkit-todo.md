---
number: 142
directory: toolkit
module: toolkit
status: prefs_only
last_updated: 2026-10-15T18:26:03+08:00
---

# 142-toolkit

## Conclusion

- Patch: none
- Prefs: 142-toolkit-prefs.json
- Master index for toolkit-level prefs (misc toolkit defaults). Source patches in separate module-specific todos (region, search, etc).

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／全13值：**JSON與template:479–497一致：patch.app.update.enabled=true、11個native boolean=false、coverage.endpoint.base=""。不是只驗其中一key；保留所有值與master-index定位。Native readers涵蓋Unified、archive、newProfile／update／BHR／firstShutdown／shutdown-sender及Coverage enabled／endpoint；archive控制local保存不等於upload。CoveragePing:33/48雙gate及BHR:128有效，未以FHR false就假設Coverage會服從同一opt-out。
- **退休keys／具體理由：**Source HEAD中app.update.enabled只見UpdateTelemetry移除pref的歷史註解；dailyPing.enabled未見現行reader，不當作有效全daily gate。custom app.update marker亦無現行source／authoredpatch reader，但142-update-todo明載Mar12舊patch被--disable-updater取代，root mozconfig:36／Linux:31仍宣告該選項；這是明確退休／委派，不是憑空遺失且無owner的control。app.update.auto的native update-config／installation設定也不等同永遠鎖定false。
- **Descriptor限制：**JSON的Manual updates still work字樣不能當compile-off現況證明：AboutDialog:14/103等需MOZ_UPDATER才載入／建立updater UI。原descriptor／value保留，註明stale而不自授權改值／新增manual-update政策；獨立update列仍需自己的完整compile／pref驗證。
- **Scope／狀態：**固定三人及parent依本列原master-defaults目標保留prefs_only；Source-owned Region／Search／Glean／Pingsender／TelemetryDefault pending不在此冒稱已套，也不把每個sibling缺口傳染成master資料格式未完成。這不是全Toolkit／所有SDK no-network證明；有效binary／外部env及runtime未知，不以配置文字當部署PASS。
- **保全：**保留f78d完整原body／Goal，只更新last_updated並追加事實，不發明patch_created／security_audit。未改source／JSON／template／patch／sibling，未build或runtime tests，不復活已退休hook或擴產品policy。
