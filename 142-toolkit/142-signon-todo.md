---
number: 142
directory: toolkit
module: signon
status: prefs_only
last_updated: 2026-10-15T17:49:58+08:00
security_audit: 2026-01-03
---

# 142-toolkit-signon

## Conclusion

- Patch: none
- Prefs: 142-signon-prefs.json
- Password manager (signon) has no autonomous network activity. Audit confirmed no patch needed. Prefs disable autofill and import prompts.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／五個完整值：**JSON／template一致：rememberSignons=false、autofillForms=false、generation.enabled=false、management.page.breach-alerts.enabled=false、firefoxRelay.feature=""，均為signon.*。all.js:2980–2992及firefox.js:2790–2791有相應native true／Relay available defaults，不混成native已關閉；LoginHelper.sys.mjs:434+等live readers與LoginManagerChild autofill／Parent generation gates仍在，實讀相關sources HEAD一致，保留全部值而非只驗一個key。
- **原import-prompts Goal有間接機制：**Native showAutoCompleteImport="import"／suggestImportCount=3及LoginManagerParent取得import state，不等於prompt會出現。LoginAutoComplete.sys.mjs:271–278的isFooterEnabled因LoginHelper.enabled=false（rememberSignons false）先return false；332–371將所有footer／import rows包在該gate內。因此原import提示抑制目標有對應，不因沒獨立import key就誤降級／加新pref，也不將Goal縮為只控制autofill；explicit manual import本身不在此被新封鎖。
- **Breach／Relay／network界線：**BrowserGlue.sys.mjs:1391–1404與AboutLoginsParent.sys.mjs:28/603/824依false限制breach RS hookup／資料路徑。LoginHelper.sys.mjs:1850–1935的OptInFeature對empty／default取disabled implementation；實體toolkit/components/satchel/integrations/FirefoxRelay.sys.mjs:1138+ profile path另需enabled與session。UI內其他site-change-password／manual取用或Sync為不同入口／owner，不宣稱所有helper／SDK完全無網路；local vault／OS API／Glean recording非transmission證據，不添加global password／endpoint policy。
- **動態與歷史限制：**fixed140同名控制仍在；LoginHelper的FxA logout清Relay user pref行為亦已存在，不是153新漏，也不能把這些default防禦值說成永遠locked。未證明本列在配置五個值下有自主startup request bypass，不因其他owner pending或manual capability一概降級；未全面測warm logout／OS網路／實際profile與UI，不以未知當全context PASS。
- **狀態／保留：**固定三人及parent有界核對後保留prefs_only；原Goal／f78d完整body／security_audit:2026-01-03不變，只更新last_updated並追加本段。未改source／JSON／template／patch／sibling，未build或runtime tests；不借本輪static檢查冒稱新的security audit或全系統no-network驗收。
