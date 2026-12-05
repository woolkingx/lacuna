---
number: 133
directory: security
module: security
status: prefs_only
last_updated: 2026-12-03T02:44:54+08:00
---

# 133-security

## 2026-10-29 Shared RS attachment related todo

- Intermediates in `RemoteSecuritySettings.sys.mjs` use `cacheAll()`/`download()`, and CRLite uses `downloadAsBytes()`; the two entry guards on the 134 attachment master were rolled back due to data-protection risks; if re-enabled in the future, they may alter data retrieval and error handling. Verify local data, cache cleanup, errors, and freshness for OneCRL, intermediates, and CRLite under this security owner; do not assume fallback or existing data will suffice.
- 134 proposes wiring the master into `Utils.shouldSkipRemoteActivity`: when the JS poll returns early, its successful `changes-poll-end` notification is not reached, so that poll-end handling for intermediates/CRLite and sync updates for OneCRL cannot be assumed to run. Verify existing data, freshness, and other triggers; do not add security exceptions unilaterally.
- Retain existing intermediates/CRLite/OCSP prefs and security data; this note does not authorize new exceptions, pref changes, or data cleanup. Source changes and 134 artifacts are recorded in `134-services/134-services-todo.md`; this item remains `audit_pending` and is not yet verified.

## Conclusion

- Patch: none
- Prefs: 133-security-prefs.json
- TLS/SSL hardening prefs from Betterfox Securefox.js: disable 0-RTT (replay attack prevention), flag unsafe TLS negotiation as broken, disable CSP violation reporting (privacy).
- **Product decision (2026-10-14):** Fully disable website-directed Reporting data processing and background delivery. This includes Reporting API, Reporting Header endpoint registration, and CSP violation reporting.
- Target prefs for verification／implementation: `dom.reporting.enabled=false`, `dom.reporting.header.enabled=false`, and `security.csp.reporting.enabled=false`.
- Reporting is treated as a privacy and background-traffic surface: a website must not cause Firefox to queue or POST diagnostic／violation data without explicit user action.
- No source patch is assumed yet; if any reporting path bypasses the prefs, patch the reporting path's own gate.

## Reporting Re-audit

- Verify `ReportingHeader` endpoint parsing／storage is blocked.
- Verify `ReportDeliver` enqueue／idle scheduling／POST delivery is blocked.
- Verify legacy CSP violation reporting is separately blocked.
- Distinguish website Reporting API from Firefox telemetry／crash reporting／datareporting; do not use one pref as a global telemetry switch.
- **140→153 pref migration note:** review the expanded tracking-protection category／annotation／anti-fraud／Remote Settings pref family and removed legacy entries; old broad tracking prefs may not cover every new consumer or category.
- Confirm effective pref precedence in the portable profile and check for independent source bypasses.

## Reference project evidence

- **Mullvad／Tor**: pinned profiles disable `dom.reporting.enabled` and `dom.reporting.header.enabled`; CSP reporting remains an independent surface.
- **Konform／Camoufox**: pinned artifacts show Reporting API／Header default-off coverage, but no evidence of a complete source-removal strategy; legacy CSP reporting remains separate.
- **LibreWolf**: explicitly disables CSP violation reporting, while the pinned artifact does not establish the same complete API／Header shutdown.
- **arkenfox**: no valid pinned reporting artifact was available in this audit; status remains `UNKNOWN`.
- Reference settings are evidence for comparison, not automatic Lacuna authorization.

## Changelog

### 2026-12-03 - Cleared 134-services dependency and closed as prefs_only

- `134-services` completed `134-utils.patch` (`LOAD_DUMPS=true`/`shouldSkipRemoteActivity=true`) and `134-services-fallback.patch` (blocking remote attachment downloads while preserving local cache/dump fallback), clearing the Shared RS attachment dependency blocker; closed this module as `prefs_only`.
- Original files backed up in `.trash/133-security-esr153-20261203/`; actual certificate operation, intermediates dump reading, and zero Website Reporting await post-build live test verification.

### 2026-12-03 - Decision confirmed and full Website Reporting disablement prefs added

- **Owner decision and Prefs additions:** Retained the existing 10 security/certificate/TLS settings unchanged; to counter the risk of upstream ESR 153 flipping `dom.reporting.enabled` and `dom.reporting.header.enabled` defaults to `true`, aligned with Tor/Mullvad by adding `dom.reporting.enabled: false`, `dom.reporting.header.enabled: false`, `dom.reporting.crash.enabled: false`, and `dom.reporting.featurePolicy.enabled: false` to `133-security/133-security-prefs.json` (paired with existing `security.csp.reporting.enabled: false` and `127-network`'s `network.http.network_error_logging.enabled: false`, no source patch needed). Original files backed up in `.trash/133-security-esr153-20261203/`.
- **Status and remaining dependencies:** This module's own Reporting prefs are closed; kept `audit_pending` only because the **2026-10-29 Shared RS attachment related todo** at the top (intermediates/CRLite updates in `RemoteSecuritySettings.sys.mjs` depending on `134-services` P1) was not yet integrated, pending `134-services` completion and build/runtime acceptance.

### 2026-10-14 - Fully disable website Reporting surfaces

- Recorded the product decision to close Reporting API, Reporting Header, and CSP violation reporting as one data-processing／background-delivery surface.
- Added reference-project evidence from Mullvad, Tor, Konform, Camoufox, LibreWolf, and the arkenfox UNKNOWN boundary.
- Kept implementation pending until effective prefs and independent source gates are rechecked.

### 2026-03-08 - Ported Betterfox Securefox.js security prefs

- `security.tls.enable_0rtt_data = false`
- `security.ssl.treat_unsafe_negotiation_as_broken = true`
- `security.csp.reporting.enabled = false`
