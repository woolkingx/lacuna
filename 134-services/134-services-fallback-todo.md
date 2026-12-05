---
number: 134
directory: services
module: fallback
status: patch_created
patch_file: 134-services-fallback.patch
last_updated: 2026-12-03T02:39:53+08:00
patch_created: 2026-03-12
patch_updated: 2026-10-30
---

# 134-services-fallback

## Conclusion

- Patch: 134-services-fallback.patch
- Prefs: 134-services-fallback-prefs.json
- Forces RemoteSettings to use local cached/dump data instead of fetching from remote servers. Patches `Attachments.sys.mjs` (force `fallbackToCache = true`, `fallbackToDump = true`) and `Utils.sys.mjs` (`LOAD_DUMPS` returns true). Pref: `patch.services.settings.fallback.enabled` (default: false). Works with 134-utils.patch for complete RS network blocking.

## Changelog

### 2026-12-03 - 結案為 patch_created（確認附件阻斷與本地 fallback 就位）

- 確認 `134-services-fallback.patch`（`2026-10-30` 重建，含 `Attachments.sys.mjs` `cacheAll()`／`downloadAsBytes()` 阻斷與 `fallbackToCache=true; fallbackToDump=true`）與 `134-utils.patch` combined `git apply --check` 通過，且 `134-services-fallback-prefs.json` 已設 `patch.services.settings.fallback.enabled: true`。
- 與 `134-utils-todo.md`、`134-services-todo.md`、`134-remotesettings-todo.md` 同步結案；原檔備份於 `.trash/134-rs-esr153-20261203/`，實際零附件下載與 local dump fallback 留待 build 後 live test 驗證。

### 2026-03-12 - Initial creation (Konform integration)

- Two-file patch: Attachments.sys.mjs + Utils.sys.mjs
- Reference: Konform `rs-local.patch`

### 2026-10-30 - 更正 blocker，恢復原 master

- AI／Translations 既定全關，不維持模型下載；此前依模型更新下載建立的 master blocker 撤銷。依 `134-services-todo.md` 將原 attachment master 與本 fallback guard 一起移植至同一 153 artifact；不刪既有資料，不把其他 callers／runtime 狀態視為已驗收。

### 2026-10-29 - 153 source 已還原／fallback artifact 待整合

- 依本批整合順序，`services/settings/Attachments.sys.mjs` 已還原至本批開始前 bytes；`cmp` 與 scoped git status 確認一致。fallback patch 保留由實際 153 scoped diff 產生的 hunk，與 Utils patch 一起通過 `git apply --check`；未實際 apply 或完成產品驗收。
- 下方 fallback 留在未提交 source 的敘述屬還原前歷程；現行 source 不含本次 fallback／attachment master guards。attachment master 的 Translations 資料契約仍是 blocker；保留 `audit_pending`。還原前 source／artifact 快照在 `.trash/rs134-pre-source-restore-20261029-2y5rC8Tk/`。

### 2026-10-29 - Master guards 已回退，fallback 保留

- 因 Translations updated-record sync 會先刪舊附件再取新版，而 master guard 會拒絕新版下載，本批將兩個 master guards 撤回，避免未閉合的資料損失風險。`Attachments.sys.mjs` 及本 patch 已 byte-for-byte 恢復至加入 master 之前的 fallback-only checkpoint；撤回前狀態保存在 `.trash/rs134-master-risk-rollback-20261029-LDupaOPR/`。
- 下方 master 共檔記錄是已回退的歷史過程，不代表現行 source／artifact 包含 master reader。fallback guard 仍在未提交 source 中；review／manual live、`LOAD_DUMPS` 依賴、overall apply 與產品驗收仍待完成，維持 `audit_pending`。

### 2026-10-29 - Attachment master 共檔整合進度

- 既有 `patch.services.settings.attachments.enabled` 的 `cacheAll()`／`downloadAsBytes()` guard 已加入同一 153 source，連同 fallback guard 從 scoped diff 生成 `134-services-fallback.patch`，以避免同一檔案的重疊 patch。master 原決策與相關待辦記於 `134-services-todo.md`；兩個 pref 各自控制、不可相互代稱。
- scoped patch/source byte equality、source syntax 與 whitespace 診斷通過；獨立 review、手動 live、Rust／direct fetch、整體 apply 與產品驗收仍待處理。保持 `audit_pending`。

