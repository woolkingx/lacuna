---
number: 133
directory: security
module: safebrowsing
status: prefs_only
last_updated: 2026-12-03T20:22:00+08:00
security_audit: 2026-01-03
---

# 133-security-safebrowsing

## Conclusion

- Patch: none
- Prefs: none
- Safe Browsing disabled via native prefs (three-layer defense: feature disable, network disable, telemetry disable). Native prefs shut down the action itself, not just empty URLs. No bypass paths found. No patch needed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／實際shared owner：**本列無獨立patch／prefs；12個SB值在102-browser/102-browser-prefs.json，與template逐key／type／單值一致，不是133-security-prefs.json。malware／phishing／downloads／downloads.remote與update.enabled為false，Google4／Mozilla若干URLs為空；不把此列結論當102-browser整列其它議題已完成。
- **feature／network層：**SafeBrowsing.sys.mjs約498有live update.enabled gate控制table updates；`toolkit/components/reputationservice/ApplicationReputation.cpp:1604,1982–1986` 在remote／malware／download false時先return。`modules/libpref/init/all.js:3411–3417` Google5其實enabled=true且URL仍在，不宣稱所有providers已停用／所有URL已清空；requested feature／update配置使檢視路徑無新automatic bypass。all.js:3441的release blockedTable仍moztest-block-simple，相關local classifiers／objects未全部移除。Native YAML:1932+的GlobalCache／realTime／simulation為Nightly defaults；milestone153.4.0經init.configure:1113/1175非Nightly，不以branding或update-channel猜macro，也不當作已測產物。
- **telemetry層資格：**`toolkit/components/url-classifier/nsUrlClassifierDBService.cpp:2326+` 對provider dataSharingURL為empty／about:blank在HTTP前return；configured Google4 sharingURL已清空。global142-datareporting的uploadEnabled=false另有 `toolkit/components/glean/src/init/upload_pref.rs:81,96` normal collection gate，local recording／counter與實際傳輸不能混同；不藉此宣稱所有SDK／opt-out deletion／test overrides／OS telemetry已閉合。
- **UI與原Goal：**handbook doctrine P1/P2要求保留明確user UI行為、殺background。getReportURL("Phish")／reportPhishURL及Help report入口仍是user-triggered capability，非automatic bypass；不為關閉它而新增URL禁令。保留原三層目標，但把舊no-bypass結論限定為requested配置下已檢視的automatic SB paths，不說所有source能力消失。舊8f5的僅停telemetry選項亦不在此自行retire或宣稱已交付新profile。
- **結論／UNKNOWN：**保留no_patch_needed、f78d完整原本文及security_audit:2026-01-03，非153新security audit；原無patch_created不新增。只追加本段／last_updated，未改source／12值／policy、未build或runtime test。profile部署、cached state、已開啟的checks與實際封包未驗收；其它URLClassifier tracking／RemoteSettings用途獨立，不把能力存在寫成已觀測SB聯網或global network PASS。

### 2026-12-03 - ESR 153.8 Safe Browsing V5（google5）缺口待辦

- **Observed 缺口：**`modules/libpref/init/all.js:3411-3419` 新增 `browser.safebrowsing.provider.google5.enabled = true` 及 V5 `updateURL`、`gethashURL`、`reportURL`、`reportPhishMistakeURL`、`reportMalwareMistakeURL`、`advisoryURL`（`https://safebrowsing.googleapis.com/v5/...`）。目前 `prefs-template.js` 僅停用並清空 `google4` 與 `mozilla`，尚未納入 `google5.*`。
- **關聯項：**`dom.webnotifications.block_if_on_safebrowsing = true`（Notification 檢查是否與 Safe Browsing 查詢連動待核對）。
- **Resolved：**已於 `102-browser-prefs.json` 新增 `browser.safebrowsing.provider.google5.enabled = false` 並清空 `google5` 6 個 URLs，並於 `110-dom-prefs.json` 設 `dom.webnotifications.block_if_on_safebrowsing = false`，收斂為 `prefs_only`。
