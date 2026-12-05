---
number: 133
directory: security
module: security
status: prefs_only
last_updated: 2026-12-03T02:44:54+08:00
---

# 133-security

## 2026-10-29 Shared RS attachment 關聯待辦

- `RemoteSecuritySettings.sys.mjs` 的 intermediates 使用 `cacheAll()`／`download()`，CRLite 使用 `downloadAsBytes()`；134 attachment master 的兩個入口 guard 已因資料保護風險回退；若將來重啟，可能改變資料取得及錯誤處理。需依本 security owner 核對 OneCRL、intermediates、CRLite 的本地資料、cache cleanup、錯誤及 freshness；不可假設 fallback 或現有資料必定足夠。
- 134 擬將 master 接入 `Utils.shouldSkipRemoteActivity`：JS poll 提前返回時不會走其成功的 `changes-poll-end` 通知，因此 intermediates／CRLite 的該 poll-end 處理與 OneCRL 的 sync 更新不能假定發生。需核對既有資料、freshness 與其他觸發；不自行新增安全例外。
- 保留既有 intermediates／CRLite／OCSP prefs 與安全資料；本 note 不授權新例外、改 pref 或清理資料。source 改動與 134 artifact 記於 `134-services/134-services-todo.md`；本項保持 `audit_pending`，尚未驗收。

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

### 2026-12-03 - 解除 134-services 依賴並結案為 prefs_only

- `134-services` 已完成 `134-utils.patch`（`LOAD_DUMPS=true`／`shouldSkipRemoteActivity=true`）與 `134-services-fallback.patch`（阻斷遠端附件下載、保留本地 cache／dump fallback），解除 Shared RS attachment 依賴阻塞；將本模組結案為 `prefs_only`。
- 原檔備份於 `.trash/133-security-esr153-20261203/`；實際憑證運作、intermediates dump 讀取與零 Website Reporting 留待 build 後 live test 驗證。

### 2026-12-03 - 決策確認並補齊全套 Website Reporting 關閉設定

- **Owner 決策與 Prefs 補強：** 保留既有 10 項安全／憑證／TLS 設定不變；針對 ESR 153 上游將 `dom.reporting.enabled` 與 `dom.reporting.header.enabled` 預設翻為 `true` 之風險，比照 Tor／Mullvad 於 `133-security/133-security-prefs.json` 補上 `dom.reporting.enabled: false`、`dom.reporting.header.enabled: false`、`dom.reporting.crash.enabled: false`、`dom.reporting.featurePolicy.enabled: false`（搭配既有的 `security.csp.reporting.enabled: false` 與 `127-network` 的 `network.http.network_error_logging.enabled: false`，無需 source patch）。原檔備份於 `.trash/133-security-esr153-20261203/`。
- **狀態與剩餘依賴：** 本模組自身的 Reporting prefs 已閉合；僅因頂部 **2026-10-29 Shared RS attachment 關聯待辦**（`RemoteSecuritySettings.sys.mjs` 的 intermediates／CRLite 更新依賴 `134-services` P1）尚未整合，維持 `audit_pending` 至 `134-services` 完成與 build/runtime 驗收。

### 2026-10-14 - Fully disable website Reporting surfaces

- Recorded the product decision to close Reporting API, Reporting Header, and CSP violation reporting as one data-processing／background-delivery surface.
- Added reference-project evidence from Mullvad, Tor, Konform, Camoufox, LibreWolf, and the arkenfox UNKNOWN boundary.
- Kept implementation pending until effective prefs and independent source gates are rechecked.

### 2026-03-08 - Ported Betterfox Securefox.js security prefs

- `security.tls.enable_0rtt_data = false`
- `security.ssl.treat_unsafe_negotiation_as_broken = true`
- `security.csp.reporting.enabled = false`
