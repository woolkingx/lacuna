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

- Patch: none（`153.8.0esr` 現存 6 項均為 WebIDL/原生入口閘控；**已移除 `153.8.0esr` 不存在之 `extensions.ui.mlmodel.hidden`**；已轉 `prefs_only`）
- Prefs: `110-dom-prefs.json`、`142-pdfjs-prefs.json`、`112-extensions-prefs.json`
- 補齊 DOM、PDF WebGPU 與擴充邊界設定：`dom.webserial.enabled=false`、`dom.disable_window_move_resize=true`、`pdfjs.enableWebGPU=false`、`extensions.postDownloadThirdPartyPrompt=false`、`extensions.getAddons.langpacks.url=""`，並與 owner 確認 `extensions.webextensions.restrictedDomains=""` 安全取捨。

## Audit

### Callchain summary
- Entry: `Serial.webidl:22` / `SerialPort.webidl:48` / `Navigator.webidl:254` (`[Pref="dom.webserial.enabled"]`)、`nsGlobalWindowOuter.cpp:4653` (`dom.disable_window_move_resize`)、`PdfJsDefaultPrefs.js:51` (`pdfjs.enableWebGPU`)、`ExtensionPolicyService.cpp:57` (`restrictedDomains`)、`AddonRepository.sys.mjs:54` (`langpacks.url`)、`AddonManager.sys.mjs:47`
- Upstream callers: Web content JS、PDF viewer、`WebExtensionPolicy`、`AddonManager`
- Downstream callees: 本機序列埠裝置、視窗幾何、WebGPU adapter、Mozilla 受保護域名限制、langpack API
- Identified background triggers: `extensions.getAddons.langpacks.url` 遠端查詢；`extensions.ui.mlmodel.hidden` 於 `153.8.0esr` 不存在（0 match，不納入）

### Decision tree result
- Network?: partial（langpack URL；其餘為硬體／視窗／擴充權限攻擊面）
- UI entry?: yes（WebSerial WebIDL 暴露、下載提示）
- Branch: P1 + P3（WebIDL `[Pref=...]` 與 C++/JSM 入口直接移除/閘控介面，無需 patch）
- Status: `prefs_only`

### Layer choice
- Selected layer: `prefs_only`（建議）
- Rationale: `dom.webserial.enabled=false` 直接於 WebIDL binding 層隱藏 `navigator.serial`；`restrictedDomains=""` 屬「允許擴充於 Mozilla 官方網域執行 vs 官方防護」取捨，待 owner 裁決。

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine audit

- Verified WebIDL bindings (`Serial.webidl:22`, `Navigator.webidl:254`), `nsGlobalWindowOuter.cpp:4653`, `ExtensionPolicyService.cpp:57`, `AddonRepository.sys.mjs:54`, `PdfJsDefaultPrefs.js:51`.
- Confirmed `extensions.ui.mlmodel.hidden` does not exist in `153.8.0esr`; recommended `prefs_only` awaiting owner confirmation.
