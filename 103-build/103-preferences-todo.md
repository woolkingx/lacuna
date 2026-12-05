---
number: 103
directory: build
module: preferences
status: patch_created
patch_file: 103-preferences.patch
last_updated: 2026-12-03T03:09:07+08:00
patch_created: 2026-03-18
---

# 103-build-preferences

## Conclusion

- Patch: 103-preferences.patch
- Prefs: none
- Auto-copies `prefs-template.js` to new profiles as `prefs.js` on first launch. Inserts logic in `Preferences::ReadSavedPrefs()` to detect missing prefs.js, then copies from `<exe_dir>/prefs-template.js`.

## Changelog

### 2026-12-03 - Closed as patch_created (confirmed ESR 153 apply-check pass and prefs-template regenerated)

- Confirmed `103-preferences.patch` (`Preferences::ReadSavedPrefs()` auto-copies `prefs-template.js`) passes ESR 153 `git apply --check`, and `scripts/generate_prefs.py` has been aligned to `firefox-esr-153.x` and regenerated `100-custom/prefs-template.js` (334 prefs).
- Original files backed up in `.trash/scripts-esr153-20261203/`; actual first-launch `prefs.js` auto-copy remains to be verified after integration and post-build live testing.

### 2026-03-18 - Split patch: removed telemetry-default hunks

- Telemetry `TelemetryPrefValue()` hunks moved to `124-toolkit-telemetry-default.patch` (was duplicated)
- This patch now only contains the prefs-template auto-copy logic (ReadSavedPrefs hunk)

### 2026-10-15 - ESR 153 non-audit inspection note

- **Observed / History:** Preserved the latest `b8cee0544f8` March 18 split body and Changelog; currently the 103 artifact only has the `ReadSavedPrefs` copy hunk without restoring the old duplicate `TelemetryPrefValue` effect. The historical 124 telemetry name corresponds to the currently tracked `142-toolkit/142-toolkit-telemetry-default.patch` without creating a second owner.
- **153 integration:** `modules/libpref/Preferences.cpp:4660+` matches HEAD, parsing profile `prefs.js` directly without the template hook; forward scoped cached `apply-check=0`, `reverse=1`. The fixed 140 commit also lacks the hook, so patched working 140 cannot be conflated with fixed baseline or claimed newly removed in 153. Per handbook schema `patch_created = file exists and applied`, status was changed to `audit_pending`, without substituting mechanical applicability or unknown runtime for integration evidence.
- **Contract qualification:** When `prefs.js` is missing, the artifact looks up `prefs-template.js` under `NS_GRE_DIR`, runs `CopyTo(profileParent, prefs.js)`, and falls through to native open; existing `prefs.js` is not overwritten, and failure is non-fatal. `toolkit/xre/nsXREDirProvider.cpp:390-397` distinguishes `mGREDir` from `mGREBinDir`, so the original "exe-dir" phrasing does not represent the actual deployment location on all platforms. There is no first-ever marker; a missing file can trigger it again, without guaranteeing retry after arbitrary copy failures or forced application on every launch.
- **Boundaries / UNKNOWN:** `generate_prefs.py` then still deployed only `firefox-esr-140.9` (with `100-prefs-template` `audit_pending`), and 153 outputs / GRE topology / new-profile loading remained unaccepted; do not redesign portable/profile architecture on our own or claim the current build is broken. Only that section and `status`/`last_updated` were appended while preserving the original body (no `patch_created`/`security_audit` dates added where absent in that snapshot); no source/patch/pref/policy edits, builds, or runtime tests were run.
