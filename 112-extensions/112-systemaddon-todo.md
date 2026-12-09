---
number: 112
directory: extensions
module: systemaddon
status: patch_created
patch_file: 112-systemaddon.patch
last_updated: 2026-12-08T22:15:00+08:00
patch_created: 2026-01-11
---

# 112-extensions-systemaddon

## Conclusion

- Patch: 112-systemaddon.patch
- Prefs: `112-systemaddon-prefs.json` (`patch.extensions.systemaddon.enabled = true`, split from `112-locale-trigger-prefs.json` on 2026-12-08)
- System addons auto-update from Mozilla servers without user action. Patch intercepts XPIInstall system addon update mechanism to prevent background downloads.

### 2026-12-02 - Decision Confirmed and Patch Rebuilt for ESR 153

- **Decision & Prefs:** Kept the early-return guard at the `XPIInstall.updateSystemAddons()` entry point (returning resolved `undefined`), with `patch.extensions.systemaddon.enabled = true` carried by `112-extensions/112-locale-trigger-prefs.json` (paired with `extensions.systemAddon.update.enabled = false` in `112-extensions-prefs.json`).
- **ESR 153 patch rebuild & verification:** Rebuilt `112-systemaddon.patch` from scoped `git diff` (`diff --check` clean) against `firefox-esr-153.x` (`508788b6f83`) `toolkit/mozapps/extensions/internal/XPIInstall.sys.mjs` (aligned to ESR 153 blob index and line numbers), then reverted source with `git apply -R` (SHA256 `e002d26ed8e4c9e77bca2efddca2b8c6b99d0a9eed6468d93979faf7ab24e3e4` matched) and passed `git apply --check` (exit 0). Original file backed up in `.trash/112-systemaddon-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Remained `audit_pending`; not yet applied or built, and runtime/set preservation and network behavior remain pending subsequent integration and acceptance.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / full entry effect:** The artifact returns early at the very beginning of `async updateSystemAddons` based on `patch.extensions.systemaddon.enabled` (default `true`); `locale-trigger` JSON and template line 274 are `true`. When `true`, it skips location lookup / safe-mode check / URL formatting / cleanup / metadata fetch / copy-download / `installAddonSet` as a whole; `false` runs the full native operation, not narrowing to a single-network-call guard.
- **Application / contract:** ESR 153 `toolkit/mozapps/extensions/internal/XPIInstall.sys.mjs:4446–4609` was read in full, matches HEAD, and has no custom guard; forward scoped cached apply-check=0, reverse=1. A bare `return` in an `async` function resolves to `undefined`, compatible with the return-wrapper in `toolkit/mozapps/extensions/internal/XPIProvider.sys.mjs:3651–3655` and AddonManager `await` callers rather than fabricating a return object/success payload.
- **Native mitigation & activation:** `systemUpdateEnabled` in `toolkit/mozapps/extensions/AddonManager.sys.mjs:1354–1361,1438–1445` already skips known normal background callers under the current native `false` setting. Production search found only that caller/wrapper/comment with no active bypass and no observed transmissions; network capability in the method is not documented as guaranteed download. However, this is not equivalent to integrating the custom whole-entry guard, nor can the local side effects it skips be removed.
- **Status / history / UNKNOWN:** The `fixed140` baseline had no guard while `patched working140` did; this is a project effect pending integration in 153, not claimed as newly deleted by upstream 153. JS-only `Services.prefs` has no `103` StaticPrefs dependency; per schema (exists and unapplied), updated status to `audit_pending`. Preserved original `f78d` body and `patch_created: 2026-01-11`, with no `security_audit` added; only appended notes and updated `status`/`last_updated`, with no source/patch/pref/policy edits or apply/build/runtime tests. This does not decide packaged addon mounting, general manual install/update, or shutdown policy; actual profile/systemaddon location/network outcomes remain unverified.

## Changelog

### 2026-12-03 - Status Converged to patch_created (ESR 153 Migration and apply-check Confirmed)

- Confirmed that this module's corresponding ESR 153 patch/prefs migration completed in this round and `git apply --check` passed; formally converged status from `audit_pending` to `patch_created`. Original file backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via live tests after build.
