---
number: 112
directory: extensions
module: extensions
status: prefs_only
last_updated: 2026-10-15T15:29:00+08:00
---

# 112-extensions

## Conclusion

- Patch: none
- Prefs: 112-extensions-prefs.json
- Extension system prefs (update checking, signature enforcement, etc). No source patch needed.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / 11-key coverage:** All 11 `false` values in JSON match the template's single identical boolean values with no value modifications. The two autofill enabled readers are actually in `toolkit/components/formautofill/FormAutofill.sys.mjs:17,25,247,262`, not the old `browser/extensions` subtree. `toolkit/mozapps/extensions/AddonManager.sys.mjs` still reads the update / `autoUpdateDefault` / system-update controls; `toolkit/mozapps/extensions/internal/AddonRepository.sys.mjs:604` returns early when cache is disabled. Background check and per-addon default are not the same layer; manual update in `toolkit/mozapps/extensions/content/aboutaddons-utils.mjs:664` still uses the `USER_REQUESTED` reason, so disabling auto-update must not be documented as blocking manual updates.
- **UI / API eligibility:** The abuse-report reader is in `toolkit/mozapps/extensions/content/aboutaddons-utils.mjs:32,517`, and the native recommendations UI reader is in `toolkit/mozapps/extensions/content/aboutaddons.mjs:33,93`; this does not claim completion for any separate about:addons custom guard or blocklist implementation. Setting `privacy.resistFingerprinting.block_mozAddonManager=false` in `toolkit/mozapps/extensions/AddonManagerWebAPI.cpp:37+` leaves this API block disabled while remaining constrained by HTTPS / host / principal gates—it is not evidence of unrestricted arbitrary-site API access or an active fingerprinting defense.
- **Signing build conditions:** `toolkit/mozapps/extensions/internal/AddonSettings.sys.mjs:33–48` branches between `MOZ_REQUIRE_SIGNING` enforcement and readable-pref mode; `false` cannot be claimed effective across all official builds. Observed `version_display=153.4.0esr`, ESR default in `toolkit/moz.configure:2036+` does not force signing, and project mozconfig exports an empty `MOZ_REQUIRE_SIGNING` alongside existing unsigned scopes; this supports the original configuration intent, not proof of tested build artifact `AppConstants` or that arbitrary unsigned addons can be installed.
- **Conclusion / UNKNOWN:** Preserved `prefs_only` and original `f78d` body, appending only this section and updating `last_updated`; no `patch_created` or `security_audit` dates existed originally so none were added. No concrete ESR 153 reader gaps were found in this existing 11-key scope, and pending `aboutaddons`/`blocklist` items do not automatically invalidate these native values. No source/pref/policy edits, builds, or runtime tests were performed; actual profile/build overrides and manual-install outcomes remain unknown, and no guarantee is made of blocking all addon network traffic or full OS-level security.
