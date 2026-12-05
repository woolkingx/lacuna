---
number: 137
directory: storage
module: places
status: no_patch_needed
last_updated: 2026-10-15T17:15:56+08:00
security_audit: 2026-01-03
---

# 137-storage-places

## Conclusion

- Patch: none
- Prefs: none
- Places is a local SQLite database. All network behavior is user-triggered (speculative connect on click, favicon on page load, sync on explicit login). `browser.places.speculativeConnect.enabled = false` covers the one configurable case. Taskbar favicon and sync handled by other modules. No patch needed.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / Local and pref mapping:** `toolkit/components/places/Database.h:19-21` still uses `places.sqlite`/`favicons.sqlite`; `History.sys.mjs:137-164` fetch uses `promiseDBConnection`, not HTTP fetch. Own module has no prefs/patch, while existing browser JSON/template `browser.places.speculativeConnect.enabled=false` actually overrides `firefox.js:1542` native `true`—do not conflate with native default also being `false`.
- **Live gate / entrypoints:** `browser/components/places/PlacesUIUtils.sys.mjs:1657-1678` returns early when `false`, before `Services.io.speculativeConnect`; its `url.startsWith('http')` is a literal prefix check—do not claim strict scheme validation. The `mousedown` helper at 1688-1697 is used by `browser/components/places/content/browserPlacesViews.js:1857/2224/2488`; fixed140 has the same gate shape. Actual inspected 153 sources match HEAD, and this entry established no concrete evidence of autonomous startup requests bypassing this `false` gate.
- **Favicon / startup boundary:** `PlacesUIUtils.sys.mjs:1702+` uses `cached-favicon`/`default`; `PageIconProtocolHandler.cpp:123+` default channel sources `nsIFaviconService.idl:197` `chrome://global/skin/icons/defaultFavicon.svg`. `RemoteStream`/remote channel can refer to IPC and cannot be treated as an internet request; local cache/recording or metric cannot directly be treated as upload. Startup packaged chrome/file bookmark restore and data-URI favicon handling were checked with bounds in `102-bookmarks`, without claiming all caller-supplied URL I/O is uniformly local.
- **Preserve original Goal / division of work:** Original text explicitly assigns Taskbar and Sync to other modules; authenticated Sync can continue in background on startup/idle/wake/timers, so explicit login does not mean every packet occurs only once at login. This capability is not an owned Places gap for this entry or proof of actual traffic; `134-sync`/`identity` still have pending coverage, so do not downgrade automatically due to sibling pending or claim full shutdown for them. P1/P2 preserve explicit page/bookmark UI and manual behavior without adding a whole-network blocking policy.
- **Status / UNKNOWN:** Retained bounded `no_patch_needed` after verification by the fixed trio and parent, leaving original Goal, full `f78d` text, and `security_audit: 2026-01-03` unchanged; only updated `last_updated` and appended this section. Did not modify source/prefs/patch/siblings, build, or run runtime tests; actual profile/restored context/OS/system-wide network results remain UNKNOWN—do not claim all favicon/Sync/page activity is network-free or full product acceptance.
