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

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed:** Fixed team and parent checked user context-menu -> `ContextMenuChild`'s `img.recognizeCurrentImageText` -> existing `mCurrentRequest` image in `dom/base/nsImageLoadingContent.cpp` -> `widget/TextRecognition` pixels/IPC -> Cocoa `VNRecognizeTextRequest`. 140/153 native backend changes are only `NULL->nullptr` and header/build cleanup, with no new Gecko OCR request/model downloader added; non-macOS unsupported behavior is preserved.
- **Status conclusion:** Retained `no_patch_needed`; no unfinished source work was found for this bounded native OCR migration. Original f78d goal/rules/body and `security_audit` date are preserved, with only this section appended and `last_updated` updated. `textrecognition.mjs` clustering/clipboard are local operations, and the support link opens on explicit click; these existing features are not disabled as a result.
- **UNKNOWN / limitations:** OS Vision internal resources/models/possible OS activity, actual profile/package/runtime, and page/UI network were not verified; the original "No network" cannot be treated as global/closed-OS proof. No build/runtime tests were run, PDF or other AI OCR/new policies were not mixed in, and no source/pref changes were made.
