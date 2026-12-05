---
number: 102
directory: browser
module: newtab
status: patch_created
patch_file: 102-newtab.patch
last_updated: 2026-12-05T21:50:00+08:00
patch_created: 2026-01-03
patch_updated: 2026-12-05
---

# 102-browser-newtab

## 2026-10-29 Shared RS attachment 關聯待辦

- `RemoteRenderer.sys.mjs` 的 JS／CSS records 使用 RS `attachments.download()`；134 attachment master guard 已回退；若將來重啟會影響此路徑。需在本 New Tab owner 對照既有 renderer report，核對資料缺失／fallback、錯誤與 New Tab UI 保留。
- `RemoteRenderer` 的 RS `.get()` 使用 native `loadDumpIfNewer` 預設值；134 強制 `LOAD_DUMPS` 後，較新的 packaged dump 可替換對應 local RS collection。需核對 renderer metadata／cache 契約，不把 collection 替換寫成已清除全部 New Tab 資料。
- 134 擬將 master 接入 `Utils.shouldSkipRemoteActivity`，影響 shared JS RS poll／sync 與空 DB 的 startup bundle；New Tab 的 RS consumers、local renderer 資料與返回契約需在本 todo 核對。這不控制不經該 gate 的 direct fetch 或 Rust client-local sync。
- Frecency Boost favicon 等直接 `fetch()` 和 RS attachment API 不同；不得因 134 guard 存在就宣稱這些 direct paths 已受控。維持 `audit_pending`，本 note 不宣產品驗收。

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-newtab-research-report.md`](../docs/report/2026-10-26-esr-153-102-newtab-research-report.md)

- Patch: 102-newtab.patch（已於 ESR 153 重建適配 `DiscoveryStreamFeed.sys.mjs` `fetchFromEndpoint()`，一併攔截普通 `fetch` 與 `OHTTP`）
- Prefs: 102-newtab-prefs.json（搭配 `102-browser-prefs.json` 的 `patch.browser.newtab.enabled: true`）
- **決策結果**：`patch_created`。依「切斷 New Tab 一切連網行為、只留本地行為」原則：
  1. 重建 `102-newtab.patch` 將 `patch.browser.newtab.enabled`（fallback `true`）守衛上移至 `fetchFromEndpoint()` 入口（`if (!endpoint)` 之後），同時阻斷直接 `fetch` 與 `OHTTP`（`ObliviousHTTP.getOHTTPConfig`）。
  2. 新增 `102-newtab-prefs.json` 關閉 ESR 153 所有遠端／遙測／廣告／個人化／天氣／桌布／體育／訊息／歸因 feeds，僅保留本機 New Tab UI 與歷史／書籤捷徑（`feeds.system.topsites`、`feeds.places`、`feeds.prefs`）。
  3. 關於 2026-10-29 註記的 `RemoteRenderer.sys.mjs` RS attachment（供遠端推播新分頁版面），隨 `134-remotesettings` 統一治理；本模組已從源頭關閉相關遠端 feed 入口。

## Re-audit Scope

- Compare ESR 153 startup cache, component registry, Trainhop/Nimbus addon, remote renderer, wallpaper/topics/widgets, sponsor protection, and feed callers against the existing patch.
- **140→153 pref migration note:** older Activity Stream／Discoverystream、Pocket、Spocs、layout and feed prefs were removed or reorganized; new `nova`, `selfLoading`, sponsor-protection, image-proxy, wallpaper and trainhop prefs may create coverage gaps.
- Do not assume the old New Tab disable list covers the new pref family or remote/content callers.
- Verify whether any new entrypoint bypasses the existing `DiscoveryStreamFeed` gate or related prefs.
- Record each result as `Observed`, `Inferred`, or `UNKNOWN`.
- Only after re-audit may a new patch or patch revision be proposed; existing todos and patches are retained.

## Changelog

### 2026-12-05 - Skip Nimbus trainhop readiness wait when patch.browser.newtab.enabled is true

- Updated `102-newtab.patch` (`browser/modules/AboutNewTab.sys.mjs`) to resolve `NimbusFeatures.newtabTrainhop.ready()` immediately and skip `scheduleUpdateTrainhopAddonState()` when `patch.browser.newtab.enabled` is enabled, fixing blank `about:newtab` and missing `about:preferences#home` settings when Normandy/Nimbus is disabled.
- Verified via Marionette (`customizeBtn: True`, `searchBox: True`, `topSites: True`, `feedCount: 25`, `hasAboutPrefsFeed: True`).

### 2026-12-03 - 重建 102-newtab.patch（含 OHTTP）並補齊 102-newtab-prefs.json 切斷所有遠端 feeds（結案為 patch_created）

- 依 owner「New Tab 切斷一切連網、只留本地行為」決策，重建 `102-newtab.patch` 適配 ESR 153 `DiscoveryStreamFeed.sys.mjs` `fetchFromEndpoint()`（`L432`），在 `patch.browser.newtab.enabled` 為 `true` 時直接 `return null;`，同時封死直接 `fetch` 與 `OHTTP`。
- 建立 `102-newtab-prefs.json` 關閉 ESR 153 新增與既有全部遠端／廣告／遙測／個人化／天氣／桌布／體育／訊息／歸因 feeds（保留本地 UI、歷史／書籤捷徑）。
- 原檔備份於 `.trash/102-newtab-esr153-20261203/`；驗證 `sha256` 還原一致與 `git apply --check` 通過，實際零連線行為留待 build 後 live test 驗證。

### 2026-10-14 - Re-audit required after ESR 153 New Tab changes

- Kept the existing New Tab privacy principle unchanged.
- Changed lifecycle state to `audit_pending` because upstream architecture and feature surfaces changed materially.
- Required coverage re-verification before altering `102-newtab.patch`.

### 2026-01-03 - Initial audit and patch

- Audit result: patch needed (automatic CDN fetches without user action)
- Strategy: disable centralized collection
