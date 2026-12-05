---
number: 112
directory: extensions
module: locale
status: patch_created
patch_file: 112-locale.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-01-11
---

# 112-extensions-locale

## Conclusion

- Patch: 112-locale.patch
- Prefs: none
- AddonManager triggers network requests on INTL_LOCALES_CHANGED events to check for locale-specific extension updates. Patch intercepts this automatic trigger.

### 2026-12-02 - Decision Confirmed and Patch Rebuilt for ESR 153 (Synced with `112-locale-trigger`)

- **Decision & Prefs:** Kept the original early-return guard at the `AddonManager.sys.mjs` `INTL_LOCALES_CHANGED` entry point (intercepting directly before `AddonRepository.backgroundUpdateCheck()` to avoid repository enumeration and cache clearing); `patch.extensions.locale_trigger.enabled = true` is carried by `112-extensions/112-locale-trigger-prefs.json` and noted in sync with `112-locale-trigger-todo.md`.
- **ESR 153 patch rebuild & verification:** Inspected ESR 153 `toolkit/mozapps/extensions/` and confirmed no other `INTL_LOCALES_CHANGED` or uncovered production `backgroundUpdateCheck()` callers exist. Rebuilt `112-locale.patch` from scoped `git diff` (`diff --check` clean) against `firefox-esr-153.x` (`508788b6f83`) `toolkit/mozapps/extensions/AddonManager.sys.mjs` (aligned to ESR 153 blob index and line numbers), then reverted source with `git apply -R` (SHA256 `b0693d36b3b954fa456b5d8c3161623277955d1ea8ef0f1a9fec88870b42b3d6` matched) and passed `git apply --check` (exit 0). Original file backed up in `.trash/112-locale-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Remained `audit_pending`; not yet applied or built, and runtime/cache and network behavior remain pending subsequent integration and acceptance.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / single-case effect:** The artifact only performs an early return on `patch.extensions.locale_trigger.enabled` (default `true`) inside AddonManager's `INTL_LOCALES_CHANGED` branch directly before `AddonRepository.backgroundUpdateCheck`; `false` allows the original trigger, with no persistent native write. Related `112-extensions/112-locale-trigger-prefs.json` and template line 273 are `true`; that JSON also contains the SystemAddon value, whose effect is not expanded in this hunk. ESR 153 `toolkit/mozapps/extensions/AddonManager.sys.mjs` matches HEAD, registering the observer at line 746 and still calling directly at lines 1124–1127 without a guard; forward scoped cached apply-check=0, reverse=1. A build is not required to know whether it is applied; it is observed unapplied here.
- **Native mitigation non-equivalence:** This job in `toolkit/mozapps/extensions/internal/AddonRepository.sys.mjs:650–703` is a metadata refresh, not a binary addon install. `extensions.update.enabled=false` controls a different AddonManager job and cannot prove this direct entry point is blocked; having `cache=false` clears local cache around lines 662–665 before returning, which reduces network traffic on this path, but still incurs enumeration/clearCache side effects that the original guard avoids. Retained full trigger interception rather than removing the original effect due to other `false` settings.
- **Boundaries / status:** The `fixed140` baseline likewise had no guard while `patched working140` did, so this is not described as newly removed in 153. The original single-topic guard does not alter manual updates, other locale observers, or remaining AddonManager topics, and does not imply all locale-related requests are blocked. This uses JS-only `Services.prefs` and does not require the `103` StaticPrefs group. Per schema (exists and unapplied), updated status to `audit_pending`, preserving original `f78d` body and `patch_created: 2026-01-11`; no `security_audit` existed originally so none was added.
- **UNKNOWN / changes in this pass:** Only appended this section and updated `status`/`last_updated`; no source/patch/pref/policy edits, builds, or runtime tests were performed; actual profile/cache/locale activation/network outcomes remain unverified. Reachable network capability in source is not documented as observed transmission, nor is the original goal narrowed to cache mitigation.

## Changelog

### 2026-12-03 - Status Converged to patch_created (ESR 153 Migration and apply-check Confirmed)

- Confirmed that this module's corresponding ESR 153 patch/prefs migration completed in this round and `git apply --check` passed; formally converged status from `audit_pending` to `patch_created`. Original file backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via live tests after build.
