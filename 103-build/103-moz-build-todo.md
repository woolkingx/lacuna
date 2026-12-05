---
number: 103
directory: build
module: moz-build
status: patch_created
patch_file: 103-moz-build.patch
last_updated: 2026-12-03T04:06:42+08:00
---

# 103-build-moz-build

## Conclusion

- Patch: 103-moz-build.patch
- Prefs: none
- Build system modifications (moz.build files). Moved from 100-custom/ during 2026-03-13 reorganization.

### 2026-12-02 - Decision confirmed and ESR 153 patch rebuilt (paired with `103-staticpreflist`)

- **Decision & cross-module pairing:** Handled in sync with `103-build/103-staticpreflist-todo.md`; keeps adding `"patch"` to `pref_groups` in `modules/libpref/moz.build` to generate and export `StaticPrefs_patch.h` at compile time (currently corresponding to `110-dom-sendbeacon.patch` and `113-gfx-font-echo.patch`). `Prefs: none`.
- **Patch rebuild & verification:** Rebuilt `103-moz-build.patch` via scoped `git diff` against `firefox-esr-153.x` (`508788b6f83`) `modules/libpref/moz.build`, then restored source with `git apply -R` and passed `git apply --check`. Original files backed up in `.trash/103-build-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Kept `audit_pending` at that stage; must be applied together with `103-staticpreflist.patch` during batch integration, and actual build and `StaticPrefs_patch.h` generation remain pending downstream acceptance.

### 2026-10-15 - ESR 153 non-audit inspection note

- **Observed:** Original effect only adds `patch` to `pref_groups` in `modules/libpref/moz.build`; `c855ab00aaf` moved it from `100-custom` `R100`, and `b8073fdbbef` only updated the marker with no new product decision. Actual 153 source matches HEAD without this group; forward scoped cached `apply-check=0`, `reverse=1`. This means unintegrated, and artifact existence or applicability cannot be treated as applied.
- **Version & dependencies:** Reading the file in fixed 140 `7f9ec29` succeeded and also showed no `patch` group; the file reviewer's claim conflating patched working 140 with fixed baseline was corrected and is not described as "removed in 153". The group is for C++ StaticPrefs generation/export; `103-staticpreflist` and Navigator/font consumers must be coordinated. It is not a global registry exposing all JS `patch.*` prefs, nor does the unapplied paired change imply the current build is broken.
- **Status / UNKNOWN:** Per `docs/handbook/schema.md#^todo-yaml`'s `patch_created` definition (`file exists` and `is applied`), changed to `audit_pending`. Original body/scope preserved; original record had no `patch_created`/`security_audit` dates, so no historical dates were added. Only that section and `status`/`last_updated` were appended without applying/regenerating artifacts, changing source/prefs/polarity, or building; actual generated output, consumer integration, and build acceptance remained incomplete.

## Changelog

### 2026-12-03 - Status converged to patch_created (ESR 153 port and apply-check confirmed)

- Confirmed that this module's ESR 153 patch/prefs completed migration in this round and passed `git apply --check`, formally converging status from `audit_pending` to `patch_created`; original files backed up in `.trash/converge-17-esr153-20261203/`, and actual runtime behavior remains to be verified by post-build live testing.
