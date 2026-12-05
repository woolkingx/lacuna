---
number: 102
directory: browser
module: textrecognition
status: no_patch_needed
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-03
---

# 102-browser-textrecognition

## Conclusion

Research report: [`2026-10-29-esr-153-102-browser-textrecognition-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-textrecognition-research-report.md)

- Patch: none
- Prefs: none
- Text recognition (OCR) runs locally via OS APIs. No network activity. No patch needed.

### 2026-10-29 - Parent research integration

- Parent integrated three completed bounded reviews into [`2026-10-29-esr-153-102-browser-textrecognition-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-textrecognition-research-report.md).
- Retained `no_patch_needed`; the user-triggered native/platform OCR path has no browser-owned HTTP, upload, or model-download sink in the reviewed evidence.
- Preserved the context-menu/manual flow and bounded the conclusion to this feature, excluding original page/image loading, OS Vision internals, browser AI/PDF OCR, and global networking.
- Retained UNKNOWNs for OS/platform resources, downstream telemetry/data lifetime, non-macOS inventory, effective package/profile/runtime behavior, and runtime network activity.
- No build, runtime, or network acceptance is claimed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**固定team與parent核對user context-menu → ContextMenuChild的img.recognizeCurrentImageText → `dom/base/nsImageLoadingContent.cpp` 已有mCurrentRequest image → widget/TextRecognition的pixels／IPC → Cocoa VNRecognizeTextRequest。140／153 native backend僅NULL→nullptr與header／build cleanup，未新增Gecko OCR request／model downloader；非macOS unsupported行為保留。
- **狀態結論：**保留 `no_patch_needed`，未發現本有界native OCR migration的未完source工作。原f78d goal／rules／本文及security_audit日期保留，只追加本段與更新last_updated。textrecognition.mjs的clustering／clipboard是本地操作，support link在明確click時開啟；這些既有功能不因此被停用。
- **UNKNOWN／限制：**OS Vision內部資源／model／可能的OS活動、實際profile／package／runtime及page／UI network未驗證，不能把原No network當成全域／closed-OS證明。未build／runtime test，沒有混入PDF或其他AI OCR／新增policy，未改source／pref。