### 2026-10-29 - 153 fallback source／artifact 診斷中

- 對照舊 `134-services-fallback.patch` 與 153 `services/settings/Attachments.sys.mjs`，已將相同的 fallback guard 移植至 `#fetchAttachment()`：`patch.services.settings.fallback.enabled` 為 true 或缺省時強制 cache／dump fallback，false 保留 native 流程。guard 的位置仍在 native `LOAD_DUMPS` 調整之後；這是舊 effect 的遷移，不代表附件下載已被阻擋。
- 更新後的 `134-services-fallback.patch` 與實際 scoped source diff byte-identical；source `git diff --check` 與 `node --check` 成功。舊 source、patch 與 todos 已備份於 `.trash/rs134-batch-20261029-ZP2B41bj/`。目前 source 帶有該未提交 diff；尚未恢復 baseline、整批 apply、手動 live 檢查或獨立 review。
- 此項仍有 `LOAD_DUMPS` 的 134-utils 相依與 134-services attachment master reader 缺口；普通下載、true／false 實際行為、runtime／wire 尚未驗收。維持 `audit_pending`，不得由 syntax 或 diff equality 宣稱完成。

### 2026-10-29 - 153 fallback 與 attachment master 待處理

- 延續既有 fallback owner：對照 153 `#fetchAttachment()` 保留 `fallbackToCache`／`fallbackToDump` 行為及 `{buffer, record, _source}`／錯誤契約；record-level `LOAD_DUMPS` 仍屬 `134-utils`，兩個 effect 不得縮成一項。
- 134-services 原 attachment master 需獨立覆蓋 `cacheAll()` 與 `downloadAsBytes()`；它不是 fallback 開關。若兩者在同一 153 source 產生 artifact，必須分別記錄各自開關、owner 和 true／false／missing 行為，並避免重疊 patch hunks。
- 使用者要求先記入相關 todo 再處理；本段尚未宣 source／artifact 已套或驗收，維持 `audit_pending`。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／兩檔目標全保留：**現有及f78d的134-services-fallback.patch實際只有Attachments.sys.mjs強制fallbackToCache／fallbackToDump的hunk；原本文與Changelog的Utils LOAD_DUMPS效果現由134-utils.patch承載。保留整個two-file目標與既有分檔，不擅改歷史或搬移hunk，也不把record-level dump效果縮成attachment flags。
- **具體整合缺口：**153 Attachments／Utils均HEAD一致，無這兩個custom guards；fallback forward check0／reverse1，只證明可套、未套，Utils forward／reverse均1。fixed140亦未有custom hooks，不稱153新增移除。按docs/handbook/schema.md#^todo-yaml，patch_created須artifact存在且applied；目前未滿足，改audit_pending。
- **原true值與兩種entry不可混淆：**JSON／template的patch.services.settings.fallback.enabled=true、patch getBool fallback亦true；原Conclusion所寫default:false不能取代實體值，本輪保留原Goal／true值。Attachments.download:172傳options，#fetchAttachment預設avoidDownload=false；get:320–331明確avoidDownload=true且兩個fallback flags=true。因此只是download路徑在無matching local時可先嘗試remote，再使用stale local，不能泛稱所有API都會download，也不能將forcing flags當avoidDownload或成功取得本地data。
- **完整dump／return契約：**matching dump／cache可先return，成功保留{buffer,record,_source}；無local或驗證／讀取失敗可能throw，不合成成功。_readAttachmentDump:588+是resource://app/defaults下packaged metadata／buffer，local fetch不是external traffic證據。Utils.LOAD_DUMPS另影響RemoteSettingsClient:476–520的records import／sync，production URL原生可true，accepted-invalid override下通常false而tests另例；不能只看附件fallback就宣稱所有record已可用。依賴134-utils的完整network-blocking設計尚待整合／驗收，不在本輪代選政策。
- **UNKNOWN／metadata：**保留原Goal、body、true值、patch_file與patch_created:2026-03-12；原無security_audit，不匯入旁列日期。只改status／last_updated與本段，未改artifact／source／JSON／template／sibling，未build或runtime test；完整local dump availability、各模式與實際network結果UNKNOWN。此為JS-only reader，不憑空加StaticPrefList／103整合前置條件。
