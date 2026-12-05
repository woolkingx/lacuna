---
number: 142
directory: toolkit
module: pingsender
status: patch_created
patch_file: 142-toolkit-pingsender.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-12
---

# 124-toolkit-pingsender

## Conclusion

- Patch: 124-toolkit-pingsender.patch
- Prefs: 124-toolkit-pingsender-prefs.json
- Pingsender is a standalone executable spawned after browser shutdown to POST telemetry to Mozilla. No UI, no user action, pure background behavior. Three-layer defense: (1) runtime pref guard on `runPingSender()`, (2) build system removal from `DIRS`, (3) packaging removal from 4 installer manifests. Pref: `patch.telemetry.pingsender.enabled` (default: false). 6 files modified.

## Changelog

### 2026-12-03 - Converged status to patch_created (ESR 153 port and apply-check verified)

- Confirmed that the ESR 153 patch/prefs for this module completed migration in this round and passed `git apply --check`, formally converging status from `audit_pending` to `patch_created`; original files backed up in `.trash/converge-17-esr153-20261203/`, and actual runtime behavior is deferred to post-build live test verification.

### 2026-12-02 - Decision confirmed and fixed prefs format and ESR 153 patch

- **Decision and Prefs fix:** Maintained the original three-layer defense (runtime `runPingSender()` + `moz.build` DIRS + four packaging/artifact manifests). Added the standard `preferences` outer wrapper (`description`, `category`, `directory`, `preferences`) to `142-toolkit/142-toolkit-pingsender-prefs.json` from its flat root so `generate_prefs.py` no longer skips `patch.telemetry.pingsender.enabled = true`.
- **ESR 153 patch rebuild and verification:** The other 5 files apply cleanly to `firefox-esr-153.x` (`508788b6f83`); only `toolkit/components/telemetry/moz.build` aligned to the new ESR 153 context (`DEFINES["MOZ_APP_VERSION"]`) to remove `DIRS = ["pingsender"]`. Rebuilt `142-toolkit-pingsender.patch` from scoped `git diff` across 6 files (`diff --check` clean), then reverted all 6 sources with `git apply -R` (SHA256 matching) and passed `git apply --check` (exit 0). Original files backed up in `.trash/142-pingsender-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Kept `audit_pending`; not yet actually applied or generated into `prefs-template.js`; build, package, and runtime/backgroundtask behavior still await subsequent integration and acceptance.

### 2026-03-12 - Initial creation

- Three-layer defense: runtime guard + build removal + packaging removal

### 2026-05-24 - Migrated from 124-toolkit/ to 142-toolkit/

- Directory collision cleanup (handbook topology debt). Patch file renamed `124-toolkit-pingsender.patch` → `142-toolkit-pingsender.patch`; YAML number 124 → 142.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / all six files unapplied:** Actual 142-toolkit-pingsender.patch preserves all effects of the runtime guard, build DIRS removal, and four packaging/artifact targets. 153 aggregate forward=1 / reverse=1; per-file forward is 0 for five files, with only toolkit/components/telemetry/moz.build at 1 (COMPILE_ENVIRONMENT context changed), and reverse is 1 for all six files. All six targets match HEAD, and DIRS:9–11 still contains pingsender. Per schema exists-and-applied, changed to audit_pending; do not treat five applicable files as overall completion, nor misstate that upstream removed the build contents.
- **Actual value / pipeline / polarity:** JSON has flat root patch.telemetry.pingsender.enabled.value=true, inconsistent with the original body text "default: false"; generate_prefs.py:53–55 only reads the preferences wrapper, so the current JSON is skipped and the template also lacks this key. The authored guard uses getBoolPref(key, true), throwing to block on true and allowing on false; fallback on missing key is also true, though 153 has not applied the reader at all. Preserved original text and actual true without flipping values or rewriting default policy, nor substituting pref-only for the three-layer Goal.
- **Actual roles of the four targets:** MacOS-files.in / package-manifest.in still have the standalone entry; shared.nsh:1398–1418 is the PushFilesToCheck file-in-use list rather than a standalone shipping guarantee; the two Linux/Mac entries in artifacts.py are CI artifact extraction patterns. All four targets / five entries are preserved; removing any single list is not treated as overall no-binary / no-network proof.
- **Runtime contract / historical boundaries:** TelemetrySend.sys.mjs:1694+ can still spawn standalone pingsender or select browser --backgroundtask pingsender via Nimbus; the latter also existed in fixed140 and is not a new 153 bypass. C++ main:193–223 accepts URL/path pairs and calls Send; BackgroundTask_pingsender reads files and calls sendStandalonePing to an allowlisted endpoint. This is capability/caller evidence with no actual traffic observed. If the entry guard is applied and true, it blocks both branches early, and removing standalone packaging alone cannot substitute for it; native sending/shutdown/testing flags are only extra gates and do not close unapplied custom/build/packaging effects.
- **Status / preservation:** Check by fixed trio and parent changed status to audit_pending, preserving full f78d legacy 124 body/Goal, cd420 May24 migration, and patch_created:2026-03-12 without inventing security_audit. fixed140 unpatched and working140 reverse-applicable are tracked separately. Did not modify source / artifact / JSON / template / sibling, and ran no apply / build / runtime tests; subsequent work requires full three-layer integration/pipeline and authorized acceptance, and cannot be reduced to pref-only or add new blocking policies independently.
