---
number: 102
directory: browser
module: urlbar
status: prefs_only
last_updated: 2026-12-03T20:22:00+08:00
security_audit: 2026-01-03
---

# 102-browser-urlbar

Research provenance: [`2026-10-26-esr-153-102-urlbar-research-report.md`](../docs/report/2026-10-26-esr-153-102-urlbar-research-report.md)

## Conclusion

- Patch: none. 沿用140決策，不新增URLbar source patch；撤回本輪early-return及孤立syncIfEmpty修改候選。
- Prefs: existing artifacts provide controls for search suggestions, QuickSuggest, Merino general endpoint, Weather/Geo feature paths, and speculative connections.
- Static Explore: complete route map disproves the old claim that all URLbar traffic exits through Merino.
- Independent route: idle `UrlbarSearchTermsPersistence.init()` creates `RemoteSettings("urlbar-persisted-search-terms")` and calls `.get()` without a `showSearchTerms.enabled` gate.
- Weather report has an explicit endpoint override; hourly forecast has a separate direct-fetch capability, although no production URLbar caller was found in the bounded inventory.
- Decision: `no_patch_needed`。本todo的153研究／處置決策結案；不新增專屬prefs。Effective profile、build、runtime及wire屬後續產品驗收，不阻塞本研究決策。
- Cross-todo check found no completed precedent: `134-services/134-remotesettings` and `134-services/134-utils` both document that their RemoteSettings patch artifacts are not integrated into ESR-153 source; `102-translations` likewise retains `syncIfEmpty`/runtime UNKNOWN.
- Owner routing: RemoteSettings沿用既有134-services分工；ESR-153遷移及URLbar collection的get／timer／push覆蓋已記入[`134-services/134-remotesettings-todo.md`](../134-services/134-remotesettings-todo.md)。不在URLbar重複建立控制；134遷移進度與本todo決策結案分開。

## Note

Initial audit (2026-01-03) incorrectly assumed native prefs sufficient while missing UrlbarSearchTermsPersistence RemoteSettings dependency. The later “Merino single network exit” rationale is withdrawn by the 2026-10-29 bounded Explore evidence. 處置仍沿用140：URLbar不新增patch／專屬prefs，共用RS由134-services負責。

### 2026-10-29 - 134 shared gate 相關待辦

- `SuggestBackendRust.sys.mjs` 建立 shared Rust RS service 前檢查 `Utils.shouldSkipRemoteActivity`；134 若以既有 RS master 接入此 native gate，會影響這條 URLbar Rust Suggest 初始化路徑。需在 `134-remotesettings-todo.md` 與本項的原功能／返回契約一同核對 true／false／missing；不能將 JS 層 guard 直接擴稱所有 Rust clients 已受控。
- `UrlbarProviderQuickSuggest.sys.mjs` 的 interest ranking 在 suggestion 有 categories 時呼叫 `ContentRelevancyManager.score()`；該 shared toolkit service 的背景 interest-data 填入可經 Rust RemoteSettings sync／attachment。此關聯與 `134-remotesettings-todo.md` 一起追蹤，不把 toolkit service 的全部功能視為 URLbar 專有，也不憑此撤銷本項 `no_patch_needed` 決策。
- `UrlbarSearchTermsPersistence` 的 `.get()` 未傳 `loadDumpIfNewer`；134 的 `LOAD_DUMPS` guard 可使 native getter 在 packaged dump 較新時匯入並替換該本地 RS collection。此為條件式資料契約，須與 local records／手動搜尋一同核對；不是一般使用者檔案已被清除的證據。
- 保留現行 `no_patch_needed` 研究決策，不因此新增 URLbar patch 或宣驗收完成。手動搜尋／導航及一般網頁下載維持既有邊界；相關 shared 實作完成前仍是待處理依賴。

### 2026-10-29 - 決策收尾

上述Conclusion為現行決策。下方audit_pending描述保留為歷史觀察，不再作為本todo當前狀態；兩份誤建URLbar plan已撤回，不執行。

### 2026-10-15 - ESR 153 非 audit 檢查註解（歷史）

- **Observed／歷史資格：**保留f78d原文及security_audit日期；原「全部經Merino」不是目前可支持的全出口結論。153 BrowserGlue約1076派發browser-idle-startup，BrowserComponents.manifest:133註冊UrlbarSearchTermsPersistence.init；fixed140亦有同註冊。實際 `browser/components/urlbar/UrlbarSearchTermsPersistence.sys.mjs:68–100` 在78建立獨立RemoteSettings client、83呼叫get，沒有showSearchTerms.enabled初始化gate。`services/settings/RemoteSettingsClient.sys.mjs:445–454` 的get預設syncIfEmpty=true；dump／cache可能避免實際HTTP，不宣稱cold cache必然傳輸。這是繼承缺口，不是153新引入的RS。
- **既有pref仍有效：**JSON／template的Merino通用endpoint空字串會擋預設Merino呼叫；showSearchTerms=false仍控制feature／UI，但不阻止上述init，非dead key。QuickSuggest masters／all／sponsored／dataCollection及search suggestions已設false。GeolocationUtils仍走Merino；不擴大到明確使用者提交搜尋或重做所有provider。
- **Weather更正：**153有獨立report／hourly endpoint能力，但不能以存在endpoint就判定啟動。實際desktop firefox.js:469的weather.featureGate=false；UrlbarPrefs的true factory fallback不是desktop實際預設。SuggestFeature.update仍要求QuickSuggest master與Weather其他enablement，project all／sponsored等false；未證明Weather bypass。保留原default-off資格，不宣稱所有Merino每次呼叫都受通用endpoint限制。
- **共用RS控制已補查：**`134-services/134-remotesettings-prefs.json`及template既有services.settings.server=https://%.invalid，不能漏掉後就逕改status。但153 `services/settings/Utils.sys.mjs:52–90` 對RELEASE_OR_BETA忽略非allowlisted override，除非testing／devtools等例外。Observed milestone=153.4.0與init.configure的macro推導，故正常release路徑推定不採用此invalid override；不是以branding／official或僅update-channel判斷。Utils／Attachments目前等於HEAD，Utils沒有patch.services.settings.enabled guard，原 `134-services/134-utils.patch` 的相關依賴未實作；distribution policy也沒有DisableRemoteSettingsAndAcceptSecurityConsequences。未替owner新增全域disable決策。
- **結論／UNKNOWN：**固定team及parent在補查共用控制後改no_patch_needed→audit_pending：原all-network完成證據尚未閉合，需由既有RS控制owner整合／驗收，不自創URLbar修補範圍。只追加今日註解及status／last_updated，原本文與security_audit保留；未改source／patch／pref／policy、未build／runtime test。實際package宏、環境例外、profile、cache／dump及網路流量仍未知，不把條件式source capability寫成已下載或已傳輸。

### 2026-12-03 - ESR 153.8 新增 Urlbar Suggestions Prefs 待辦

- **Observed 缺口：**`140.9 → 153.8.0esr` 比對發現以下地址列建議 prefs 預設為 `true` 且尚未納入 `prefs-template.js`：
  - `browser.urlbar.suggest.importantDates`
  - `browser.urlbar.suggest.wikipedia`
  - `browser.urlbar.suggest.yelpRealtime`
  - `browser.urlbar.allowSearchSuggestionsForSimpleOrigins`
- **Resolved：**已於 `102-urlbar-merino-prefs.json` 將上述 4 項新建議 prefs 設為 `false`，收斂為 `prefs_only`。
