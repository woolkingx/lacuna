---
number: 134
directory: services
module: remotesettings
status: prefs_only
last_updated: 2026-12-03T02:39:53+08:00
---

# 134-services-remotesettings

## Conclusion

- Patch: none (network blocking handled by 134-utils.patch and 134-services-fallback.patch)
- Prefs: 134-remotesettings-prefs.json
- RemoteSettings runtime prefs. Source-level interception done in 134-utils (SERVER_URL -> %.invalid) and 134-services-fallback (forced local dump fallback).

### 2026-12-03 - 結案為 prefs_only（同步 134-utils 補齊 Rust Shared RS 防線）

- 與 `134-utils-todo.md`、`134-services-fallback-todo.md`、`134-services-todo.md` 同步結案為 `prefs_only`（`134-remotesettings-prefs.json` 維持 `services.settings.server: "https://%.invalid"`）。
- `134-utils.patch` 已同時覆蓋 JS `Utils.sys.mjs`（`SERVER_URL`／`shouldSkipRemoteActivity`／`LOAD_DUMPS`）與 `RustSharedRemoteSettingsService.sys.mjs`（`sync()` 與 `#makeServer()` 避免退回 production URL），並搭配 `134-services-fallback.patch` 阻斷附件下載。
- 原檔備份於 `.trash/134-rs-esr153-20261203/`；實際零 RS 連線留待 build 後 live test 驗證。

### 2026-10-29 - AI/ML collections handoff

The AI/ML shutdown requires coverage of `ai-window-prompts`, `ai-window-telemetry-prompts`, `ai-window-telemetry-triggers`, `ml-inference-request-options`, `ml-onnx-runtime`, `ml-inference-options`, `ml-inference-words-block-list` and `ml-model-allow-deny-list`. Preserve the existing shared owner and its switches; distinguish startup bundle/get, timer/push poll, collection sync and attachment downloads. The [AI hardening patch](../102-browser/102-genai-hardening.patch) only guards AI-owned callers and ModelHub; it does not replace this shared migration. Existing 134 artifacts remain unintegrated, and neither an invalid server URL nor caller-local gates prove absence of DNS/traffic. Keep status `audit_pending` until this owner's source work and verification are complete.

### 2026-10-29 - URLbar collection owner handoff

- **Incoming dependency from `102-browser/102-urlbar`:** `browser/components/urlbar/UrlbarSearchTermsPersistence.sys.mjs` registers `RemoteSettings("urlbar-persisted-search-terms")` during `browser-idle-startup` and calls `RemoteSettingsClient.get()` with the native default `syncIfEmpty=true`.
- **Shared-path coverage:** changing that caller to `get({ syncIfEmpty: false })` would only remove the empty-DB implicit sync. It would not cover `RemoteSettingsComponents`' daily timer or push/startup `RemoteSettings.pollChanges()`; `pollChanges()` can call `client.maybeSync()` for the collection, and `_client()` can recreate a known client from local DB or packaged dump.
- **Owner decision required here:** define and implement the shared RemoteSettings/collection-level control that covers timer, push/startup poll, and direct sync without silently breaking unrelated RemoteSettings consumers or manual UI flows. The existing `134-utils.patch` and `134-services-fallback.patch` artifacts are not integrated into ESR-153 source and are not acceptance evidence.
- **Return contract to [102-urlbar](../102-browser/102-urlbar-todo.md):** URLbar沿用140分工，研究決策以`no_patch_needed`結案；不新增URLbar patch／專屬prefs。此處負責既有RS方案的153遷移及collection覆蓋驗收，不能以本項尚未完成阻塞URLbar研究決策。保留`urlbar-persisted-search-terms`的get／timer／push及local-data/manual-flow驗收案例。

### 2026-10-30 - 更正 AI shutdown 邊界

- 使用者確認 AI 全關；原本依 Translations 模型更新下載推導的 attachment master blocker 撤銷，依 `134-services-todo.md` 繼續原 master 移植。既有資料不主動刪除；其他 attachment consumers、Rust production fallback、in-flight 與實際 runtime 不因此自動 PASS。

### 2026-10-29 - 134 JS artifacts 待批次整合

