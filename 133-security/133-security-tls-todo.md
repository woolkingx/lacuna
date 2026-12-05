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

- Patch: none（`153.8.0esr` 現存 5 項 prefs 均為乾淨原生閘控；**已移除 `153.8.0esr` 不存在之 `security.xfocsp.errorReporting.enabled`**；已轉 `prefs_only`）
- Prefs: `133-security-prefs.json`
- 補齊 TLS 與憑證安全設定：`security.ssl.require_safe_negotiation=true`、`security.tls.version.enable-deprecated=false`、`security.qwacs.enabled=false`、清空 `browser.safebrowsing.downloads.remote.url=""`、並與 owner 確認 `security.cert_pinning.enforcement_level=2` 相容性取捨。

## Audit

### Callchain summary
- Entry: `nsNSSComponent.cpp:854,909` (`require_safe_negotiation`)、`QWACs.sys.mjs:426` (`security.qwacs.enabled`)、`StaticPrefList.yaml:18523` (`cert_pinning.enforcement_level`)、`ApplicationReputation.cpp:71`
- Upstream callers: TLS handshake / PSM cert verification / download reputation check
- Downstream callees: TLS negotiation / QWACs verification / Safe Browsing URL
- Identified background triggers: `security.xfocsp.errorReporting.enabled` 於 `153.8.0esr` 已不存在（0 match，不納入）；Safe Browsing remote download URL 清空作縱深防禦

### Decision tree result
- Network?: yes（Safe Browsing download URL；其餘為 TLS/憑證強化）
- UI entry?: no
- Branch: P1 + P3（原生閘控無旁路，不新增 patch）
- Status: `prefs_only`

### Layer choice
- Selected layer: `prefs_only`（建議）
- Rationale: 剔除不存在的 `xfocsp` pref 後，其餘 5 項均於 `153.8.0esr` 確認為原生入口閘控；`cert_pinning.enforcement_level=2` 屬嚴格 pinning 取捨，待討論確認。

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine audit

- Verified `QWACs.sys.mjs:426`, `nsNSSComponent.cpp:854,909`, `StaticPrefList.yaml:18523,18739` via `trace_dag.py` (`133-security-tls.trace.json`).
- Confirmed `security.xfocsp.errorReporting.enabled` does not exist in `153.8.0esr` (0 matches); recommended `prefs_only` awaiting owner confirmation.
