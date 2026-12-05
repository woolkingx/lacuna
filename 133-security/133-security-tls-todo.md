---
number: 133
directory: security
module: tls
status: prefs_only
patch_file: none
last_updated: 2026-12-03T04:46:30+08:00
---

# 133-security-tls

## Conclusion

- Patch: none (all 5 existing prefs in `153.8.0esr` are clean native gates; **removed `security.xfocsp.errorReporting.enabled`, which does not exist in `153.8.0esr`**; transitioned to `prefs_only`)
- Prefs: `133-security-prefs.json`
- Completed TLS and certificate security settings: `security.ssl.require_safe_negotiation=true`, `security.tls.version.enable-deprecated=false`, `security.qwacs.enabled=false`, cleared `browser.safebrowsing.downloads.remote.url=""`, and confirmed the compatibility trade-off of `security.cert_pinning.enforcement_level=2` with the owner.

## Audit

### Callchain summary
- Entry: `nsNSSComponent.cpp:854,909` (`require_safe_negotiation`), `QWACs.sys.mjs:426` (`security.qwacs.enabled`), `StaticPrefList.yaml:18523` (`cert_pinning.enforcement_level`), `ApplicationReputation.cpp:71`
- Upstream callers: TLS handshake / PSM cert verification / download reputation check
- Downstream callees: TLS negotiation / QWACs verification / Safe Browsing URL
- Identified background triggers: `security.xfocsp.errorReporting.enabled` no longer exists in `153.8.0esr` (0 matches, excluded); Safe Browsing remote download URL cleared for defense-in-depth

### Decision tree result
- Network?: yes (Safe Browsing download URL; remainder are TLS/certificate hardening)
- UI entry?: no
- Branch: P1 + P3 (native gating with no bypasses, no new patch needed)
- Status: `prefs_only`

### Layer choice
- Selected layer: `prefs_only` (recommended)
- Rationale: After removing the nonexistent `xfocsp` pref, the remaining 5 items are confirmed as native entry gates in `153.8.0esr`; `cert_pinning.enforcement_level=2` is a strict pinning trade-off pending discussion and confirmation.

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine audit

- Verified `QWACs.sys.mjs:426`, `nsNSSComponent.cpp:854,909`, `StaticPrefList.yaml:18523,18739` via `trace_dag.py` (`133-security-tls.trace.json`).
- Confirmed `security.xfocsp.errorReporting.enabled` does not exist in `153.8.0esr` (0 matches); recommended `prefs_only` awaiting owner confirmation.
