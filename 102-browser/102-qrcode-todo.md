---
number: 102
directory: browser
module: qrcode
status: prefs_only
patch_file: none
last_updated: 2026-12-03T00:48:42+08:00
---

# 102-browser-qrcode

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-qrcode-research-report.md`](../docs/report/2026-10-26-esr-153-102-qrcode-research-report.md)

- **Decision**: `prefs_only` (no source patch; added [`102-qrcode-prefs.json`](./102-qrcode-prefs.json) to disable desktop QR Code and share entrypoints).
- **Disabled items**:
  - `"browser.shareqrcode.enabled": false`: Removes the QR Code item from all share menus (File menu, Tab context menu, macOS URL bar, Toolbar share button).
  - `"browser.toolbars.share-button.enabled": false`: Disables the share button in the toolbar and customization panel (since this path bypasses the `browser.menu.share_url.allow` check).
  - `"browser.menu.share_url.allow": false`: Disables the File menu / Tab context menu share submenu, aligning with the Tor / Mullvad stance.
- **Rationale**: Although `QRCodeWorker` generates PNGs locally (no remote QR API), a portable desktop browser does not need mobile scan-to-share functionality, and disabling it avoids retaining extra share entrypoints and the `qrcode.opened` interaction counting path; `142-toolkit` already disables telemetry / Glean uploads globally.

## Initial Reference-Project Research

- **Observed ESR 153:** `browser.shareqrcode.enabled=true` and `browser.shareqrcode.embed_logo=true`; `QRCodeGenerator`, worker, dialog, share-menu tests, PNG output/save tests, and URL-sharing entrypoints are present in the source tree.
- **Observed local-generation path:** the QR generator/worker produces QR data locally. This does not by itself prove that URL contents are safe to expose, that all entrypoints are user-initiated, or that runtime telemetry/clipboard/OS-share paths are absent.
- **Observed references:** LibreWolf, Mullvad, and Konform pinned artifacts do not show the newer desktop page-URL QR-sharing implementation or a QR-specific disable pref. Their pinned trees retain other QR uses such as FxA pairing, mobile-download promotion, or generic QR infrastructure.
- **Observed Mullvad/Camoufox/Konform policy:** ordinary URL sharing is separately gated or disabled in relevant profiles (`browser.menu.share_url.allow`); this is not evidence of a QR-specific gate.
- **Observed telemetry evidence:** the inspected QR generator/worker/dialog paths showed no QR-specific telemetry or clipboard handler. Reference projects commonly disable telemetry globally, but that does not prove every runtime path is non-recording.
- **Observed arkenfox:** no permitted pinned artifact was available; policy is `UNKNOWN`.
- **Inferred:** reference projects provide no direct QR policy to import. The relevant decision remains whether Lacuna should retain a user-triggered local encoder while controlling sensitive URL exposure and share/copy/save paths.
- **UNKNOWN:** complete ESR 153 entrypoint coverage, query/fragment/token handling, URL redaction or warning behavior, preload/hover/background generation, platform share implementation, private browsing behavior, error logging, and final binary/runtime telemetry.
- **Initial direction (not final decision):** retain upstream source while completing the bounded source-flow audit; do not add a pref or source patch based only on local QR generation or reference-project absence.

## Questions to verify

1. **Complete entrypoints**: Have all context menu, page action, share menu, keyboard, and platform-specific entrypoints been inventoried?
2. **URL content**: Does it encode the full URL, fragment, query, tracking parameters, account/token, or internal hostnames? Is there any redaction or warning?
3. **Data flow**: Complete path of the URL from caller to `QRCodeGenerator`, worker, dialog, and data URI; are there any HTTP, fetch, remote image, service, or external library requests?
4. **User actions**: Are generation, display, copy, save, and share steps all triggered by explicit user actions? Is there any preload, startup, hover, or background generation?
5. **Leakage surface**: Can the QR dialog, screen, clipboard, saved PNG, or telemetry/Glean retain the URL or data sufficient to reconstruct the URL?
6. **Permissions & platforms**: Do copy/save, file picker, OS share, and Windows/macOS/Linux/Android behaviors differ?
7. **Errors & lifecycle**: Can worker timeout, dialog close, URL change, private browsing, sensitive pages, or error logging expose URLs?
8. **Reference projects**: Check project by project whether arkenfox, LibreWolf, Konform, Camoufox, Mullvad, and Tor keep, disable, remove, or omit QR configuration; a non-match does not prove absence across the entire project.
9. **Lacuna coverage**: Verify whether existing generic sharing, telemetry, clipboard, or URL privacy patches affect QR.

## Evidence format

Record for each question:

`Layer | Claim | Exact path/symbol or URL | Evidence type | Status | Limitation`

Use `Observed`, `Inferred`, and `UNKNOWN`; source presence, local generation, runtime behavior, network absence, and telemetry absence must be evaluated separately.

## Decision options

- `no_patch_needed`: Confirmed all paths are user-initiated local generation with no disallowed data flow or background behavior.
- `prefs_only`: Explicit and sufficient native gates exist to disable QR without a source patch.
- `patch_created`: Independent entrypoints or data exposure paths exist, requiring a Lacuna patch at the source gate.
- `defer`: Insufficient evidence; retain `audit_pending` without guessing.

## Acceptance

- Complete bounded audit of QR source, entrypoints, data flow, telemetry, copy/save, platforms, and reference projects.
- Explicitly answer whether QR generation is local, whether QR content may contain sensitive URLs, and whether post-scan network behavior falls within Firefox scope.
- Do not add prefs, modify patches, or delete upstream source before completing the analysis.

## Changelog

### 2026-12-03 - Decided on prefs_only to disable QR Code and desktop share entrypoints

- Per owner decision, adopted `prefs_only` and created `102-qrcode-prefs.json` (`browser.shareqrcode.enabled: false`, `browser.toolbars.share-button.enabled: false`, `browser.menu.share_url.allow: false`) with no source patch (`patch_file: none`).
- Combining `2026-10-26-esr-153-102-qrcode-research-report.md` with ESR 153 `SharingUtils.sys.mjs` / `firefox.js` evidence, confirmed that `browser.menu.share_url.allow=false` alone does not disable the toolbar button entrypoint, so all three prefs are disabled together.
- Original file backed up in `.trash/102-qrcode-esr153-20261203/`; UI entrypoint removal and button hiding remain to be verified by post-build live testing.

### 2026-10-14 - QR Code feature requires detailed audit

- Added a dedicated todo because QR URL sharing may expose sensitive URL contents even when generation is local.
- Deferred any keep/disable/patch decision until the bounded source and reference-project audit is complete.

### 2026-10-15 - Added initial reference-project research

- Confirmed the ESR 153 QR source and local generator are distinct from older reference-project pins.
- Recorded that no inspected reference project provides a direct QR URL-sharing policy to import.
- Kept `audit_pending`; detailed entrypoint, sensitive-URL, telemetry, clipboard, save/share, platform, and runtime analysis remains outstanding.
