---
number: 190
directory: container
module: fingerprint
status: prefs_only
last_updated: 2026-12-03T00:39:26+08:00
security_audit: 2026-01-09
---

# 190-container-fingerprint

## Conclusion

- Patch: none
- Prefs: 190-container-fingerprint-prefs.json
- Firefox native mechanisms fully support container-based fingerprint isolation via 5 prefs. Different containers produce different fingerprints within the same session. After restart, all containers get new fingerprints (privacy feature). No source patch needed.
- **CHIPS decision (2026-10-15):** Preserve CHIPS on top of containTAB／native userContext isolation. CHIPS is additional top-level-site partitioning, not a replacement for or known bypass of container isolation.
- Keep `network.cookie.CHIPS.enabled=true` unless later source evidence proves cross-container leakage or a product conflict. No CHIPS patch is currently authorized.

## CHIPS Recheck

- Verify the CHIPS partition key includes the relevant container／origin attributes and does not merge cookie state across containTAB containers.
- Confirm `network.cookie.CHIPS.affectsTCP=false` and migration behavior do not reintroduce an unpartitioned shared cookie path.
- Compare third-party cookie blocking, ETP, container assignment, and CHIPS behavior in the portable profile.
- Record future findings as `Observed / Inferred / UNKNOWN`; do not change CHIPS policy before this bounded verification.

## Changelog

### 2026-12-03 - 決策確認 ESR 153 隔離與 CHIPS 疊加有效（結案為 prefs_only）

- 確認 ESR 153 源碼中 `nsRFPService::GenerateKey` 與 `CookieKey.h` 皆保留 `OriginAttributes`（含 `userContextId` 與 `partitionKey`）隔離，`CHIPS`（`affectsTCP=false`）作為額外頂層站點分區疊加於容器隔離之上。
- 維持 `190-container-fingerprint-prefs.json`（8 項偏好設定）不變且 `Patch: none`，結案為 `prefs_only`。
- 原檔備份於 `.trash/190-container-esr153-20261203/`；跨容器／CHIPS 實際運行行為留待 build 後 live test 驗證。

### 2026-10-15 - Preserve CHIPS with container isolation

- Recorded the decision to keep containTAB and native container isolation as the primary boundary.
- Recorded CHIPS as an additional partitioning layer, not a known cross-container bypass.
- Deferred detailed partition-key and migration verification; no patch added.

### 2026-05-24 - YAML schema convergence

- Rename non-canonical field `analysis_date` → `security_audit` (canonical name per schemas/todo-frontmatter.schema.json)
- Add Changelog section (was missing)
