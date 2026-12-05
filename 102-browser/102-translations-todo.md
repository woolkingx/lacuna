---
number: 102
directory: browser
module: translations
status: patch_created
patch_file: 102-translations.patch
last_updated: 2026-12-03T01:31:22+08:00
patch_created: 2026-01-10
patch_updated: 2026-12-03
security_audit: 2026-01-09
---

# 102-browser-translations

## 2026-10-30 更正：AI／Translations 不下載

- 使用者確認 AI 全關；Translations 舊 pref 為 `browser.translations.enable=false`，140 Settings 在 false 時直接返回。此前把維持模型更新下載當成 134 blocker 是錯誤目標，撤銷該 blocker；不實作模型下載、更新或在途協調，也不主動刪除既有資料。
- 153 Settings 路徑仍需依本 todo 的既有 AI shutdown handoff 防止關閉時自動初始化；這不是重新開啟 AI 工作或允許模型下載。現行部署及 runtime 狀態尚未驗證。

## 2026-10-29 Attachment cache 與在途資料契約

- Same-family context-isolated 靜態審查及 source 核對：`Attachments.sys.mjs` 預設以 `record.id` 作 attachment cache key；舊／新 record 若 ID 相同，`deleteDownloaded(old)` 也可能刪除新版本的同 key entry。遠端下載的 `cacheImpl.set(...)` 不等待完成便返回，因此先呼 `download(new)` 並不能證明新附件已持久化，亦不能證明舊在途寫入不會覆蓋新 entry。
- master true 時跳過整個 replacement handler 可避免該 handler 刪舊，但 RS record 與保留附件版本可能不匹配；是否可安全使用仍 UNKNOWN。只阻止新的 sync 入口也不會取消已在途 sync、下載或 cache write。保留 false 原生行為、toggle 中的資料安全和已有 API 的契約需一起處理，不能以簡單調換呼叫順序當作完成。
- 本項是靜態條件式風險，未觀測實際資料損失，未執行 live／runtime 驗證；134 attachment master 仍回退、狀態維持 `audit_pending`。

## 2026-10-29 Attachment update 資料保護 blocker

- 已確認 ESR 140.9 `toolkit/components/translations/actors/TranslationsParent.sys.mjs:1960–2004` 與 153 同樣在 `#handleUpdatedRecords()` 對已下載的舊 record 先嘗試 `deleteDownloaded(recordBeforeUpdate)`，再呼叫 `attachments.download(recordAfterUpdate)`；這是繼承的資料契約風險，不是 153 新增。134 attachment master 若直接拒絕後者，成功刪除舊附件後可能只留下下載失敗，不能視為保留本地資料。
- 為避免帶著此未解契約推進，134 批次已回退該 master guards，保留 fallback-only artifact；臨時 153 source 隨後已還原至本批開始前 bytes；master 仍待本 todo 與 134 owner 共同處理。此為條件式 source 風險，沒有宣稱已發生刪除；AI/ML 既定暫停狀態不變。

## 2026-10-29 Shared RS attachment 關聯待辦

- `TranslationsParent.sys.mjs` 的 model／WASM 取得及 updated-record sync listener 使用 RS attachments；當舊附件已下載時，sync 可刪舊版本並嘗試下載新版本。134 attachment master guard 已因資料保護風險回退；若將來重啟，需由本 todo 核對該失敗、local data／cleanup 與 existing handoff 的相容邊界。
- `getMaxSupportedVersionRecords()` 明確傳 `loadDumpIfNewer:false`；不能把一般 `.get()` 的較新 dump 覆寫路徑直接套到這個 caller。空 DB／dump 匯入、sync listener 附件刪舊再下載與其錯誤契約仍需分開處理。
- 134 擬將 master 接入 `Utils.shouldSkipRemoteActivity`；`TranslationsParent` 在 WASM records 為空時會對 WASM／model client 呼叫 `sync()`，因此該 fallback sync 在 master true 時會提前返回。需分開核對既有 AI shutdown 決策、local records／error、已在途 sync 與先刪舊附件的資料契約。
- 本 note 不重啟暫停的 AI 工作、不改 translation policy 或宣 source 已完成；原 `audit_pending` 和 AI shutdown handoff 保留。

## 2026-10-29 AI shutdown handoff

