---
number: 142
directory: toolkit
module: telemetry-default
status: patch_created
patch_file: 142-toolkit-telemetry-default.patch
last_updated: 2026-12-08T22:25:00+08:00
patch_created: 2026-03-12
---

# 124-toolkit-telemetry-default

## Conclusion

- Patch: 142-toolkit-telemetry-default.patch
- Prefs: `142-toolkit-telemetry-default-prefs.json` (`patch.telemetry.default.enabled = true`)
- Guards both Android (`Maybe<bool>`) and non-Android (`bool`) `TelemetryPrefValue()` paths in `modules/libpref/Preferences.cpp` via `Preferences::GetBool("patch.telemetry.default.enabled", true)`, returning `Some(false)` / `false` while preserving all 48 lines of upstream channel/officiality logic intact (Principle 2 & 5). `InitializeUserPrefs()` re-invokes `SetupTelemetryPref()` (after `(void)Preferences::Unlock(kTelemetryPref)`) so `prefs.js` / `200-ui` opt-out takes effect cleanly on profile startup (restart required).
- **2026-12-08 (Batch 3 `OPT-10`):** Restored the 48 deleted upstream lines in both `TelemetryPrefValue()` variants behind an additive `Preferences::GetBool("patch.telemetry.default.enabled", true)` guard and added `142-toolkit-telemetry-default-prefs.json` (retaining patch independently of `--disable-telemetry`, Principle 2 & 5).

## Changelog

### 2026-12-03 - Status converged to patch_created (ESR 153 port and apply-check confirmed)

- Confirmed that the ESR 153 patch/prefs for this module were migrated in this round and passed `git apply --check`; formally converged status from `audit_pending` to `patch_created`. Original files backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via post-build live tests.

### 2026-12-02 - Decision confirmed and patch rebuilt for ESR 153

- **Decision:** Keep the compile-time-only modification (`Prefs: none`) so both Android (`Maybe<bool>`) and non-Android (`bool`) variants of `TelemetryPrefValue()` in `modules/libpref/Preferences.cpp` unconditionally return `Some(false)` / `false`; do not merge with `ReadSavedPrefs` in `103-preferences`.
- **ESR 153 patch rebuild & verification:** Aligned with `firefox-esr-153.x` (`508788b6f83`) `modules/libpref/Preferences.cpp` L3848-3914 (`Unused <<` changed to `(void)` and line numbers shifted down); rebuilt `142-toolkit-telemetry-default.patch` from scoped `git diff` (`diff --check` clean), then restored source with `git apply -R` (SHA256 `476305c99cccecd3550383ffc6690f72f2eb3e9fa9a6d3e2f3234f749de241ec` matches) and passed `git apply --check` (exit 0). Original files backed up in `.trash/142-telemetry-default-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Status remains `audit_pending`; actual patch application, compile-time configuration, and runtime/Glean/pingsender behavior remain separate acceptance items.

### 2026-03-18 - Split from 103-preferences.patch

- Previously duplicated in 103-preferences.patch (same file, different concern)
- Now sole owner of TelemetryPrefValue() hunks in Preferences.cpp

### 2026-03-12 - Initial creation

- Both `TelemetryPrefValue()` variants (Android `Maybe<bool>`, non-Android `bool`) return false

### 2026-05-24 - Migrated from 124-toolkit/ to 142-toolkit/

- Directory collision cleanup (handbook topology debt). Patch file renamed `124-toolkit-telemetry-default.patch` -> `142-toolkit-telemetry-default.patch`; YAML number 124 -> 142.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / both variants unapplied:** Both forward and reverse artifact checks returned 1; `Preferences.cpp` matches HEAD. Android `Maybe<bool>` at L3848-3867 can still take `Nothing` if a pref already exists or `Some(true)` depending on `MOZ_TELEMETRY_ON_BY_DEFAULT`/beta; desktop at L3882-3914 still has `true` branches for nightly/aurora/beta, nonofficial default, and release-candidate beta. Context drift such as `Unused` -> `(void)` prevents old hunks from applying directly, rather than upstream achieving equivalent behavior; `exists-and-applied` schema criterion is unmet, so status changed to `audit_pending`.
- **Full Goal / ownership:** Original requirement mandates unconditional `Some(false)` on Android and `false` on desktop across all channels/officiality settings; current ESR/release end-state `false` or runtime pref control cannot substitute for this. Android Setup writes Default only when `Some`; desktop Setup:3920-3922 writes and locks the computed value, which may be `true`, not an all-context `false` lock. `103` separately owns `ReadSavedPrefs` / custom pref integration; do not merge back or reduce this module's sole `TelemetryPrefValue` ownership.
- **Effect scope:** This covers `toolkit.telemetry.enabled` initialization logic, not proof of global disablement across all SDKs/Glean/upload transports; no new runtime knob or policy added, and binary was not built/verified. Keep `fixed140` unpatched original source separate from `working140` patched state; do not attribute inherited channel behavior as an ESR 153 regression.
- **History preservation:** Verified against full `b8cee0544f8` former 124 sole-owner split text and `cd420` May 24 migration body; former `f78` March 18 note on `restore-missing-patch` was already superseded by `b8` ownership split record and existing history was not reverted or rewritten. Preserved full Goal / Mar 18 split / Mar 12 creation / May 24 migration and `patch_created: 2026-03-12`; did not invent `security_audit`.
- **Status / follow-up:** Marked `audit_pending` after fixed three-member team and parent verification; only updated `status`/`last_updated` and appended facts without modifying source/artifact/prefs/siblings or running apply/build/runtime tests. Pending full integration of both variants across all channels and separate authorized acceptance; do not claim completion based on current native values.
