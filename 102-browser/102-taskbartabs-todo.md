---
number: 102
directory: browser
module: taskbartabs
status: no_patch_needed
patch_file: none
last_updated: 2026-12-03T01:12:13+08:00
---

# 102-browser-taskbartabs

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-taskbartabs-research-report.md`](../docs/report/2026-10-26-esr-153-102-taskbartabs-research-report.md)

- Patch: none (former `102-taskbartabs.patch` retired and moved to `.trash/102-taskbartabs-esr153-20261203/`)
- Prefs: none (Note: legacy `patch.browser.taskbar.previews.favicon.network` in `102-browser-prefs.json` will be cleaned up during the `102-browser` audit)
- **Decision**: `no_patch_needed`. ESR 153 native `nsCachedFaviconProtocolHandler.cpp` already reads cached icons only from the local Places SQLite DB and falls back to the local `chrome://` default icon on failure without issuing additional HTTP network requests, and the `tabbrowser` entrypoint only accepts local/trusted schemes. The former `102-taskbartabs.patch` called the removed `getFaviconDataForPage` (D1) and passed the wrong icon URI (D2), which actually broke local cached icon display; removing it restores normal site cache hits and the zero-extra-network principle.

## Changelog

### 2026-12-03 - Decision changed to no_patch_needed (retired broken patch, restored native local cache)

- Per owner decision, adopted `no_patch_needed`: confirmed native `nsCachedFaviconProtocolHandler` (ESR 153) already reads only from the local Places DB / local `defaultFavicon` without issuing fallback network requests; the former `102-taskbartabs.patch` caused cache degradation to default icons by calling removed `getFaviconDataForPage` (D1) and mismatching icon/page keys (D2).
- Restored `firefox-esr-153.x/browser/modules/WindowsPreviewPerTab.sys.mjs` to clean upstream state via `git apply -R`, and moved the former `102-taskbartabs.patch` and previous todo backup into `.trash/102-taskbartabs-esr153-20261203/`.
- Retained `patch.browser.taskbar.previews.favicon.network` in `102-browser-prefs.json` for removal during the `102-browser` module audit; Windows taskbar preview cache hits remain to be verified by post-build live testing.

### 2026-01-03 - Initial audit and patch

- Strategy: cache self-contained (no network fetch for favicons)

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed:** Restored the final 140 todo body (f78d). Currently the 153 patch exists and is applied; source/patch byte equality, forward scoped HEAD index apply-check, edited-source reverse check, and diff check PASS. Original `Prefs: none` is preserved as history; `102-browser-prefs.json`/generated template actually have the same boolean `true`. Current `blockNetwork=true` matches the 7eb7dbf protection-enabled decision; the old 140 patch interpreted `true=allowNetwork`, so identical effective behavior across both versions cannot be claimed.
- **Unfinished cache API contract:** `convertFaviconToDataURI` in `browser/modules/WindowsPreviewPerTab.sys.mjs` still calls `getFaviconDataForPage`; neither fixed140 nor 153 `toolkit/components/places/nsIFaviconService.idl` has this callback API, having instead Promise `getFaviconForPage`. `PlacesUtils.sys.mjs` binds directly to this service and provides no legacy name alias. Thus this cache branch returns `null`/default favicon via `catch` and cannot serve as evidence of working cache-hit functionality; this is an inherited incompatibility, not an API removed only in 153.
- **Key / scope:** `updateFavicon` first wraps `aIconURL` with `getFaviconLinkForIcon`; `nsFaviconService.cpp` prepends the `cached-favicon` prefix to the ICON spec. Stripping the prefix does not guarantee obtaining the PAGE URI required by `getFaviconForPage`, so the method name cannot simply be changed blindly. Local/data icon paths still work, not all icons are proven broken, and no network requests were observed.
- **Status conclusion / UNKNOWN:** Fixed team and parent changed `patch_created` -> `audit_pending`, preserving original goal/rules/body and `patch_created` date; what remains is valid cache lookup / callback-data contract and self-contained cache-hit functional verification. This round did not modify source/patch or add pref/global favicon policy. Windows build/runtime callback/decoding/profile/network outcomes are unknown, and mechanical checks are insufficient to claim UI/privacy outcomes pass.
