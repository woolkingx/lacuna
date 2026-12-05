---
number: 200
directory: ui
module: firststartup
status: disabled
patch_file: 200-firststartup.patch.disabled
last_updated: 2026-10-15T18:45:40+08:00
---

# 200-ui-firststartup

## Conclusion

- Patch: 200-firststartup.patch.disabled (obsolete)
- Prefs: none
- Originally added runtime pref check for Normandy init in FirstStartup.sys.mjs. Superseded by compile-time `MOZ_NORMANDY=False` in 100-custom-normandy-disable.patch, which makes the code path dead. Patch disabled, retained for reference only.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / reference-only holds:** Exact artifact is `200-ui/200-firststartup.patch.disabled`, retaining the old `app.normandy.enabled` runtime hunk; `apply_patches.py:36-40` collects only `*.patch` and excludes `.disabled`, so the exact filename does not match `*.patch` and this file was not revived, renamed, or reapplied. Kept `disabled` rather than mis-downgrading because the archived hunk is unapplied.
- **Superseding patch has source evidence:** Independent `100-custom-normandy-disable.patch` has all three targets passing reverse-check 0 on current source: `browser/moz.configure:10` is `False`, `toolkit/components/moz.build:143` guard, and `BrowserComponents.manifest:161-163` quit guard are all present. `AppConstants:126` projects `MOZ_NORMANDY_BOOL`, gating `FirstStartup`'s Normandy init/category/metrics; this does not assume the replacement is complete merely from plan text, nor did this entry alter any other changes in the superseding artifact.
- **Scope / preservation:** `FirstStartup.sys.mjs` itself matches HEAD; non-Normandy Glean/profile/state/`UpdateAgent` work still exists and only the old Normandy entry point is dead, so the entire `FirstStartup` or all SDKs cannot be claimed disabled. Actual binary/runtime is unverified; do not claim deployment or traffic PASS. Fixed three-member team and parent verified and retained `disabled`; full `f78` original body/Goal remains unchanged, updating only `last_updated` and appending facts without inventing `patch_created`/`security_audit` or making source/prefs edits or running build/runtime tests.
