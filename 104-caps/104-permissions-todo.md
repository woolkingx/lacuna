---
number: 104
directory: caps
module: permissions
status: prefs_only
last_updated: 2026-10-15T14:49:36+08:00
---

# 104-caps-permissions

## Conclusion

- Patch: none
- Prefs: 104-permissions-prefs.json
- Permission defaults (camera, microphone, geolocation, notifications). Prefs restrict default permission grants. No source patch needed.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / Actual Scope:** The JSON only contains `permissions.manager.defaultsUrl` as an empty string, matching the single identical value at template line 193, rather than four `permissions.default.*` deny keys. ESR 153 `extensions/permissions/PermissionManager.cpp:4043–4050` reads this pref; an empty value returns `nullptr` before creating a URI/channel, so it indeed does not read the built-in origin permission list. No ESR 153 migration gap requiring a new source patch was found.
- **Original Text Qualification:** The four native defaults at `firefox.js:976–982` remain `0`; `browser/modules/SitePermissions.sys.mjs:159,402–413` separately reads per-type defaults, where `0` in `netwerk/base/nsIPermissionManager.idl:40–62` means `UNKNOWN`/prompt, not `1` (allow) or `2` (deny). The original summary mentioning camera/microphone/geo/notifications cannot be taken as evidence that global deny is configured, nor does it authorize adding four deny values. Built-in `browser/app/permissions` actually consists of UITour/install/remote-troubleshooting/autoplay origin entries, whose HTTPS data items are not evidence of requests being sent.
- **Conclusion / UNKNOWN:** Keep `prefs_only` and the original body; the actual effect of restricting the default list via prefs-only still holds. Existing explicit DB grants, user/OS prompts, and individual API paths are not revoked or globally disabled by this pref. Do not change to `audit_pending` due to the absence of an unauthorized global deny. Only this section and `last_updated` were appended; no `patch_created`/`security_audit` dates existed originally, so none are added. No source/pref/policy files were modified, and actual profile/package/OS and runtime outcomes remain untested; source reader verification must not be treated as proof covering all permissions or all network traffic.
