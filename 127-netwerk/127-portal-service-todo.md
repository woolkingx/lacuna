---
number: 127
directory: netwerk
module: portal-service
status: no_patch_needed
last_updated: 2026-10-15T16:25:13+08:00
---

# 127-netwerk-portal-service

## Conclusion

- Patch: none
- Prefs: none (covered by 127-captivedetect)
- Captive portal service protection documented in 127-captivedetect-todo.md. Three-layer defense: native pref disable, empty canonical URL, runtime pref guard. This is a supplementary audit note; see 127-captivedetect for the authoritative record.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／補充record與owner：**本項沒有獨立patch／prefs；authoritative 127-captivedetect-todo.md引用實際存在，該record已核對sibling127-network的master false及captivedetect JSON的empty URL。維持此既有authority boundary，不建立第二組控制／驗收registry，不把該record歷史Jan03 security_audit匯入本列。
- **三層語意資格：**實際native機制為nsIOService按pref在startup／runtime變更Start/Stop、C++ CaptivePortalService::PerformCheck檢查initialized／busy／mStarted，以及JS CaptiveDetect.sys.mjs::checkCaptivePortal對constructor-cached empty URL在queue／XHR前拒絕。runtime層是pref驅動的native state gate，不是C++另讀一個custom key／三個獨立prefguards。保留原文字但不虛構額外保護或因此另加source patch。
- **歷史與不自我授權：**8f5舊note曾列patch.network.captive-portal-service.enabled=false與canonicalContent blank；current f78 body及現有artifacts無該獨立custom knob，不能說它目前有reader／已部署，也不在此擅自復活或改值。current authoritative native控制已能在requested配置有效時攔此stop-probe目標，未有證據要求新增獨立第三custom效果，不以舊文字選新policy。
- **結論／UNKNOWN：**保留no_patch_needed與f78d完整原本文，只追加本段／last_updated；原無patch_created／security_audit不新增。非全部objects/timers消失、hot URL filter或connectivity／OS／global-network PASS。未改source／pref／policy、未build/runtime test；實際profile部署、舊detector／localtimer與傳輸仍由authoritative record列為未驗收，不在supplement假裝閉合。
