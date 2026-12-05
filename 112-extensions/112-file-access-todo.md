---
number: 112
directory: extensions
module: file-access
status: prefs_only
patch_file: none
last_updated: 2026-12-03T00:06:21+08:00
---

# 112-extensions-file-access

## Conclusion

- **Issue:** Changes in Firefox ESR 153 regarding user consent and permission gates for WebExtension access to `file:` URLs.
- **Category:** This is extension local-file permission behavior, not a new background service or general extension update/blocklist functionality.
- **Current state:** `audit_pending`; only establishes a work item for deeper behavioral analysis, with no permission or source modifications made yet.
- **Initial principle:** Preserve explicit user-granted local file access; do not allow extensions to implicitly gain `file:` access solely through ordinary host permissions.
- **Source boundary:** Keep upstream `requireOptIn`/`WebExtensionPolicy` behavior for now; if Lacuna is later found to require stricter control, propose a dedicated gate separately.

## Analysis scope

- Compare `WebExtensionPolicy.cpp` between ESR 140 and ESR 153: `FileSchemeAllowed`, `CanAccessURI`, and related permission flows.
- **140→153 pref migration note:** verify the new `extensions.webextensions.fileSchemeAccess.requireOptIn` gate separately from ordinary host permission, policy, and `file:` path restrictions.
- Inspect extension schemas, manifest host permissions, `file:` opt-in/management UI, and lock/policy precedence.
- Inventory differences across extension types, private browsing, and temporary/system/builtin extensions.
- Verify when user consent is established, how it is revoked, whether it persists across profile/portable profile, and behavior on extension reload/restart.
- Distinguish reading local files, injecting content scripts, downloads/uploads, clipboard, and network requests rather than conflating them into a single "file access".
- Investigate defaults, locks, policies, or source patches in other reference projects; a non-match does not imply absence project-wide.
- Map source permission gates, effective user state, and runtime behavior, preserving `Observed / Inferred / UNKNOWN`.

## Decision boundary

- Do not remove extension functionality simply because `file:` APIs exist.
- Do not equate ordinary host permissions with `file:` permissions.
- Do not add prefs, locks, or source patches before behavioral analysis is complete.
- If upstream explicit opt-in already satisfies the Lacuna product goal, prefer keeping it; if a bypass exists, create a custom source gate targeting that bypass.

## Acceptance

- Able to explain actual permission differences from ESR 140 to 153 and all major caller/policy paths.
- Able to distinguish default, user grant, locked policy, temporary extension, and runtime result.
- Able to answer how permission state is persisted, revoked, and handled across restarts in a portable profile.
- Do not claim extensions can or cannot access local files, and do not modify implementation before completion.

## Changelog

### 2026-12-03 - Decision Confirmed to Retain Native Opt-in and Same-Origin Protection (Closed as prefs_only)

- **Owner decision:** ESR 153 native `extensions.webextensions.fileSchemeAccess.requireOptIn = true` (`WebExtensionPolicy::FileSchemeAllowed` / `MozDocumentMatcher`) already requires explicit user consent, so no extra source patch is needed (`Patch: none`). Created `112-extensions/112-file-access-prefs.json` explicitly locking `extensions.webextensions.fileSchemeAccess.requireOptIn: true` and `security.fileuri.strict_origin_policy: true` (verified ESR 153 does not have Tor-specific `network.file.disable_unc_paths`/`path_blacklist`, so invalid keys were not written). Original files backed up in `.trash/112-file-access-esr153-20261203/`.
- **Status & pending verification:** Closed as `prefs_only`; pending batch generation of `prefs-template.js`, build, and live testing of the `file:` opt-in toggle and consent persistence under a portable profile.

### 2026-10-14 - Added file access behavior audit

- Added a dedicated todo for deeper analysis of WebExtension `file:` access permission behavior.
- Recorded the principle of preserving explicit user consent while rejecting implicit access through ordinary host permission.
- Deferred any implementation until the permission and runtime behavior audit is complete.
