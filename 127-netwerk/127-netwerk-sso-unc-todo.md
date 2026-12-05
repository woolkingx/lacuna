---
number: 127
directory: netwerk
module: sso-unc
status: prefs_only
patch_file: none
last_updated: 2026-12-03T04:46:30+08:00
---

# 127-netwerk-sso-unc

## Conclusion

- Patch: none (all 7 prefs exist in `153.8.0esr` and are strictly gated at C++ entry points; transitioned to `prefs_only`)
- Prefs: `127-network-prefs.json`
- Completed network and credential leak protections agreed across all four reference projects: disable Windows/Entra SSO, block UNC path NTLM leaks, disable Early Hints preconnect and HTTPS DNS prefetch, disable HTTP/3 0-RTT, and tighten cross-origin Referer.

## Audit

### Callchain summary
- Entry: `nsHttpChannel.cpp:759` (`StaticPrefs::network_http_windows_sso_enabled()`), `EarlyHintPreconnect.cpp:70,89`, `Http3Session.cpp:243`, `StaticPrefList.yaml:14566,14656,15102,15185,16308`
- Upstream callers: navigation / subresource / 103 Early Hints / SMB file requests
- Downstream callees: `AddWindowsSSO(this)`, TCP/QUIC preconnect, DNS prefetch, SSLTokensCache 0-RTT resumption
- Identified background triggers: automatic transmission of local Windows/Entra credentials, 103 Early Hints automatic preconnect, HTTPS page DNS prefetch, HTTP/3 0-RTT

### Decision tree result
- Network?: yes (silent preconnect, DNS prefetch, 0-RTT, and outbound credentials/Referer)
- UI entry?: no
- Branch: P1 + P3 (blocked directly at entry points by C++ `StaticPrefs`, no bypasses, no new patch needed)
- Status: `prefs_only`

### Layer choice
- Selected layer: `prefs_only` (recommended)
- Rationale: Verified in `153.8.0esr` that all 7 target prefs exist and that gating in `nsHttpChannel.cpp:759`, `EarlyHintPreconnect.cpp:70`, and `Http3Session.cpp:243` provides clean entry-point interception.

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine audit

- Verified all 7 prefs in `153.8.0esr` (`StaticPrefList.yaml`, `nsHttpChannel.cpp:759`, `EarlyHintPreconnect.cpp:70,89`, `Http3Session.cpp:243`) + `trace_dag.py` (`127-netwerk-sso-unc.trace.json`).
- Recommended `prefs_only`; awaiting owner approval.