The user-approved AI/ML shutdown includes the independent TranslationsEngine, including manual inference; the older lazy-load-for-future-use intent below remains historical rather than an exception to this goal. Existing `102-translations-prefs.json` declares `browser.translations.enable=false`; the new AIControls policy also declares it blocked/locked. The ESR-153 Settings model-list RemoteSettings path recorded below and the original patch's integration remain this todo's responsibility. Neither the old artifact nor the new policy has been proven deployed or wire-free; status stays `audit_pending`.

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-translations-research-report.md`](../docs/report/2026-10-26-esr-153-102-translations-research-report.md)

- Patch: 102-translations.patch（已於 ESR 153 重建適配 `browser/components/preferences/main.js` `initTranslations()`）
- Prefs: 102-translations-prefs.json（`"browser.translations.enable": false`）
- **決策結果**：`patch_created`。ESR 153 移除了 `initTranslations()` 舊版 `browser.translations.enable=false` early return，會在打開設定頁時無條件呼叫 `TranslationsState.create()` 觸發 RemoteSettings `translations-models` 同步。重建後 patch 在 `browser.translations.enable == false` 時直接退出（完整關閉自動與點擊載入），若使用者手動開啟則改採點擊 `translations-manage-settings-button` 時才 lazy-load。因 AI／Translations 已全關且不下載模型，無需更動 `TranslationsParent.sys.mjs` 的 attachment cache 契約。

## Changelog

### 2026-12-03 - 重建 102-translations.patch 適配 ESR 153 並補回停用閘門（結案為 patch_created）

- 依 owner 決策重建 `102-translations.patch` 適配 ESR 153 `browser/components/preferences/main.js`（`L1366` 處）：當 `browser.translations.enable == false` 時直接 `return` 阻斷 `TranslationsState.create()` 與 RemoteSettings `translations-models` 同步；若手動開啟則維持按鈕點擊才 lazy-load。
- 因 AI／Translations 全關且不下載模型（見 2026-10-30 更正），不修改 `TranslationsParent.sys.mjs`；原檔備份於 `.trash/102-translations-esr153-20261203/`。
- 驗證 `sha256` 還原一致與 `git apply --check` 通過；設定頁開啟與零 RemoteSettings 行為留待 build 後 live test 驗證。

### 2026-01-17 - Module disabled via pref

- Set `browser.translations.enable = false` as default

### 2026-01-10 - Patch created

- Target: `browser/components/preferences/main.js` initTranslations()
- Strategy: lazy-load language list on user click instead of page load

### 2026-05-24 - YAML schema convergence

- Rename non-canonical field `audit_completed` → `security_audit` (canonical name per schemas/todo-frontmatter.schema.json)

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**以最新9c9bc63a0c4 todo本文／日期為原記錄，不回退到通用f78d。JSON唯一browser.translations.enable=false與generated template單一同值一致；該pref仍在TranslationsFeature／actor registration生效，並非dead pref，也不是compile-out。保留lazy-load patch留待未來的原決策，不自行新增AI控制pref。
- **153實際缺口：**fixed140 main.js的initTranslations先在pref=false時return；153移除該外層return，只更新legacyTranslationsVisible的hidden／setting-hidden。parent完整讀951–1376，General init約806仍呼叫，1366無條件TranslationsState.create。隱藏UI不阻止這條自動資料入口，file初次混淆已更正，不作完成證據。
- **資料鏈：**實際 `toolkit/components/translations/actors/TranslationsParent.sys.mjs` 的getSupportedLanguages（約2150）→getNonPivotLanguagePairs（2107）→#getTranslationModelRecords（2643）→getMaxSupportedVersionRecords（2556）→RemoteSettings client.get(syncIfEmpty:true)，鏈中沒有master-feature gate。這是cold-cache條件下的sync能力／原Settings自動清單目標未閉合，不是已觀測到HTTP或模型binary下載。new-pane明確導航路徑不消除General自動入口。
- **狀態結論／UNKNOWN：**固定team與parent改 `module_disabled` → `audit_pending`；原patch forward scoped HEAD index apply-check PASS但未套用，不能因可套用／pref仍生效就宣稱整個自動清單路徑已停。原goal／rules／本文、patch_created與security_audit日期保留，只追加本段及last_updated。未修source／patch、未改policy／pref、未build／runtime test；實際profile／package／cache／network outcome未知，後續只處理原有gate／lazy-load目標，不擴成全面翻譯禁用。