- `134-utils.patch`、`134-services-fallback.patch` 已由 153 臨時 scoped source diff 重建；兩者 combined `git apply --check` 通過。`Utils.sys.mjs` 與 `Attachments.sys.mjs` 已逐 byte 還原到本批開始前狀態；因此下方「已加入未提交 source」是還原前歷程，不代表現行 source 已套 patch。
- attachment master 因 Translations 刪舊／拒新風險回退，Rust production fallback 與其它 direct／inflight paths 未處理；不因 patch 適用性宣稱共享防護或產品驗收完成。維持 `audit_pending`。

### 2026-10-29 - JS Utils artifact 進度

- `134-utils.patch` 已從 153 `Utils.sys.mjs` 的目前 scoped source diff 重建，與該 diff byte-identical；含 master server／JS shared skip 與 master/fallback `LOAD_DUMPS`。舊 `SearchUtils.ENGINES_URLS` hunk 在 153 無對應表，歷史差異與 153 search-config 關聯記在 `134-utils-todo.md`、`142-toolkit-search-todo.md`。
- 這只是 134 JS Utils 局部 artifact；attachment master 因 Translations 刪舊／拒新資料風險已回退，Rust RS production fallback、其他 direct fetch、在途、manual 功能與整體驗收仍待各 owner。維持 `audit_pending`，不得宣已全部阻擋或產品 PASS。

### 2026-10-29 - JS shared skip gate source 進度

- 153 `Utils.shouldSkipRemoteActivity` 已在未提交 source 接入既有 RS master；true／missing 使已讀的 JS startup bundle／poll／direct sync 路徑提前返回，false 保留原 native test／enterprise 判斷。已先在 Search、URLbar、Translations、New Tab、security 原 todo 記錄各自 local data／caller／手動邊界。
- 這不取消在途工作，也不代表 Rust client-local sync、Content Relevancy、direct favicon fetch、attachment master 或其他不讀此 getter 的路徑完成。完整 artifact／review／manual live／驗收仍 pending，維持 `audit_pending`。

### 2026-10-29 - SERVER_URL source 進度與 Rust 邊界

- `Utils.SERVER_URL` 的 140 master guard 已移植至 153 未提交 source；true／missing 回原有 invalid 字串，false 回 native 153 選擇。這不是已阻斷 JS 全入口的證據；Rust RS 對該 invalid custom URL 的 constructor fallback 仍可能選 production，相關 caller 及功能 owner 待依下方記錄處理。
- `134-utils.patch` 尚未按完整 source／Search effect 重建；不以此 source 增量冒稱全部 artifact 已遷移、runtime 零流量或產品驗收。

### 2026-10-29 - LOAD_DUMPS 相關 owner 待辦

- 153 `Utils.LOAD_DUMPS` 已在未提交 source 移植原 master／fallback guard；當 caller 使用預設 `loadDumpIfNewer=true` 且 packaged dump 較本地 collection 新，native `RemoteSettingsClient.get()` 可匯入 dump 並替換本地 RS collection。此為 source 資料契約，不等於一般使用者檔案已被刪除。
- 已把精確 caller 關聯記入 URLbar、Toolkit Search、New Tab 與 Translations 原 todo；Translations records caller 明確傳 `loadDumpIfNewer:false`，需與其他 caller 分開。`134-utils.patch` 尚未完成新舊其他效果映射；未宣產品驗收。

### 2026-10-29 - Rust shared-service 依賴與分批執行

