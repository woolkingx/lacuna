---
number: 110
directory: dom
module: webserial
status: prefs_only
patch_file: none
last_updated: 2026-12-03T04:46:30+08:00
---

# 110-dom-webserial

## Conclusion

- Patch: none (all 6 existing items in `153.8.0esr` are WebIDL/native entry gates; **removed `extensions.ui.mlmodel.hidden` which does not exist in `153.8.0esr`**; transitioned to `prefs_only`)
- Prefs: `110-dom-prefs.json`, `142-pdfjs-prefs.json`, `112-extensions-prefs.json`
- Completed DOM, PDF WebGPU, and extension boundary settings: `dom.webserial.enabled=false`, `dom.disable_window_move_resize=true`, `pdfjs.enableWebGPU=false`, `extensions.postDownloadThirdPartyPrompt=false`, `extensions.getAddons.langpacks.url=""`, and confirmed the security trade-off of `extensions.webextensions.restrictedDomains=""` with owner.

## Audit

### Callchain summary
- Entry: `Serial.webidl:22` / `SerialPort.webidl:48` / `Navigator.webidl:254` (`[Pref="dom.webserial.enabled"]`), `nsGlobalWindowOuter.cpp:4653` (`dom.disable_window_move_resize`), `PdfJsDefaultPrefs.js:51` (`pdfjs.enableWebGPU`), `ExtensionPolicyService.cpp:57` (`restrictedDomains`), `AddonRepository.sys.mjs:54` (`langpacks.url`), `AddonManager.sys.mjs:47`
- Upstream callers: Web content JS, PDF viewer, `WebExtensionPolicy`, `AddonManager`
- Downstream callees: Local serial port devices, window geometry, WebGPU adapter, Mozilla restricted domain enforcement, langpack API
- Identified background triggers: `extensions.getAddons.langpacks.url` remote query; `extensions.ui.mlmodel.hidden` does not exist in `153.8.0esr` (0 matches, excluded)

### Decision tree result
- Network?: partial (langpack URL; remaining items are hardware / window / extension permission attack surfaces)
- UI entry?: yes (WebSerial WebIDL exposure, download prompt)
- Branch: P1 + P3 (WebIDL `[Pref=...]` and C++/JSM entry points directly remove/gate the interface; no patch needed)
- Status: `prefs_only`

### Layer choice
- Selected layer: `prefs_only` (recommended)
- Rationale: `dom.webserial.enabled=false` hides `navigator.serial` directly at the WebIDL binding layer; `restrictedDomains=""` involves a trade-off between allowing extensions on Mozilla domains vs. official domain protection, pending owner decision.

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine audit

- Verified WebIDL bindings (`Serial.webidl:22`, `Navigator.webidl:254`), `nsGlobalWindowOuter.cpp:4653`, `ExtensionPolicyService.cpp:57`, `AddonRepository.sys.mjs:54`, `PdfJsDefaultPrefs.js:51`.
- Confirmed `extensions.ui.mlmodel.hidden` does not exist in `153.8.0esr`; recommended `prefs_only` awaiting owner confirmation.
