---
number: 113
directory: gfx
module: font-echo
status: patch_created
patch_file: 113-gfx-font-echo.patch
last_updated: 2026-12-08T22:30:00+08:00
patch_created: 2026-03-12
patch_updated: 2026-12-08
---

# 113-gfx-font-echo

## Conclusion

- Patch: 113-gfx-font-echo.patch
- Prefs: 113-gfx-font-echo-prefs.json
- Handbook reference: [`handbook/fingerprint.md#113-gfx-font-echo`](../handbook/fingerprint.md#^patch-cross-ref) (current 12-font echo list temporarily preserved until P5b bundled lang packs land).
- Four-point font fingerprinting defense. "Echo + whitelist" strategy makes all font probe APIs return consistent, predictable results so every machine looks identical. No 27MB font bundle needed (unlike Tor Browser). Pref: `patch.privacy.font.echo.enabled` (true = echo defense active, per project doctrine `patch.* = true means patch in effect`).
- **2026-12-08 (Batch 4 `OPT-09`):** Added `gfxFcPlatformFontList::GetFontList()` override guard via shared `gfxPlatformFontList::AppendEchoFontList()` so Linux Fontconfig no longer bypasses the echo list; moved `FontFaceSet::Check()` echo guard after `FlushUserFontSet()` / `FindMatchingFontFaces()` / `if (aRv.Failed())` so invalid CSS font syntax fails spec-compliant; explicitly preserved `font.system.whitelist` per the 2026-12-02 owner CJK safeguard decision (`ApplyWhitelist()` fallback avoids hiding system CJK fonts before bundled lang packs land).
- **ESR 153 impact:** Rebased across five target files (`gfxPlatformFontList.{h,cpp}`, `gfxFcPlatformFontList.cpp`, `gfxUserFontSet.cpp`, `layout/style/FontFaceSet.cpp`).

## ESR 153 Re-audit

- Rebase each hunk against `gfxPlatformFontList.cpp`, `gfxUserFontSet.cpp`, and `layout/style/FontFaceSet.cpp`.
- Reconfirm the four-point echo behavior and polarity after upstream changes.
- Compare reference-project RFP/WebGL/font strategies as evidence only; do not copy their graphics policy automatically.
- Do not regenerate, rewrite, or mark the patch applied until source review and verification are complete.

## Patch Details

| Point | Target | Strategy | File |
|-------|--------|----------|------|
| 1 | `document.fonts.check()` | Return `true` only after CSS parsing/matching succeed (`!aRv.Failed()`) | `layout/style/FontFaceSet.cpp` |
| 2 | `GetFontList()` | Return fixed 12-font list (Windows DWrite & Linux Fontconfig) | `gfx/thebes/gfxPlatformFontList.{h,cpp}`, `gfx/thebes/gfxFcPlatformFontList.cpp` |
| 3 | `@font-face local()` | Fall back to Arial instead of missing font | `gfx/thebes/gfxUserFontSet.cpp` |
| 4 | `font.system.whitelist` | Built-in Firefox pref (no code change) | prefs-only |

Also adds "patch" pref group to `modules/libpref/moz.build` + `StaticPrefList.yaml`.

## Changelog

### 2026-12-03 - Status Converged to patch_created (ESR 153 Migration and apply-check Confirmed)

- Confirmed that this module's corresponding ESR 153 patch/prefs migration completed in this round and `git apply --check` passed; formally converged status from `audit_pending` to `patch_created`. Original file backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via live tests after build.

### 2026-12-02 - Decision Confirmed to Retain Echo Strategy and Rebuild ESR 153 Patch

- **Owner decision:** Retained the Echo approach (aiming for practical privacy rather than Tor-style full font bundling); `--enable-bundled-fonts` and Tor's `tighten-fonts` are not introduced in this round.
- **Pref handling:** Kept `113-gfx-font-echo-prefs.json` unchanged (`patch.privacy.font.echo.enabled = true`); `font.system.whitelist` is not changed to a Latin-only comma-separated list for now to avoid masking system Chinese fonts and causing missing glyphs on Chinese webpages before CJK fonts are bundled (preserving existing parse-fallback behavior and risk notes).
- **ESR 153 patch rebuild & verification:** Against the three target files in `firefox-esr-153.x` (`508788b6f83`):
  1. `gfx/thebes/gfxPlatformFontList.cpp` (`GetFontList` L1188): Aligned with `StaticPrefs_mathml.h` include and updated line numbers, preserving the fixed 12-font echo return.
  2. `gfx/thebes/gfxUserFontSet.cpp` (`DoLoadNextSrc` L467–471): Adapted to ESR 153's new signature `RefPtr<gfxFontEntry> fe` and `fontSet->GetFontVisibilityProvider()` (replacing the older raw pointer and `GetPresContext()`).
  3. `layout/style/FontFaceSet.cpp` (`FontFaceSet::Check` L166): Aligned with include order and updated line numbers, preserving early return `true`.
  - Rebuilt `113-gfx-font-echo.patch` from scoped `git diff` (`diff --check` clean), then reverted the three source files with `git apply -R` (SHA256 matched) and passed `git apply --check`. Original files backed up in `.trash/113-font-echo-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Remained `audit_pending`; compile-time dependencies on `103-staticpreflist` and `103-moz-build` (rebuilt in sync, pending application), and actual patch application, build, Canvas/text metrics, and CreepJS fingerprint results remain pending subsequent integration and acceptance.

### 2026-03-12 - Initial creation

- Four-point defense covering all known font fingerprinting vectors
- Zero maintenance cost, no font bundle required

### 2026-05-25 - Polarity fix (CRITICAL)

- All 3 sites used `if (!StaticPrefs::patch_privacy_font_echo_enabled())`, inverting project doctrine `patch.* = true means patch active`. With default `true`, defense was OFF on every install — Linux container looked protected only because no fonts were installed; Windows users were exposed to full OS font enumeration.
- Detected via `scripts/audit_pref_polarity.py` (new) after Windows real-machine fingerprint test showed font surface fully exposed.
- Flipped 3 guards (`!pref` → `pref`) in source, regenerated patch via `regenerate_patches.py`. Patch + source now consistent.
- Pending: rebuild + re-run CreepJS to confirm fonts hash stabilizes to a fixed value matching the 12-font echo list.

### 2026-10-14 - ESR 153 Font Echo re-audit required

- Recorded that the existing patch does not apply cleanly to ESR 153.
- Kept the anti-fingerprinting principle unchanged.
- Deferred patch regeneration until all target hunks and behavior are rechecked.
