---
number: 142
directory: toolkit
module: search
status: patch_created
patch_file: 142-toolkit-search.patch
last_updated: 2026-12-03T02:36:02+08:00
patch_created: 2026-03-12
patch_updated: 2026-10-30
---

# 142-toolkit-search

## 2026-10-30 ESR 153 patch 移植

- `142-toolkit-search.patch` 已按 153 `SearchEngineSelector.sys.mjs` 移植原有三個 interception：true／missing 過濾為 DDG engine 並保留 metadata、覆寫 global defaults／清空 specific defaults，以及阻擋 configuration／overrides 更新 callback；false 走原生路徑。過濾在寫入 Rust selector 前執行，不改 user-added engines 或 prefs。
- patch 與臨時 153 source diff byte-identical；source syntax／whitespace 檢查、還原後的 `git apply --check` 通過。臨時 source 已逐 byte 還原，patch 尚未整體套用；舊 artifact 與 source 快照在 `.trash/search153-20261029-C2m0O2yi/`。
- 本項不代替 134 JS／Rust RS、icon attachment、實際手動搜尋或 runtime/network 驗證；保留 `audit_pending`，未宣產品驗收。

## 2026-10-29 Shared RS attachment 關聯待辦

- `ConfigSearchEngine.sys.mjs` 的 `search-config-icons` 使用 local `attachments.get()`，缺失／更新時可於 idle 使用 `attachments.download()`；134 attachment master guard 已回退；若將來重啟會影響此入口。需在本 search owner 核對缺 icon、fallback、idle retry、engine metadata 與手動自訂引擎／搜尋契約。
- `SearchEngineSelector` 的 config／overrides `.get()` 使用 native `loadDumpIfNewer` 預設值；134 強制 `LOAD_DUMPS` 後，較新的 packaged dump 可替換對應 local RS collection。須核對 selector／Rust state 和 local records，不推稱已刪除使用者自訂引擎。
- 134 擬將既有 master 接入 `Utils.shouldSkipRemoteActivity`，令 JS RS startup bundle／poll／direct sync 提前返回；本 owner 必須核對 `search-config-v2`／overrides 的 local dump、空結果／`db.clear()` 與 JS/Rust selector 初始化。source dump 雖列於 `services/settings/dumps/main/moz.build`，仍不可把此作為實際 package 或 manual search 已驗收。
- 140 `134-utils.patch` 的 `SearchUtils.ENGINES_URLS` production URL hunk 在 153 無同名表；153 `SearchEngineSelector` 對 `search-config-v2`／overrides 使用 JS RS clients。134 的 153 scoped patch 在 `Utils.shouldSkipRemoteActivity` 接入 master，若後續套用會影響這些 clients 的 startup bundle／poll／direct sync；目前 153 source 已還原、尚未套用；這是 153 資料流映射，不等同舊 production／stage URL 表逐項相同。原 DDG／metadata／callbacks、manual engines 與 134 Rust coverage 仍由各自 owner 處理。
- search config 主資料、icon 附件與 browser SERP categorization 是不同 collections；不得用 DDG filter 或單一 guard 代稱其餘路徑已受控。維持 `audit_pending`，本 note 不宣產品驗收。

## Conclusion

- Patch: 142-toolkit-search.patch
- Prefs: 142-toolkit-search-prefs.json
- Filters search engine config to DuckDuckGo only when `patch.search.engines.enabled = false` (default). Three interception points in SearchEngineSelector.sys.mjs: (1) filter `_configuration` array to DDG + metadata records, (2) block `_onConfigurationUpdated`, (3) block `_onConfigurationOverridesUpdated`. Works with 134-utils.patch (blocks RS URLs) and 134-services-fallback.patch (forces local dumps). Users can still add custom engines via OpenSearch or extensions.

## Changelog

### 2026-12-03 - 結案為 patch_created（固定預設 DDG、保留手動加入、不自動上網拉清單）

- 依 owner 原則（固定預設引擎、保留 OpenSearch／擴充套件手動加入、不自動上網拉清單）結案為 `patch_created`。
- 確認 `142-toolkit-search.patch`（`2026-10-30` 移植 ESR 153 `SearchEngineSelector.sys.mjs` 三處攔截）通過 `git apply --check`，且 `142-toolkit-search-prefs.json` 已設 `patch.search.engines.enabled: true`（`true` 啟用過濾／阻擋遠端更新 callback）。
- `search-config-v2`／`search-config-icons` 的 RemoteSettings `LOAD_DUMPS` 與網路阻斷歸屬 `134-services`／`134-remotesettings` 審計；實際 DDG 固定預設、手動新增與無遠端更新留待 build 後 live test 驗證。
- 原檔備份於 `.trash/142-toolkit-search-esr153-20261203/`。

### 2026-03-12 - Initial creation (Konform integration)

- DDG-only filtering in SearchEngineSelector.sys.mjs
- Reference: Konform `bb43525-no-rs-searchengines.patch`

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／未套：**artifact正反向check均1，153 SearchEngineSelector.sys.mjs與HEAD一致且無patch.search.engines.enabled reader；schema的exists-and-applied未滿，改audit_pending。JSON／template:503實際true，artifact三個getBoolPref(key,true)均true時保護、false走原路；與原body的false/default字樣有歷史落差，兩者保留，不翻值或重定政策。
- **完整效果保留：**不僅DDG engine records，還需保留non-engine metadata、defaultEngines.globalDefault／globalDefaultPrivate=ddg、specificDefaults=[]，以及configuration／overrides兩update callback阻斷；不是只驗pref或只過第一filter。Manual OpenSearch／user engines／extensions仍是原Goal允許的不同入口，不新增全域engine ban。
- **153真實模型：**89–128載入v2資料至#configuration及Rust #selector.setSearchConfig／setConfigOverrides，fetch:219使用Rust selector；callbacks:368/395直接更新Rust資料。舊artifact的public cache／rustSelectorFeatureGate context已不同，不能只改JS cache便當Rust已受控。SearchUtils:175/183仍用search-config-v2／overrides-v2；實體dump有156engine records含ddg、defaultEngines globalDefault=google及10specificDefaults，故v1移除不等於此Goal退休。
- **依賴／歷史：**filter發生在取得RS資料之後，不自行證明無初始fetch或所有RS無網路；Utils URL／LOAD_DUMPS與Fallback附件等不同coverage仍待處理，不能當作本列缺hook的替代。fixed140原source未套、working140已有patch要分開，true polarity為既有artifact語義，未觀察實際traffic。
- **狀態／保全：**固定三人及parent核對後改audit_pending；保留f78d完整Goal/body、patch_created:2026-03-12，不發明security_audit。僅改status／last_updated並追加註解；未改artifact／source／JSON／template／sibling，未apply／build／runtime tests。待完整三interception及兩模式的153整合／授權驗收，不縮成pref-only或自行設新engine policy。
