---
number: 110
directory: dom
module: beacon
status: superseded
last_updated: 2026-10-15T14:52:45+08:00
---

# 110-dom-beacon

## Conclusion

- Patch: none (superseded by 110-dom-sendbeacon)
- Prefs: 110-beacon-prefs.json
- Beacon/sendBeacon network blocking now handled by C++ patch in 110-dom/110-dom-sendbeacon. This module retains prefs only. See 110-dom/110-dom-sendbeacon-todo.md for the active patch.

## Changelog

### 2026-05-24 - Update cross-reference

- Updated path reference: `144-dom/144-dom-sendbeacon` → `110-dom/110-dom-sendbeacon` (collision cleanup; see handbook topology Numbering Debt)

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／routing：**保留最新cd420ffebba的May24 cross-reference本文；實際110-dom/110-dom-sendbeacon-todo.md及其patch／prefs都存在，沒有dangling owner link。此row是archival supersedes關係，不替active owner證明已套用或接受C++實作，故維持superseded，不把active工作複製回舊row。
- **Retained pref資格：**本row自己的110-beacon-prefs.json保留beacon.enabled=false，與template202單一同值一致。153 `dom/webidl/Navigator.webidl:289` 的Pref=beacon.enabled仍控制sendBeacon binding exposure；`modules/libpref/init/StaticPrefList.yaml:998+` 的true只是upstream default、mirror:always，不是project effective value。該native key不是dead pref；它與active custom patch.dom.sendbeacon.enabled=true是不同控制，不因誤認冗餘就刪除／翻值。
- **邊界／UNKNOWN：**API exposure false不等於保留JS caller並mock success的C++guard；superseded不等於activepatch已完成，也不證明其它API／網站fallback流量為零。只追加本段與last_updated，原body／Changelog／status保留；原無patch_created／security_audit日期故不新增。未改source／pref／policy、未build／runtime test，active實作與profile／package／既有realm行為由對應row另驗，不自行開啟API或作全域網路結論。
