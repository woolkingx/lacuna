---
number: 121
directory: media
module: gmp
status: patch_created
patch_file: 121-gmp.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-01-11
security_audit: 2026-01-03
---

# 121-media-gmp

## Conclusion

- Patch: 121-gmp.patch
- Prefs: none
- GMP (Gecko Media Plugins) auto-downloads Widevine/OpenH264 from Mozilla/Google servers at startup and on timer. Native prefs can disable entirely, but patch adds granular control: users can keep DRM enabled locally while blocking network updates. Three user modes: strict privacy (all off, default), local DRM (no updates), full DRM (updates enabled).

## Changelog

### 2026-12-03 - Converged status to patch_created (ESR 153 migration and apply-check confirmed)

- Confirmed that the ESR 153 patch and prefs for this module completed migration in this round and passed `git apply --check`, formally converging the status from `audit_pending` to `patch_created`; original files backed up in `.trash/converge-17-esr153-20261203/`, with actual runtime behavior pending post-build live test verification.

### 2026-12-02 - Decision confirmed and patch rebuilt for ESR 153 (pending follow-up live test)

- **Decision and Prefs:** Retained the original three modes (strict all-off default / local DRM / full DRM) and the `GMPInstallManager.sys.mjs` `checkForAddons()` early-return contract of `{ usedFallback: true, addons: [] }`. The actual prefs owner is `121-media/121-media-prefs.json` (`patch.media.gmp.enabled = true`, native EME / GMP / update default `false`), kept unchanged.
- **ESR 153 patch rebuild and verification:** Temporarily applied to `firefox-esr-153.x` (`508788b6f83`) `toolkit/modules/GMPInstallManager.sys.mjs` and rebuilt `121-gmp.patch` from a scoped `git diff` (zero `diff --check` errors, aligned to ESR 153 blob index and line numbers), then reverted the source with `git apply -R` (SHA256 `dfb5d8ef9c43d5f37ba825ca1aaf27366a2fb505b776410cde063cbbfb5869a6` matched) and passed `git apply --check` (exit 0). Original files backed up in `.trash/121-gmp-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Status remains `audit_pending`; not yet applied and built, so the three modes (strict / local DRM / full DRM), actual CDM, and network behavior await post-integration live-test acceptance.

### 2026-01-11 - Patch created

- Audit: automatic background downloads violate user-click principle
- Strategy: pref-gated network control in GMPProvider/GMPInstallManager
- Priority: MEDIUM-LOW (native prefs provide basic protection)

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / actual artifact and data:** `121-gmp.patch` has only a single hunk in `checkForAddons` of `toolkit/modules/GMPInstallManager.sys.mjs`, with no separate `GMPProvider` hunk; the earlier changelog mentioning a two-module strategy does not mean both files were modified. The actual data owner is `121-media-prefs.json` (not a nonexistent `gmp-prefs`), with custom `patch.media.gmp.enabled=true` matching template342 and native EME / GMP / update in the original all-off configuration; the three modes are the original design goals, not three delivered/tested profiles.
- **Application / return contract:** 153 Manager source equals HEAD, with no custom guard at lines 283–295; after parent re-verification and main correction, exact cached forward check=0 and reverse=1—do not treat applicable as already applied. The artifact returns early after the existing `_deferred` busy-call validation and before creating `deferred`, fetching URL/metadata, or the Chromium adjustment at line 374, preserving the original validation. Returning `{usedFallback:true, addons:[]}` asynchronously matches the shape of the immediately following native update-disabled branch, which both `res.addons.find` at `GMPProvider.sys.mjs:430` and destructure/filter at `Manager:592` can consume; this is not evidence of having read a fallback dump or having a usable CDM. `Manager` around line 593 still calls `updateLastCheck`, so this mock does not promise zero local side effects, instant mode switching, or cancellation of prior in-flight requests.
- **Native and three-mode preservation:** The correct native key is `media.gmp-manager.updateEnabled` (`GMPUtils.sys.mjs:188`), not `extensions.update.enabled`. When false, it already returns at `Manager:290`, so one cannot claim enabling DRM will bypass it to hit Chromium; however, the custom independent block still serves its original purpose when native updates are allowed, and cannot be replaced or retired (along with the other two modes) by the strict all-off default. The EME/timer flow at `Provider:570` still goes through the central check. Local DRM requires an actual valid installed CDM and native enable conditions; full DRM requires custom=false, native updates allowed, and the plugin enabled. Keep all three goals (all-disabled / local no-update / full update) and all existing values; do not create extra presets, download CDMs, or claim license requests or all OS network traffic are blocked.
- **Status / dates / UNKNOWN:** fixed140 `checkForAddons` also lacks custom (working patched140 has it elsewhere), so do not claim upstream 153 removed it. Changed to `audit_pending` per schema exists and applied, preserving f78d full original body/changelog, `patch_created:2026-01-11`, and `security_audit:2026-01-03` (the latter does not represent a new 153 audit). Only updated `status`/`last_updated` and appended this section; JS-only with no 103 StaticPrefs dependency. No source/patch/pref/policy changes and no apply/build/runtime tests performed; actual deployment of the three modes, local CDM availability, and network traffic remain unverified.
