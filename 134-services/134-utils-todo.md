---
number: 134
directory: services
module: utils
status: patch_created
patch_file: 134-utils.patch
last_updated: 2026-12-03T02:39:53+08:00
patch_created: 2026-01-18
patch_updated: 2026-12-03
---

# 134-services-utils

## Conclusion

- Patch: 134-utils.patch
- Prefs: via `patch.services.settings.enabled` in 134-services-prefs.json
- Core RemoteSettings interception. `SERVER_URL` returns `"https://%.invalid"` when disabled (immediate DNS failure). `LOAD_DUMPS` returns true unconditionally. `SearchUtils.ENGINES_URLS` prod URLs blocked. Three files: Utils.sys.mjs, SearchUtils.sys.mjs. Previously named 134-services-settings-utils.

## Changelog

### 2026-12-03 - 補齊 RustSharedRemoteSettingsService 守衛並結案為 patch_created

- 依 owner 決策補全 `134-utils.patch`：除 `services/settings/Utils.sys.mjs`（`SERVER_URL` → `"https://%.invalid"`、`shouldSkipRemoteActivity` → `true`、`LOAD_DUMPS` → `true`）外，於 `toolkit/modules/RustSharedRemoteSettingsService.sys.mjs` 補上兩處防線：
  1. `sync()` 在 `Utils.shouldSkipRemoteActivity` 為 `true` 時直接 `return`，避免從 JS 觸發 Rust shared `sync()`。
  2. `#makeServer(url)` 在 `patch.services.settings.enabled` 為 `true` 且非測試 dummy URL 時直接傳入 `RemoteSettingsServer.Custom({ url })`（即 `"https://%.invalid"`），防止回傳 `null` 導致 Rust `RemoteSettingsService::new` 退回 production URL。
- 與 `134-services-fallback-todo.md`、`134-services-todo.md`、`134-remotesettings-todo.md` 同步結案；原檔備份於 `.trash/134-rs-esr153-20261203/`。
- 驗證 `sha256` 還原一致與 combined `git apply --check` 通過；實際零 RS 流量與 local dump 運作留待 build 後 live test 驗證。

### 2026-03-12 - Konform integration + SearchUtils coverage

- SERVER_URL changed from `""` to `"https://%.invalid"` (Konform pattern)
- Added SearchUtils.sys.mjs ENGINES_URLS pref guard

### 2026-01-18 - Initial creation

- SERVER_URL + LOAD_DUMPS interception in Utils.sys.mjs

### 2026-10-29 - 153 JS Utils source 已還原／artifact 待整合

- 依本批整合順序，`services/settings/Utils.sys.mjs` 已從臨時 source diff 還原至本批開始前 bytes；`cmp` 與 scoped git status 確認一致。`134-utils.patch` 保留由該 source diff 產生的三個 hunk，並與 fallback patch 一起通過 `git apply --check`；此為靜態適用性，不是實際 apply 或產品驗收。
- 對 patch repository 的 `git diff --check -- 134-services/134-utils.patch` 會將 unified-diff 中新增的空 context 行視為 trailing whitespace；保留此合法 patch 格式而不修改 source 等價內容。此前 source scoped `git diff --check` 及目前 combined `git apply --check` 通過，不能把 patch-container diff check 描述成 PASS。
- 下方關於 guard 在未提交 source 的描述是還原前診斷歷程；現行 source 不含該 guard。Rust production fallback、舊 SearchUtils effect、manual／inflight、attachment master 與安全資料契約仍未閉合；維持 `audit_pending`。還原前的 source／artifact 快照在 `.trash/rs134-pre-source-restore-20261029-2y5rC8Tk/`。

### 2026-10-29 - 153 JS Utils artifact 診斷中

