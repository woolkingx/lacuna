---
number: 112
directory: extensions
module: blocklist
status: patch_created
patch_file: 112-extensions-blocklist.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-13
---

# 112-extensions-blocklist

## 2026-10-29 Shared RS Attachment Follow-up

- `Blocklist.sys.mjs`'s MLBF data path uses RS `attachments.download()` and local fallback; the 134 attachment master guard was rolled back; if re-enabled in the future, fetches could hit existing local/stale fallbacks or errors. The blocklist owner needs to check the impact on existing filters/stashes, fallbacks, and security data update interruption.
- Do not treat this note as guaranteeing an up-to-date blocklist, nor alter the original blocklist decision, clear data, or claim acceptance; kept `audit_pending` at that checkpoint.

## Conclusion

- Patch: 112-extensions-blocklist.patch
- Prefs: 112-extensions-blocklist-prefs.json
- MLBF (Multi-Level Bloom Filter) lets Mozilla silently block extensions via RemoteSettings background sync. Dual-layer patch: Layer 1 disables entire blocklist mechanism in `_init()`, Layer 2 blocks MLBF remote downloads in `_fetchMLBF()`. Local bundled dump still provides basic protection. Single pref `patch.extensions.blocklist.enabled` controls both layers.

## Patch Details

- File: `toolkit/mozapps/extensions/Blocklist.sys.mjs`
- Hunk 1: `_fetchMLBF()` -- return cached data instead of fetching remote MLBF
- Hunk 2: `_init()` -- force `extensions.blocklist.enabled = false`

## Changelog

### 2026-12-03 - Status Converged to patch_created (ESR 153 Porting and apply-check Confirmed)

- Confirmed that the ESR 153 patch/prefs for this module completed migration in this round and passed `git apply --check`; formally converged status from `audit_pending` to `patch_created`. Original files are backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via live tests after build.

### 2026-12-02 - Decision Confirmed to Retain Dual-Layer Disable and Rebuild Patch for ESR 153

- **Owner Decision:** Confirmed the original goal is to disable blocklist networking and checking (including setting `extensions.blocklist.enabled = false` in `_init()` and early-returning in `_fetchMLBF()`) without restricting users from installing extensions manually; the local bundled dump protection mentioned in earlier historical notes is also inactive when the overall blocklist is disabled (resolving the historical contradiction).
- **Prefs:** `112-extensions/112-extensions-blocklist-prefs.json` keeps `patch.extensions.blocklist.enabled = true` unchanged.
- **ESR 153 Patch Rebuild and Verification:** Rebuilt `112-extensions-blocklist.patch` from scoped `git diff` (`diff --check` clean) against `firefox-esr-153.x` (`508788b6f83`) `toolkit/mozapps/extensions/Blocklist.sys.mjs` (aligned to ESR 153 blob index and line numbers), reverted the source via `git apply -R` (SHA256 `57c0ff8de01e28367f41d347dda2f414f38bb7a9bfa7de944c638fc426feeb92` matched), and passed `git apply --check` (exit 0). Original file backed up in `.trash/112-blocklist-esr153-20261202/`.
- **Remaining Dependencies / UNKNOWN:** Remains `audit_pending` at this checkpoint; not yet applied or built, and runtime plus manual extension installation/management behavior await subsequent integration and verification.

### 2026-03-13 (2) - Dual-layer master switch

- Renamed pref: `patch.extensions.blocklist.remote.enabled` -> `patch.extensions.blocklist.enabled`
- Added Layer 1 in `_init()` for full blocklist disable
- Kept Layer 2 in `_fetchMLBF()` as defense-in-depth

### 2026-03-13 (1) - Initial single-layer implementation

- MLBF fetch guard in `_fetchMLBF()`

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / Both Effects Retained:** The original `165c0b57545` dual-layer decision remains returning cached hard/soft structures in `_fetchMLBF` and writing native `extensions.blocklist.enabled=false` in `_init` when custom pref is `true`; neither layer may be dropped to claim completion. JSON and template line 252 custom `true` values match. ESR 153 `toolkit/mozapps/extensions/Blocklist.sys.mjs` matches HEAD with neither guard present; forward scoped cached `apply-check` exited with 0, reverse exited with 1. Fixed 140 base also lacked the custom effect while patched working 140 had it separately; do not claim ESR 153 newly removed it.
- **Contract / Local Dump Claim Gap:** Currently `_fetchMLBF` around L1015–1044 still returns `{mlbf,mlbfSoftBlocks}`, matching the artifact wrapper shape; `cache/null` does not mean a dump was read from disk. The attachment `fallbackToDump: true` in `_getMLBFData` around L976–1000 is skipped by the early return; furthermore, when `master=false`, `_updateMLBF` around L1055–1060 clears MLBF/soft/stashes before returning directly, and `MLBF getState/getEntry` around L1255+ returns `not-blocked` when no entry exists. Thus the original claim of local bundled basic protection cannot be treated as holding, nor can other signing/security mechanisms substitute for this MLBF protection.
- **Status and Owner Boundaries:** Changed to `audit_pending`, specifically pending ESR 153 integration of both guards and owner clarification of the dual-layer / local-protection claim. `setBoolPref` in `_init` is a one-way write to the native user pref—setting the custom pref to `false` does not automatically restore native `true`; do not add restore logic, flip values, or pick a security posture unilaterally. This artifact uses JS `Services.prefs` read/write and needs no `103` `StaticPrefs` group or C++ YAML declaration (the mistakenly attached domain dependency was withdrawn); do not expand into a full RemoteSettings audit.
- **Preserved / UNKNOWN:** Preserved the original `f78d` body/Changelog and `patch_created: 2026-03-13`; no `security_audit` existed originally so none was added, and only this section plus `status`/`last_updated` were updated. No source/patch/pref/policy files were modified and no build/runtime tests were run; profile native values/cache/dump/actual sync and protection outcomes remain unknown. Do not treat patch applicability, null wrappers, or disabling the entire mechanism as evidence of preserving local protection.
