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

- Patch: none（`153.8.0esr` 全部 7 項 prefs 均存在且於 C++ 入口點嚴格閘控；已轉 `prefs_only`）
- Prefs: `127-network-prefs.json`
- 補齊四大專案共識之網路與認證洩漏防護：停用 Windows／Entra SSO、封鎖 UNC 路徑 NTLM 洩漏、關閉 Early Hints 預連線與 HTTPS DNS 預取、關閉 HTTP/3 0-RTT、收緊跨站 Referer。

## Audit

### Callchain summary
- Entry: `nsHttpChannel.cpp:759` (`StaticPrefs::network_http_windows_sso_enabled()`)、`EarlyHintPreconnect.cpp:70,89`、`Http3Session.cpp:243`、`StaticPrefList.yaml:14566,14656,15102,15185,16308`
- Upstream callers: navigation / subresource / 103 Early Hints / SMB file requests
- Downstream callees: `AddWindowsSSO(this)`、TCP/QUIC preconnect、DNS prefetch、SSLTokensCache 0-RTT resumption
- Identified background triggers: 自動傳送本機 Windows／Entra 憑證、103 Early Hints 自動預連線、HTTPS 頁面 DNS 預取、HTTP/3 0-RTT

### Decision tree result
- Network?: yes（靜默預連線、DNS 預取、0-RTT 與憑證／Referer 外送）
- UI entry?: no
- Branch: P1 + P3（C++ `StaticPrefs` 於入口點直接阻斷，無旁路，不需新增 patch）
- Status: `prefs_only`

### Layer choice
- Selected layer: `prefs_only`（建議）
- Rationale: 已於 `153.8.0esr` 驗證 7 項目標 prefs 存在性與 `nsHttpChannel.cpp:759`、`EarlyHintPreconnect.cpp:70`、`Http3Session.cpp:243` 閘控行為，均為乾淨入口攔截。

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine audit

- Verified all 7 prefs in `153.8.0esr` (`StaticPrefList.yaml`, `nsHttpChannel.cpp:759`, `EarlyHintPreconnect.cpp:70,89`, `Http3Session.cpp:243`) + `trace_dag.py` (`127-netwerk-sso-unc.trace.json`).
- Recommended `prefs_only`; awaiting owner approval.