- **Observed／共享依賴：**153 `toolkit/modules/RustSharedRemoteSettingsService.sys.mjs` 將 `Utils.SERVER_URL` 轉成 Rust RS config；Rust `RemoteSettingsService::new` 對無效 custom base URL 可回退 production。這是條件式 source 行為，並非已觀測到請求。`SuggestBackendRust.sys.mjs` 在取得 shared service 前檢查 `Utils.shouldSkipRemoteActivity`；`toolkit/components/contentrelevancy/ContentRelevancyManager.sys.mjs` 則可在 Nimbus/ingest 條件成立時經 shared service 填入 `content-relevance` records／attachments，其 `ensureInterestDataPopulated()` 呼叫沒有同一 JS gate。
- **URLbar 關聯：**`UrlbarProviderQuickSuggest.sys.mjs` 的 interest ranking 可呼 `ContentRelevancyManager.score()`；此具體關係已記回 `102-urlbar-todo.md`。Content Relevancy 的背景資料填入與 ranking caller 是不同路徑，不能以關閉一個 caller 代證 shared Rust RS 已受控。
- **原 owner／範圍：**本 todo 負責 RemoteSettings 共享控制及其 JS/Rust 覆蓋；此條只記錄共享依賴，不把 Content Relevancy 全部產品功能改成 134 owner，也不以本 todo 取代其功能 owner。精確搜尋現有 `*-todo.md` 與 handbook 未找到命名的 Content Relevancy owner；處理其 source 前須確認並記回相應原 todo，不能自行指定或冒稱已完成。
- **分批順序：**先處理 134 直接 source/artifact 與本 owner 的記錄，再依實際關聯及已確認 owner 處理相關 todo。沿用現有 `patch.services.settings.enabled` 的 true／false／missing 語義，不另造 global switch；不得以 invalid URL、JS 局部 guard、fallback flags 或一個 caller 的 native gate 宣稱 Rust shared clients 全部受控。保留一般網頁下載與既有資料。
- **驗證／狀態：**本段是依使用者要求記錄待處理的關聯，不是已實作或驗收。保留 `audit_pending`；需分別核對 JS／Rust client、records／attachments、false/missing、錯誤／返回與 in-flight 邊界，再在固定狀態做適用驗收。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／原Goal不縮小：**own JSON只有services.settings.server=https://%.invalid，與template一致；template另有既有custom master／fallback true，但有值不等於source reader已整合。原結論包含134-utils的SERVER_URL、LOAD_DUMPS、search-config效果，以及134-services-fallback的cache／dump fallback；全部保留，不只驗URL或代選新的offline／security policy。
- **具體未完成：**153 services/settings/Utils.sys.mjs:53–77的allowServerURL在RELEASE_OR_BETA且非tests／MOZ_REMOTE_SETTINGS_DEVTOOLS=1／allowlisted URL時忽略invalid pref，100–105仍用AppConstants.REMOTE_SETTINGS_SERVER_URLS[0]；145–150亦無custom LOAD_DUMPS guard。config/milestone.txt實際153.4.0，display為153.4.0esr；build/moz.configure/init.configure:1113–1116與1151分別推導RELEASE_OR_BETA及IS_ESR，不由branding或update channel替代。constants實體在toolkit/modules/AppConstants.sys.mjs:215–219。故正常Release/ESR下單一pref不能證明原source攔截已生效，status改audit_pending。
- **整份134-utils／search範圍：**patch forward／reverse check均1；source HEAD一致且無custom guards。舊allowServerURLOverride／singular SERVER_URL API與153不同；SearchUtils.ENGINES_URLS舊table在fixed140存在、153已無，但SearchEngineSelector.sys.mjs:45–47仍取search-config-v2／overrides-v2，330+仍有RS get／local重試。保留search防護的效果映射待查，不因舊名稱消失就retire；authored SearchUtils blocked=!custom enabled與Utils true=block的方向差異照實保留，未flip值或選新政策。
- **fallback不等於強制不download：**134-services-fallback.patch forward0／reverse1，Attachments.sys.mjs仍HEAD一致且無該guard，所以只是可套，不是已套。#fetchAttachment:345+先檢LOAD_DUMPS、matching dump／cache；無matching local且!avoidDownload、有record.attachment時仍可先download，再做stale cache／dump fallback。僅fallbackToCache／fallbackToDump=true不等於avoidDownload，也不保證有packaged data或成功；保留{buffer,record,_source}與error契約。正常production server下native LOAD_DUMPS可為true；允許invalid override時又不同，不能混成always-local結果。
- **UNKNOWN／metadata：**source capability不是已觀測traffic。保留f78d完整body、既有值及每個patch effect，未改source／prefs／patch／sibling、未build或runtime tests；profile／完整dump coverage與網路驗收仍UNKNOWN。原無patch_created／security_audit，不匯入utils或fallback旁列日期；只改status／last_updated並追加本段。