- 依目前 153 `services/settings/Utils.sys.mjs` 的實際 scoped diff 重建 `134-utils.patch`，包含既有 master 的 `SERVER_URL`、153 native `shouldSkipRemoteActivity` 與 master／fallback 的 `LOAD_DUMPS` 三個 hunk；patch 與 source diff byte-identical，source syntax／whitespace 診斷通過。source 仍為未提交變更，尚未做 live diagnostic、完整 apply、build 或產品驗收。
- 舊 artifact 的 `SearchUtils.ENGINES_URLS` hunk 因該表在 153 不存在而不出現在新 source diff；其 production/stage URL 與反向 polarity 不是逐 byte equivalent。153 search-config-v2／overrides 的 shared JS RS sync 映射與 142 owner 的 DDG／metadata／callback 待辦已記入 `142-toolkit-search-todo.md`；不宣舊 search 目標全部完成。舊 artifact 保留於 `.trash/rs134-batch-20261029-ZP2B41bj/artifacts/134-utils.patch` 及原 Git history。
- Rust service 的 production fallback、其他 direct fetch、在途工作、manual UI、local collection 替換與 attachment master／Translations 資料保護仍未閉合；維持 `audit_pending`，不得因 JS artifact 或 syntax 診斷宣整體無網路。

### 2026-10-29 - 153 JS shared skip gate 診斷中

- 153 `Utils.shouldSkipRemoteActivity` 已在未提交 source 接入既有 `patch.services.settings.enabled`：true／missing 回 true，false 保留 native test／enterprise 判斷。已讀 source 中的 startup bundle、`pollChanges()` 與 `RemoteSettingsClient.sync()` 會讀這個 gate；Rust Suggest 初始化亦讀它。該變更不取消已在途工作，也不控制未讀這個 gate 的 Rust client-local sync 或 direct fetch。
- 140 `SearchUtils.ENGINES_URLS` 已不在 153；search-config-v2／overrides 走 153 RS client，此映射已記入 `142-toolkit-search-todo.md`。舊 production／stage URL 表及其反向 polarity 不冒稱 byte-equivalent；原 DDG／metadata／callbacks 效果仍由 142 原 todo 處理。
- source syntax／whitespace 診斷通過；`134-utils.patch` 尚待依完整 scoped source 產生，JS shared gate review、manual live、Rust／inflight 與產品驗收尚未完成。維持 `audit_pending`。

### 2026-10-29 - SERVER_URL source 診斷中

- 153 `services/settings/Utils.sys.mjs` 已按 140 artifact 移植既有 `patch.services.settings.enabled` server guard：true／missing 回 `https://%.invalid`，false 繼續 153 native allowlist／server 選擇。source scoped syntax／whitespace 診斷通過，改動前 `LOAD_DUMPS` checkpoint 備份於 `.trash/rs134-server-guard-20261029-p4f3w28J/`。
- 這是 getter 的 source 行為，不證明 JS 已停止所有 network；153 Rust RS constructor 可對無效 custom URL 回退 production。`Utils.shouldSkipRemoteActivity` 的 master coverage、歷史 SearchUtils effect 映射與完整 canonical artifact 仍未完成；與 Rust 相關待辦見 `134-remotesettings-todo.md`。本項維持 `audit_pending`，不宣整體防護或產品驗收。

### 2026-10-29 - LOAD_DUMPS source 診斷中

- 在 153 `services/settings/Utils.sys.mjs` 對照 140 artifact 移植 `LOAD_DUMPS` guard：master 或 fallback pref 為 true／missing 時回 true，兩者皆 false 時保留 native allowlist／test 判斷。source 有未提交 diff；`node --check` 與 scoped whitespace 診斷通過，尚未完成 live 或產品驗收。
- **資料契約：**getter 本身不刪資料，但開啟 dump 會影響 `RemoteSettingsClient.get()`；當 local collection timestamp 較舊時，native import 可用 packaged dump 替換現有 RS collection 資料。不得稱所有 local data 內容完全不變；需區分此原生資料遷移與使用者檔案，並按 shared owners 核對回復及安全資料影響。
- `SERVER_URL`／shared skip guard、Rust production fallback、SearchUtils 原效果映射和完整 153 `134-utils.patch` 仍未完成；為避免把 partial diff 當完整 artifact，本批尚未覆寫該 patch。source 前狀態備份於 `.trash/rs134-batch-20261029-ZP2B41bj/source/Utils.sys.mjs`；獨立 review 已請求，維持 `audit_pending`。

