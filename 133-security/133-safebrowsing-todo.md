---
number: 133
directory: security
module: safebrowsing
status: prefs_only
last_updated: 2026-12-03T20:22:00+08:00
security_audit: 2026-01-03
---

# 133-security-safebrowsing

## Conclusion

- Patch: none
- Prefs: none
- Safe Browsing disabled via native prefs (three-layer defense: feature disable, network disable, telemetry disable). Native prefs shut down the action itself, not just empty URLs. No bypass paths found. No patch needed.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / actual shared owner:** This entry has no independent patch/prefs; the 12 SB values are in `102-browser/102-browser-prefs.json` (matching the template key-for-key, type, and single value), not `133-security-prefs.json`. `malware`/`phishing`/`downloads`/`downloads.remote` and `update.enabled` are `false`, and several Google4/Mozilla URLs are empty; do not treat this entry's conclusion as completion of other issues in `102-browser`.
- **Feature / network layer:** `SafeBrowsing.sys.mjs` around line 498 has a live `update.enabled` gate controlling table updates; `toolkit/components/reputationservice/ApplicationReputation.cpp:1604,1982–1986` returns early when remote/malware/download are false. `modules/libpref/init/all.js:3411–3417` still has Google5 `enabled=true` with URLs present, so do not claim all providers are disabled or all URLs cleared; the requested feature/update configuration yields no new automatic bypass in the inspected paths. The release `blockedTable` at `all.js:3441` remains `moztest-block-simple`, and related local classifiers/objects are not all removed. `GlobalCache`/`realTime`/`simulation` in Native YAML:1932+ are Nightly defaults; milestone 153.4.0 is non-Nightly per `init.configure:1113/1175`, so do not guess macros from branding or update-channel or treat them as tested artifacts.
- **Telemetry layer qualification:** `toolkit/components/url-classifier/nsUrlClassifierDBService.cpp:2326+` returns before HTTP when provider `dataSharingURL` is empty/`about:blank`; configured Google4 `sharingURL` is cleared. `uploadEnabled=false` in global 142-datareporting also has the normal collection gate in `toolkit/components/glean/src/init/upload_pref.rs:81,96`—local recording/counters must not be conflated with actual transmission; do not claim all SDKs, opt-out deletion, test overrides, or OS telemetry are closed.
- **UI and original goal:** Handbook doctrine P1/P2 requires preserving explicit user UI actions while eliminating background traffic. `getReportURL("Phish")`/`reportPhishURL` and the Help report entry remain user-triggered capabilities, not automatic bypasses; do not add URL bans to shut them down. Retain the original three-layer goal, scoping the old no-bypass conclusion to inspected automatic SB paths under the requested configuration rather than claiming all source capabilities disappeared. Do not unilaterally retire the older 8f5 telemetry-only option or claim a new profile has been delivered.
- **Conclusion / UNKNOWN:** Retained `no_patch_needed`, f78d full original body, and `security_audit:2026-01-03` (not a new 153 security audit); did not add `patch_created` since none existed originally. Only appended this section/`last_updated`, with no source/12-value/policy changes and no build or runtime tests. Profile deployment, cached state, enabled checks, and actual packets remain unverified; other URLClassifier tracking/RemoteSettings uses are independent—do not report capability presence as observed SB networking or a global network PASS.

### 2026-12-03 - ESR 153.8 Safe Browsing V5 (google5) gap todo

- **Observed gap:** `modules/libpref/init/all.js:3411-3419` adds `browser.safebrowsing.provider.google5.enabled = true` along with V5 `updateURL`, `gethashURL`, `reportURL`, `reportPhishMistakeURL`, `reportMalwareMistakeURL`, and `advisoryURL` (`https://safebrowsing.googleapis.com/v5/...`). Currently `prefs-template.js` only disables and clears `google4` and `mozilla`, not yet covering `google5.*`.
- **Related item:** `dom.webnotifications.block_if_on_safebrowsing = true` (whether notification checks trigger Safe Browsing lookups awaits verification).
- **Resolved:** Added `browser.safebrowsing.provider.google5.enabled = false` and cleared the 6 `google5` URLs in `102-browser-prefs.json`, and set `dom.webnotifications.block_if_on_safebrowsing = false` in `110-dom-prefs.json`, converging to `prefs_only`.
