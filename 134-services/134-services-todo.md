---
number: 134
directory: services
module: services
status: prefs_only
last_updated: 2026-12-03T02:39:53+08:00
---

# 134-services

## Conclusion

- Patch: none
- Prefs: 134-services-prefs.json
- Master services prefs (RemoteSettings master switch, Sync marker pref). Source-level patches in 134-utils and 134-services-fallback.

### 2026-12-03 - 結案為 prefs_only（同步 134-utils／134-services-fallback 結案）

- 與 `134-utils-todo.md`、`134-services-fallback-todo.md`、`134-remotesettings-todo.md` 同步結案為 `prefs_only`；`134-services-prefs.json` 的 `patch.services.settings.enabled: true` 與 `patch.services.settings.attachments.enabled: true` 已由 `134-utils.patch`（含 `RustSharedRemoteSettingsService` 守衛）與 `134-services-fallback.patch` 完整承接。
- 原檔備份於 `.trash/134-rs-esr153-20261203/`；實際運行期 RS 行為留待 build 後 live test 驗證。

### 2026-10-30 - 更正 Translations blocker

- 使用者確認 AI 全關；舊版 `browser.translations.enable=false`，不要求維持模型下載或更新。先前以 Translations 模型更新流程要求額外在途協調、回退 attachment master，是錯誤推導；撤銷該 blocker，依 140 原 attachment master 及現有 true／missing 防護、false 原生語義繼續移植。不主動刪除既有資料。
- 這不代表其他 RS attachment callers、security feed freshness、Rust 或實際 runtime 已驗證；仍依原 todo 核對其契約。

### 2026-10-29 - Attachment cache 與在途風險

- `Attachments.sys.mjs` 的 cache key 預設是 `record.id`，且遠端下載後的 `cacheImpl.set` 非同步、不等待持久化；舊／新 record 共用 ID 時，單純先下載再刪舊可能刪除新 entry，舊在途 set 也可能晚於新 set。此為 same-family context-isolated 靜態審查與 source 證據，並非 runtime 資料損失觀測。
- master true 時跳過 Translations replacement 可以避免該 handler 刪除舊 cache，但 record／attachment 版本相容性尚 UNKNOWN；單純擋新的 sync 入口也不能取消已在途 sync／下載／cache write。需連同 `102-translations-todo.md` 的 false 原生、toggle／in-flight 與 local data 契約處理；master guard 保持回退、`audit_pending`。

### 2026-10-29 - Attachment master 暫時回退（取代下方進度）

- 新舊 source 核對發現：ESR 140.9 與 153 的 Translations updated-record sync 均在舊附件已下載時，先 `deleteDownloaded(old)` 再 `download(new)`；這是繼承契約，不是 153 新增。若 attachment master 先拒絕新下載，可能留下舊附件已刪／新版未取得。此條件式資料損失風險不符合本批保留既有資料的約束。
- 因此已撤回本次加入 `cacheAll()`／`downloadAsBytes()` 的 master guards；source 和 `134-services-fallback.patch` 當時先 byte-for-byte 回到加入 master 前的 fallback-only checkpoint；隨後臨時 source 已還原至本批開始前 bytes，fallback-only artifact 保留待整合。撤回前狀態保存在 `.trash/rs134-master-risk-rollback-20261029-LDupaOPR/`，原 pre-master 快照在 `.trash/rs134-attachment-master-20261029-UJUkFpQJ/`。
- Attachment master reader 再次未整合；須先按 `102-translations-todo.md` 和其他 caller 的資料／失敗契約釐清，再重新選安全順序；不將風險視為已修復。維持 `audit_pending`。

### 2026-10-29 - Attachment master 153 source／artifact 診斷中

