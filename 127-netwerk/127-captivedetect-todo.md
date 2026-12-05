---
number: 127
directory: netwerk
module: captivedetect
status: no_patch_needed
last_updated: 2026-10-15T16:19:50+08:00
security_audit: 2026-01-03
---

# 127-netwerk-captivedetect

## Conclusion

- Patch: none
- Prefs: 127-captivedetect-prefs.json
- Captive portal detection pings Mozilla's canonical URL to check network connectivity. Disabled via native prefs: `network.captive-portal-service.enabled = false` stops the service, `captivedetect.canonicalURL = ""` removes the target URL as defense-in-depth. No source patch needed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／實際配置owner：**本JSON只有captivedetect.canonicalURL=""／template365同值；network.captive-portal-service.enabled=false實在sibling127-network配置／template，不假稱兩值皆在本JSON。這是requested overrides，未觀測當下profile有效值；不替sibling整列其它議題驗收。
- **兩個不同gate：**153實際 `netwerk/base/nsIOService.cpp:1473–1479,1617–1626` 在startup／pref change按master啟停service；`netwerk/base/CaptivePortalService.cpp:57–90` 的PerformCheck在!mStarted／未初始化／busy時return，Stop會cancel timer、abort/drop detector。另一層是JS `toolkit/components/captivedetect/CaptiveDetect.sys.mjs::checkCaptivePortal` 約295+，對constructor-cached URL為空在queue／XHR之前拒絕，沒有改用hardcoded Mozilla URL；不是把URL判斷誤放在C++ PerformCheck。
- **activation／資格：**相關source均HEAD一致，fixed140保留同樣native/JS形狀，未見本captive scope新缺口。URL是constructor snapshot，不是任意in-flight/hot URL filter；privileged recheck可能仍rearm本機timer，但stopped PerformCheck仍不啟動probe，不說所有object／timer都不存在。獨立connectivity-service／OS network detection另有scope，存在能力不等已觀測本captive request，更不由此聲稱OS全無聯網。
- **結論／UNKNOWN：**保留no_patch_needed與f78d完整原本文／security_audit:2026-01-03，後者不冒充153新audit；原無patch_created不新增。只追加本段／last_updated，未改source／pref／policy、未build或runtime test。配置若在startup／相關check前有效，已有native控制可達本項停用目的；實際profile、舊detector狀態與封包結果仍未驗收，不把靜態檢查寫成global network PASS。
