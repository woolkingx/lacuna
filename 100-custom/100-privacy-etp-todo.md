---
number: 100
directory: custom
module: privacy-etp
status: prefs_only
last_updated: 2026-12-03T20:22:00+08:00
patch_created: 2026-01-18
---

# 100-custom-privacy-etp

## Conclusion

- Patch: none
- Prefs: 100-privacy-etp-prefs.json
- Enhanced Tracking Protection and privacy prefs. Includes GPC header (`privacy.globalprivacycontrol.enabled`) and content script resource isolation. Sourced from Betterfox Securefox.js.

## Changelog

### 2026-12-02 - Confirmed ETP Standard decision, restored GPC=true, and aligned rationale (closed as prefs_only)

- **Owner decision:** Confirmed keeping ETP Standard (`privacy.trackingprotection.enabled = true`, `privacy.trackingprotection.pbmode.enabled = true`) to avoid compatibility issues on some sites and pair with `containTAB`; fixed `privacy.globalprivacycontrol.enabled` which was erroneously flipped in `7eb7dbf2ddf`, restoring the original decision `true`; aligned the outdated `rationale` in `100-privacy-etp-prefs.json` with the 2026-04-16 ETP Standard + bundled blocklist + containTAB design (original file backed up in `.trash/100-privacy-etp-esr153-20261202/`).
- **Status & pending verification:** Closed as `prefs_only` (`Patch: none`); still pending batch generation of `prefs-template.js`, build, and real-site / GPC header verification.

### 2026-04-16 - Enable ETP Standard to pair with containTAB defaultContainer

- `privacy.trackingprotection.enabled = true` (ETP Standard)
- `privacy.trackingprotection.pbmode.enabled = true`
- Rationale: containTAB defaultContainer opens a fresh container per tab with an empty cookie store. An empty store is itself a fingerprint ("too clean"). ETP Standard is the most natural mitigation — no patching or cookie simulation required.
- Note: Lacuna blocks Mozilla remote settings, so the ETP blocklist cannot update. However, the bundled blocklist remains effective and enabling ETP still provides value.

### 2026-03-08 - Port Betterfox Securefox.js privacy prefs

- `privacy.globalprivacycontrol.enabled = true` (GPC header)
- `privacy.antitracking.isolateContentScriptResources = true`

### 2026-05-24 - YAML schema convergence

- Rename non-canonical field `prefs_created` → `patch_created` (semantically identical; `patch_created` is the schema-defined name even when the artifact is a prefs file)

### 2026-10-15 - ESR 153 Non-Audit Check Notes

- **Observed:** This item's final 140 baseline includes the ETP decision from `36f4ca7fa54` and the schema adjustment from `9c9bc63a0c4`, and is not overwritten by the earlier March version. All 15 JSON settings match the generated template in name/type/value; the fixed three-member team and parent found no disappearance of these prefs in 153, and UI reader relocation does not constitute a new regression.
- **Actual decision gap:** The original record retained `privacy.globalprivacycontrol.enabled=true`, whereas JSON/template had false; `7eb7dbf2ddf` altered this native pref during `patch.*` semantic adjustments without a corresponding GPC decision record. The JSON statement that the blocklist is useless also conflicts with the todo statement that the bundled blocklist remains effective, and neither is a verified fact from this round.
- **Boundaries / UNKNOWN:** Do not choose GPC true/false autonomously; primary, pbmode, and functionality are independent conditions, and actual headers cannot be claimed from a single value. Both ETP flags being true also does not equate to full Standard acceptance; package/profile delivery, blocklist effectiveness, and runtime/network remain UNKNOWN, with no build/runtime test in this round.
- **Status conclusion:** `prefs_only` → `audit_pending`, indicating the GPC decision and description conflict are not yet closed; original goal/rules/body and current JSON values are retained without expanding into an audit of other features. Pending owner clarification of this local decision; the rest of the non-audit check continues without blocking other items on this pending decision.

### 2026-12-03 - ESR 153.8 ETP / Anti-Fraud / Cookie Partitioning Todo

- **Observed new prefs in 153.8 (to be evaluated whether to manage or keep native defaults):**
  - `privacy.trackingprotection.antifraud.annotate_channels` (`true`)
  - `privacy.trackingprotection.antifraud.skip.pbmode.enabled` (`true`)
  - `privacy.reducePageProtection.infobar.enabled.pbmode` (`true`, FF152 per-page tracking protection disable in Private Windows)
  - `services.sync.prefs.sync.privacy.trackingprotection.harmfuladdon.enabled` (`true`)
  - `extensions.webcompat.enable_interventions`, `extensions.webcompat.enable_shims` (`true`)
- **Cross-reference with known external issues:**
  - **Compression Dictionaries (Bug 2050313 / CVE-2026-109769):** `network.http.dictionaries.enable` is already `false`, blocking cross-site partitioning bypass risk.
  - **Cookie exceptions and Partitioning defect (Bugzilla 1767271):** Arkenfox documents that in FF153 and earlier, setting a site cookie exception also disables state partitioning for that site (fixed only in FF154); this is an existing upstream ESR 153 behavioral limit to be noted later in usage documentation.
- **Resolved:** Per owner decision "anti-fraud must not sacrifice privacy", disabled `privacy.trackingprotection.antifraud.{annotate_channels,skip.enabled,skip.pbmode.enabled}`, `privacy.trackingprotection.harmfuladdon.enabled`, `services.sync.prefs.sync.privacy.trackingprotection.harmfuladdon.enabled`, and set `privacy.reducePageProtection.infobar.enabled.pbmode = false` in `100-privacy-etp-prefs.json`; also confirmed `privacy.globalprivacycontrol.enabled` is `true` in both JSON and template, maintaining `prefs_only`.
