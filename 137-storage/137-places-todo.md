---
number: 137
directory: storage
module: places
status: no_patch_needed
last_updated: 2026-10-15T17:15:56+08:00
security_audit: 2026-01-03
---

# 137-storage-places

## Conclusion

- Patch: none
- Prefs: none
- Places is a local SQLite database. All network behavior is user-triggered (speculative connect on click, favicon on page load, sync on explicit login). `browser.places.speculativeConnect.enabled = false` covers the one configurable case. Taskbar favicon and sync handled by other modules. No patch needed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／Local與pref對應：**toolkit/components/places/Database.h:19–21仍為places.sqlite／favicons.sqlite；History.sys.mjs:137–164的fetch走promiseDBConnection，不是HTTP fetch。own無prefs／patch，既有browser JSON／template的browser.places.speculativeConnect.enabled=false實際override firefox.js:1542 native true，不混成native default亦false。
- **Live gate／入口：**browser/components/places/PlacesUIUtils.sys.mjs:1657–1678在false時先return，早於Services.io.speculativeConnect；其url.startsWith('http')是literal prefix檢查，不冒稱嚴格scheme validation。1688–1697的mousedown helper由browser/components/places/content/browserPlacesViews.js:1857/2224/2488使用；fixed140有相同gate形狀。實讀相關153 sources HEAD一致，本列未建立自主startup request繞過此false gate的具體證據。
- **Favicon／startup界線：**PlacesUIUtils.sys.mjs:1702+使用cached-favicon／default；PageIconProtocolHandler.cpp:123+ default channel來源nsIFaviconService.idl:197 chrome://global/skin/icons/defaultFavicon.svg。RemoteStream／remote channel可指IPC，不能當internet request；local cache／recording或metric不能直接視為上傳。startup packaged chrome/file bookmark restore及data-URI favicon處理已在102-bookmarks有界檢查，未宣稱所有caller-supplied URL I/O一律local。
- **保留原Goal／分工：**原文Taskbar與Sync已明確交其他modules；authenticated Sync可在startup／idle／wake／定時背景持續，explicit login不等於每個packet都只發生於login一次。這個capability不是本列owned Places gap或實際traffic證明；134-sync／identity仍有其coverage pending，不因旁列pending就一概降級，也不替其宣稱全停。P1/P2保留explicit頁面／書籤UI及manual behavior，不新增全網路封鎖策略。
- **狀態／UNKNOWN：**固定三人與parent核對後保留有界no_patch_needed，原Goal／f78d全文／security_audit:2026-01-03不變；只更新last_updated並追加本段。未改source／prefs／patch／sibling、未build或runtime tests；實際profile／恢復context／OS／全系統network結果UNKNOWN，不聲稱所有favicon／Sync／page activity無網路或完整產品驗收。
