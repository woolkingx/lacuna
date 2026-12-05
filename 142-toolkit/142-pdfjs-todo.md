---
number: 142
directory: toolkit
module: pdfjs
status: prefs_only
patch_file: none
last_updated: 2026-12-03T02:34:01+08:00
---

# 142-toolkit-pdfjs

## 2026-10-29 AI shutdown handoff

The approved all-AI/ML shutdown includes PDF AI even when user-triggered; the prior conditional allowance below is historical. AIControls blocked/locked and `pdfjs.enableGuessAltText=false` / `pdfjs.enableAltTextModelDownload=false` are now declared in the policy/prefs artifacts. This todo owns verifying the AI path and preserving ordinary PDF viewing, editing and manual accessibility; the policy also changes `pdfjs.enableAltText`, so do not assume manual alt-text behavior without observation. Build/effective/runtime results remain unknown and status stays `audit_pending`.

## Conclusion

- **決策結果**：`prefs_only`（不使用 source patch；新增 [`142-pdfjs-prefs.json`](./142-pdfjs-prefs.json) 集中管理 PDF.js 設定）。
- **設定內容**：
  - `"pdfjs.enableGuessAltText": false` 與 `"pdfjs.enableAltTextModelDownload": false`：關閉 PDF AI alt-text 猜測與模型下載（並與 `102-browser-prefs.json`／`200-ui/distribution/policies.json` `AIControls` 鎖定及 `102-genai-hardening.patch` `ModelHub` 阻斷一致）。
  - `"pdfjs.enableScripting": false`：關閉 PDF 內嵌 JavaScript（對齊 Tor / Mullvad / LibreWolf），降低惡意 PDF 風險。
- **本機能力保留**：保留本機 PDF viewing、annotation、image、signature 與編輯功能，不關閉整個 PDF viewer／editor。

## Scope to verify later

- `PdfJsAIFeature.sys.mjs` 的 alt-text、guessing、model download 與 enable/disable flow。
- `browser.ml.enable`、`pdfjs.enableAltText`、`pdfjs.enableGuessAltText`、`pdfjs.enableAltTextModelDownload` 的實際作用範圍與 precedence。
- PDF content、metadata、OCR／alt-text input 是否會離開本機或觸發 remote service。
- model download、Remote Settings、Nimbus／region rollout、telemetry 與 error logging。
- PDF editor（annotation、signature、image、merge/split）是否完全不依賴 AI path。
- Private Browsing、portable profile、Android／Desktop 的差異。

## Decision boundary

- 一般本機 PDF editing：原則上保留。
- AI alt-text／model inference：預設不連接、不下載、不啟用，除非另有明確產品決策。
- 若 native pref 足以阻止 AI path，優先使用 pref；若存在獨立 source bypass，必須在自身 gate 加 Lacuna patch。
- 不因「PDF 有 AI 功能」而誤傷一般 PDF viewer／editor。

## Acceptance

- 能分別證明一般 PDF editing 與 PDF AI path 的 source、pref、network/model 邊界。
- AI path 的 background、user-triggered、remote download、telemetry 行為均有 `Observed / Inferred / UNKNOWN` 記錄。
- 未完成驗證前，不新增 PDF prefs、不修改 PDF patch、不刪除 upstream PDF.js source。

## Changelog

### 2026-12-03 - 結案為 prefs_only（集中管理 PDF AI 封鎖並關閉 PDF JS）

- 依 owner 決策採 `prefs_only`，建立 `142-pdfjs-prefs.json`（`pdfjs.enableGuessAltText: false`、`pdfjs.enableAltTextModelDownload: false`、`pdfjs.enableScripting: false`），不新增 source patch（`patch_file: none`）。
- PDF AI／模型下載已由 `browser.ml.enable=false`、`policies.json`（`AIControls`）與 `102-genai-hardening.patch`（`ModelHub`）多層封鎖；一般本機 PDF 檢視與編輯功能保留不變。
- 原檔備份於 `.trash/142-pdfjs-esr153-20261203/`；實際 AI 封鎖、停用 PDF JS 與本機編輯保留留待 build 後 live test 驗證。

### 2026-10-14 - Established PDF/AI separation principle

- Recorded that local PDF functionality is retained while PDF-to-AI connection, model download, and AI inference require separate hardening audit.
- Deferred implementation until PDF AI paths and independent source gates are verified.
