---
number: 103
directory: build
module: staticpreflist
status: patch_created
patch_file: 103-staticpreflist.patch
last_updated: 2026-12-08T15:00:00+08:00
---

# 103-build-staticpreflist

## Conclusion

- Patch: 103-staticpreflist.patch
- Prefs: none
- StaticPrefList.yaml modifications for compile-time pref defaults. Moved from 100-custom/ during 2026-03-13 reorganization.

### 2026-12-02 - Decision confirmed and ESR 153 patch rebuilt (paired with `103-moz-build`)

- **Decision & cross-module pairing:** Handled in sync with `103-build/103-moz-build-todo.md`; continues declaring only the two C++ `StaticPrefs::patch_*` consumers in the entire repo (`patch.privacy.font.echo.enabled` corresponding to `113-gfx-font-echo.patch`, and `patch.dom.sendbeacon.enabled` corresponding to `110-dom-sendbeacon.patch`), both `bool`, `value: true`, `mirror: always`; JS-only `patch.*` prefs do not enter YAML. `Prefs: none` (their defaults are owned by `113-gfx-font-echo-prefs.json` and `110-dom-sendbeacon-prefs.json`).
- **Patch rebuild & verification:** Fixed outdated comments inside the original `103-staticpreflist.patch` (changing `false = echo active / mock no-op` to `true = protection enabled`, `false = normal` to align with `value: true` semantics), rebuilt the patch via scoped `git diff` on `firefox-esr-153.x` (`508788b6f83`) `modules/libpref/init/StaticPrefList.yaml`, then restored source with `git apply -R` and passed `git apply --check`. Original files backed up in `.trash/103-build-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Kept `audit_pending` at that stage; must be applied together with `103-moz-build.patch` during batch integration, and `StaticPrefs_patch.h` generation plus actual build/runtime behavior remain pending downstream acceptance.

### 2026-10-15 - ESR 153 non-audit inspection note

- **Observed:** The artifact declares only `patch.privacy.font.echo.enabled` and `patch.dom.sendbeacon.enabled`, both `bool` / `value: true` / `mirror: always`, retaining these two without adding JS-only prefs. 153 `modules/libpref/init/StaticPrefList.yaml` matches HEAD with neither declared, and the corresponding `moz.build` `patch` group is also unintegrated; forward scoped cached `apply-check=0`, `reverse=1`. The fixed 140 commit also has no declarations, so patched working 140 cannot masquerade as baseline or be claimed newly removed in 153.
- **Semantics / Existing decision:** Native YAML (~line 71) explicitly states `always` keeps mirror and pref synchronized; this prepares compile-in defaults and getters, not an immutable runtime switch. Current consumer artifacts and JSON/template all enable existing defenses with `true`: Navigator mock success; font's three files/branches are fixed list, `local()` echo fallback, and `FontFaceSet::Check` true reply, totaling four consumer files including Navigator. Font polarity history `041f58f4fec` also clearly defines `true = defense`; the outdated comment in the 103 artifact saying `false = protection / true = normal` should not cause flipping `value` or inventing a policy, nor should artifact consumers be described as already-applied 153 source.
- **Status / UNKNOWN:** Per handbook `patch_created = exists and applied`, changed to `audit_pending`; existing group/YAML/consumer integration must be coordinated without claiming the current build is broken. Parent preserved the `f78d` original body, and the original record had no `patch_created`/`security_audit` dates so none were added; only that section and `status`/`last_updated` were appended without modifying source/artifacts/prefs/polarity, building, or running runtime tests. Actual generated headers, C++ integration, and defense outcomes remain unaccepted.

## Changelog

### 2026-12-08 - Added Rust RelaxedAtomicBool entries for Remote Settings

- Extended `modules/libpref/init/StaticPrefList.yaml` (`103-staticpreflist.patch`) with `patch.services.settings.enabled` and `patch.services.settings.attachments.enabled` (`type: RelaxedAtomicBool`, `value: true`, `mirror: always`, `rust: true`) so `toolkit/library/rust/shared/lib.rs` (`GkRust_Init()`) can bridge live thread-safe pref gates to `remote_settings` without touching `Cargo.toml` or `Cargo.lock`, and updated header comment from `prefs-template.js` to `00-lacuna.js`.
- Pre-edit patch backed up in `.trash/three-point-rs-20261208/`.

### 2026-12-03 - Status converged to patch_created (ESR 153 port and apply-check confirmed)

- Confirmed that this module's ESR 153 patch/prefs completed migration in this round and passed `git apply --check`, formally converging status from `audit_pending` to `patch_created`; original files backed up in `.trash/converge-17-esr153-20261203/`, and actual runtime behavior remains to be verified by post-build live testing.
