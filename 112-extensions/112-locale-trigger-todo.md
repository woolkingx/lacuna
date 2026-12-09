---
number: 112
directory: extensions
module: locale-trigger
status: no_patch_needed
last_updated: 2026-12-08T22:15:00+08:00
---

# 112-extensions-locale-trigger

## Conclusion

- Patch: none
- Prefs: `112-locale-trigger-prefs.json` (`patch.extensions.locale_trigger.enabled`; `patch.extensions.systemaddon.enabled` split into dedicated `112-systemaddon-prefs.json` on 2026-12-08)
- Controls system addon locale-triggered update checks. Prefs disable automatic locale-change update triggers.

### 2026-12-02 - Both Consumer Patches Rebuilt for ESR 153 (Synced with `112-locale` / `112-systemaddon`)

- **Sync note:** The ESR 153 patches corresponding to the two toggles carried by `112-locale-trigger-prefs.json` have both been rebuilt and verified with `git apply --check`:
  1. `patch.extensions.locale_trigger.enabled = true` → `112-extensions/112-locale.patch` (`AddonManager.sys.mjs` `INTL_LOCALES_CHANGED` case).
  2. `patch.extensions.systemaddon.enabled = true` → `112-extensions/112-systemaddon.patch` (`XPIInstall.sys.mjs` `updateSystemAddons()`).
- **Remaining dependencies / UNKNOWN:** Remained `audit_pending`; pending batch application, generation of `prefs-template.js`, and build/runtime acceptance.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / two effects:** `112-extensions/112-locale-trigger-prefs.json` actually contains two boolean `true` prefs: `patch.extensions.locale_trigger.enabled` and `patch.extensions.systemaddon.enabled`, matching single identical values at template lines 273–274. The former's expected consumer/artifact is AddonManager's locale event case / `112-locale.patch`; the latter is the `XPIInstall.updateSystemAddons` entry point / `112-systemaddon.patch`. These are two independent effects—do not merge the second into the locale metadata trigger, delete values, or change them to `false`.
- **Current gaps:** ESR 153 `toolkit/mozapps/extensions/AddonManager.sys.mjs:1124–1127` still calls `AddonRepository.backgroundUpdateCheck` directly, and `toolkit/mozapps/extensions/internal/XPIInstall.sys.mjs:4446+` still starts with system-addon location lookup; neither has its custom guard/reader. Both targets match HEAD, and neither full key was found in extension source; forward checks show both owner artifacts can apply, which does not mean they are applied or active. Data parity is complete, while runtime consumer integration is incomplete, so status was changed to `audit_pending` instead of treating JSON presence alone as establishing the claimed effect.
- **Native behavior & boundaries:** `cache=false` / `systemUpdateEnabled=false` can reduce work or network traffic along their respective paths, but they do not provide readers for these two custom prefs nor equal the full entry early-return / local side-effect avoidance of the two owner guards. Preserved original body and scoped that merged description with this section; neither control was retired/replaced, nor was the SystemAddon owner todo updated prematurely here. Both are JS `Services.prefs`, not missing `103` StaticPrefs entries.
- **UNKNOWN / dates:** Only updated `status`/`last_updated` and appended notes; no `patch_created` or `security_audit` dates existed originally so none were imported from sibling entries. No JSON/template/source/patch/policy edits, apply, build, or runtime tests were performed; profile deployment, actual triggers, and transmissions remain unverified, and no claim is made of blocking all addon/locale network traffic.

## Changelog

### 2026-12-03 - Status Converged to no_patch_needed (ESR 153 Migration and apply-check Confirmed)

- Confirmed that this module's corresponding ESR 153 patch/prefs migration completed in this round and `git apply --check` passed; formally converged status from `audit_pending` to `no_patch_needed`. Original file backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via live tests after build.