### 2026-10-29 - 153 shared RS 批次待處理

- 保留 140 的 master `SERVER_URL`／`LOAD_DUMPS` 效果及 `true=防護`，按 153 的 server allowlist 與 array API 重新映射；不因舊 SearchUtils `ENGINES_URLS` 移除而宣 search-config 目標消失，與 `142-toolkit-search` 的原 todo 分開處理。
- 153 的 JS `pollChanges()`、`pullStartupBundle()`、`RemoteSettingsClient.sync()` 已共用 `Utils.shouldSkipRemoteActivity`；本批待核查以既有 master 攔這些入口，保留 false 時 native 路徑及既有 local dump／錯誤契約。Rust shared service 對 invalid custom URL 可回退 production，不能以本項 JS guard 宣 Rust 完成；相關依賴見 `134-remotesettings-todo.md`。
- 此段記錄使用者授權的待辦，不代表 source／patch 已修改或驗收；維持 `audit_pending`。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／完整三效果不裁切：**current artifact實際兩個files（Utils、SearchUtils）、三effects；原Three files文字／完整Goal／Changelog保留。SERVER_URL於custom master=true回invalid字串；LOAD_DUMPS於master或fallback=true回true，其餘Native fallthrough，而非current artifact全模式unconditional。保留原unconditional效果意圖與可切換模式，照實揭示此差異，不將native production default true偷換成完整Goal驗收。
- **Source未整合：**153 Utils.sys.mjs與SearchUtils.sys.mjs均HEAD一致，無三個authored hooks；整份patch forward／reverse check均1，不能維持代表exists-and-applied的patch_created，改audit_pending。舊allowServerURLOverride／singular REMOTE_SETTINGS_SERVER_URL API已改allowServerURL／array；正常RELEASE_OR_BETA亦忽略非allowlisted invalid native override，故只配server pref不能代替custom interception。fixed140 upstream仍舊API且無custom hook，不混成已patched working140或宣稱153新移除。
- **Search effect／模式的精確事實：**authored ENGINES_URLS邏輯blocked=!master，故master=false才擋prod-main／prod-preview、master=true仍回production URLs；stage兩個URL不變。7eb歷史既定true=protection-on與此legacy implementation未對齊，屬既有project實作，不是新的product choice；本輪不翻pref、不修code，也不把不一致永久背書成正確。153舊table已無，但SearchEngineSelector:45–47仍透過RS讀search-config-v2／overrides-v2，330+config get／local重試、411+override失敗可回empty。search-config防護Goal仍保留並待完整映射，不能因名稱消失就retire或自增stage封鎖政策。
- **Return／failure與範圍：**SERVER_URL getter只是return字串，未在getter執行DNS；原immediate DNS failure不能當已觀測結果，consumer failure stage亦未runtime驗收。LOAD_DUMPS=true不保證各collection／attachment一定有packaged data或無network，仍需和fallback／caller contract一起驗證。所有authored effects與modes保留；不憑空加JS-only pref的StaticPrefList／103依賴，未選新offline／security例外策略。
- **UNKNOWN／metadata：**保留f78d全部body、true值、patch_file、patch_created:2026-01-18與原歷史；原無security_audit，不借旁列日期。只改status／last_updated及本段，未改source／patch／prefs／template／sibling、未build或runtime test；實際profile／traffic／search usability／local dump coverage UNKNOWN，不宣稱已完全network-free。