- 在 153 `services/settings/Attachments.sys.mjs` 依 140 歷史 guard 對 `cacheAll()` 與 `downloadAsBytes()` 加入既有 `patch.services.settings.attachments.enabled` reader；true／missing 時分別回 `null` 和拋 `Downloader.DownloadError`，false 保留 native 路徑。此 guard 不作用於普通網頁 Downloads API；local attachment fallback 仍由另一個既有 switch 控制。
- 為避免同一 source 檔的兩份 patch 重疊，本批與 fallback guard 一同由 scoped source diff 更新 `134-services-fallback.patch`；master／fallback 的決策與開關仍各屬本 todo／fallback todo，不合併成單一語義。該 patch 與目前 source diff byte-identical，syntax／whitespace 診斷通過；舊 source／artifact 有精確備份。相關 source 尚有未提交變更，獨立 review、手動 live 與整體 apply 均未完成。
- 此 source 限於 JS RS `Downloader`；不能由它宣稱 Rust RS、direct fetch、startup bundle 或全部官方服務下載已阻擋。維持 `audit_pending`；未執行產品驗收。

### 2026-10-29 - Attachment master 原決策待處理

- 140 歷史 `61fdffe0f1e` 的 `134-services-attachments.patch` 以當時 false=防護攔 `cacheAll()` 與 `downloadAsBytes()`；`8f5dc7ec6d1` 後該 artifact 被移除，現行 `patch.services.settings.attachments.enabled=true` 在已檢查 artifacts／153 source 無 reader。保留現行 true／false／missing 極性與原目標，不以 fallback flags 代替 master。
- 待在 134 owner 內對照 153 `Attachments.sys.mjs` 的 bulk `null`、bytes `DownloadError`、local cache／dump fallback 與現有呼叫者契約；只控制 RS 官方服務附件，不把普通網頁下載或所有 system-principal requests 當成同一條路徑。相關 fallback owner 的待辦記在 `134-services-fallback-todo.md`。
- 此段是待處理的精確契約，不代表 reader／patch 已產生、套用或驗收；維持 `audit_pending`。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／原Goal與兩個true保留：**實際JSON只有patch.services.settings.enabled與patch.services.settings.attachments.enabled，均為bool true且template各一筆一致。7eb7dbf2ddf歷史明訂true=protection／blocked，不由enabled字面推翻，也不把值改false來迴避缺失reader；保留master、attachment blocking及原Sync文字範圍。
- **兩種不同的具體缺口：**master有134-utils.patch的SERVER_URL／LOAD_DUMPS／舊SearchUtils effects，但153 Utils仍HEAD一致、無guard，artifact forward／reverse均1；attachment master則在現行authored *.patch沒有任何reader，不只是已有guard未套。153相關settings／sync sources無這兩個custom讀取；fixed140 commit的services／browser／toolkit查attachments key亦0 exact matches，不稱153新移除或假裝已繼承該master。因此prefs_only不足以代表原source-dependent防護已完成，改audit_pending。
- **不可用別的flag充數：**134-services-fallback.patch讀的是patch.services.settings.fallback.enabled，不是attachments.enabled；它的可套未套（forward0／reverse1）與cache／dump效果不能當成attachment master已實作。保留原完整效果與各自ownership，不搬hunk、不新增policy、也不以fallback成功假定所有下載已停。
- **Sync marker原文／既有決策：**8f5→7eb→f78的own JSON始終只有這兩個RS keys，沒有Sync marker。已讀134-sync既有single-FxA-gate／Prefs:none決策；實體services/sync/Weave.sys.mjs:142–146是username與identity.fxaccounts.enabled。此為另一owner的控制／coverage，不補第三key、不重新要求Sync product decision，也不以Native Sync gate替代這兩個RemoteSettings缺口；原generic文字保留並指出對應差距。
- **UNKNOWN／metadata：**保留f78d原Goal／完整body／值，不改source／patch／JSON／template／sibling；這是JS-only readers的整合／缺失問題，不憑空加103或StaticPrefList前置條件。未build、runtime／profile／各模式與實際network驗收UNKNOWN；缺口是實體source evidence，不僅因sibling pending。原無patch_created／security_audit，不匯入134-sync Jan03；只改status／last_updated並追加本段。
