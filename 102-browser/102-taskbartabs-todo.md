---
number: 102
directory: browser
module: taskbartabs
status: no_patch_needed
patch_file: none
last_updated: 2026-12-03T01:12:13+08:00
---

# 102-browser-taskbartabs

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-taskbartabs-research-report.md`](../docs/report/2026-10-26-esr-153-102-taskbartabs-research-report.md)

- Patch: none（原 `102-taskbartabs.patch` 已退休移入 `.trash/102-taskbartabs-esr153-20261203/`）
- Prefs: none（註：`102-browser-prefs.json` 內遺留的 `patch.browser.taskbar.previews.favicon.network` 將於審計 `102-browser` 時一併清理）
- **決策結果**：`no_patch_needed`。ESR 153 原生 `nsCachedFaviconProtocolHandler.cpp` 已只從本機 Places SQLite DB 讀取快取圖示、失敗則退回本地 `chrome://` 預設圖示，不會另外發起 HTTP 網路請求，且 `tabbrowser` 入口僅接受本地／可信 scheme。原 `102-taskbartabs.patch` 呼叫已移除的 `getFaviconDataForPage`（D1）且錯傳 icon URI（D2），反而會破壞本機快取圖示顯示；移除後即可恢復正常的開站快取與零額外連網原則。

## Changelog

### 2026-12-03 - 決策改採 no_patch_needed（退休失效 patch，恢復原生本機快取）

- 依 owner 決策採 `no_patch_needed`：確認原生 `nsCachedFaviconProtocolHandler`（ESR 153）已只讀本機 Places DB／本地 `defaultFavicon` 而不補發網路請求；原 `102-taskbartabs.patch` 因呼叫已移除的 `getFaviconDataForPage`（D1）與 icon/page key 錯位（D2）導致快取退化成預設圖示。
- 已將 `firefox-esr-153.x/browser/modules/WindowsPreviewPerTab.sys.mjs` 透過 `git apply -R` 還原為乾淨上游狀態，並將原 `102-taskbartabs.patch` 與原 todo 備份移入 `.trash/102-taskbartabs-esr153-20261203/`。
- `102-browser-prefs.json` 中既有的 `patch.browser.taskbar.previews.favicon.network` 留待 `102-browser` 模組審計時同步移除；Windows taskbar preview 快取命中留待 build 後 live test 驗證。

### 2026-01-03 - Initial audit and patch

- Strategy: cache self-contained (no network fetch for favicons)

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**已恢復最後140 todo本文（f78d）。目前153 patch存在且已套用，source／patch byte equality、forward scoped HEAD index apply-check、edited-source reverse check與diff check PASS。原 Prefs:none 保留為歷史；實際102-browser-prefs.json／generated template有同一boolean true。現blockNetwork=true符合7eb7dbf保護開啟決策；舊140 patch卻以true=allowNetwork解讀，不能宣稱兩版所有effective行為一致。
- **未完成cache API契約：**`browser/modules/WindowsPreviewPerTab.sys.mjs` 的 convertFaviconToDataURI 仍呼叫 getFaviconDataForPage；fixed140與153 `toolkit/components/places/nsIFaviconService.idl` 都沒有這個callback API，而是Promise getFaviconForPage。`PlacesUtils.sys.mjs` 直接綁定該service，未提供舊名alias。故此cache分支會由catch回傳null／default favicon，不能作為cache-hit功能完成的證據；這是繼承的不相容，不是153才移除API。
- **Key／範圍：**updateFavicon先以getFaviconLinkForIcon包裝aIconURL；nsFaviconService.cpp實際把ICON spec加上cached-favicon前綴。strip前綴不保證得到getFaviconForPage要求的PAGE URI，不能只盲改method名稱。local／data圖示路徑仍可工作，不是所有圖示都證實壞掉，也沒有觀測到network request。
- **狀態結論／UNKNOWN：**固定team與parent改 `patch_created` → `audit_pending`，保留原goal／rules／本文及patch_created日期；剩餘是合法cache取值／callback-data契約與cache-hit自包含功能驗證。本輪未修source／patch、不新增pref／全域favicon policy。Windows build／runtime callback／decoding／profile／network outcome未知，機械checks不足以宣稱UI／privacy outcome通過。
