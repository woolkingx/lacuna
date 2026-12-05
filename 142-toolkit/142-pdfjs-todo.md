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

- **Decision**: `prefs_only` (no source patch used; added [`142-pdfjs-prefs.json`](./142-pdfjs-prefs.json) to centrally manage PDF.js prefs).
- **Pref settings**:
  - `"pdfjs.enableGuessAltText": false` and `"pdfjs.enableAltTextModelDownload": false`: Disable PDF AI alt-text guessing and model download (consistent with `102-browser-prefs.json` / `200-ui/distribution/policies.json` `AIControls` lock and `102-genai-hardening.patch` `ModelHub` block).
  - `"pdfjs.enableScripting": false`: Disable embedded PDF JavaScript (aligned with Tor / Mullvad / LibreWolf) to reduce malicious PDF risk.
- **Local capabilities retained**: Retain local PDF viewing, annotation, image, signature, and editing features; do not disable the entire PDF viewer/editor.

## Scope to verify later

- `PdfJsAIFeature.sys.mjs` alt-text, guessing, model download, and enable/disable flow.
- Effective scope and precedence of `browser.ml.enable`, `pdfjs.enableAltText`, `pdfjs.enableGuessAltText`, and `pdfjs.enableAltTextModelDownload`.
- Whether PDF content, metadata, or OCR/alt-text input leaves the local machine or triggers a remote service.
- Model download, Remote Settings, Nimbus/region rollout, telemetry, and error logging.
- Whether the PDF editor (annotation, signature, image, merge/split) is completely independent of the AI path.
- Differences across Private Browsing, portable profile, and Android/Desktop.

## Decision boundary

- General local PDF editing: retain in principle.
- AI alt-text / model inference: do not connect, download, or enable by default unless there is another explicit product decision.
- Prefer native prefs if they suffice to block the AI path; if an independent source bypass exists, add a Lacuna patch at its own gate.
- Do not break the general PDF viewer/editor simply because "PDF has AI features".

## Acceptance

- Able to prove the source, pref, and network/model boundaries separately for general PDF editing and the PDF AI path.
- `Observed / Inferred / UNKNOWN` records exist for background, user-triggered, remote download, and telemetry behavior of the AI path.
- Before verification is complete, do not add new PDF prefs, modify PDF patches, or delete upstream PDF.js source.

## Changelog

### 2026-12-03 - Closed as prefs_only (centralized PDF AI blocking and disabled PDF JS)

- Per owner decision, adopted `prefs_only`, created `142-pdfjs-prefs.json` (`pdfjs.enableGuessAltText: false`, `pdfjs.enableAltTextModelDownload: false`, `pdfjs.enableScripting: false`), with no source patch added (`patch_file: none`).
- PDF AI / model download is blocked across multiple layers by `browser.ml.enable=false`, `policies.json` (`AIControls`), and `102-genai-hardening.patch` (`ModelHub`); general local PDF viewing and editing features remain unchanged.
- Original files backed up in `.trash/142-pdfjs-esr153-20261203/`; actual AI blocking, disabled PDF JS, and preserved local editing are deferred to post-build live test verification.

### 2026-10-14 - Established PDF/AI separation principle

- Recorded that local PDF functionality is retained while PDF-to-AI connection, model download, and AI inference require separate hardening audit.
- Deferred implementation until PDF AI paths and independent source gates are verified.
