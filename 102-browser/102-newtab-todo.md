---
number: 102
directory: browser
module: newtab
status: patch_created
patch_file: 102-newtab.patch
last_updated: 2026-12-05T21:50:00+08:00
patch_created: 2026-01-03
patch_updated: 2026-12-05
---

# 102-browser-newtab

## 2026-10-29 Shared RS attachment follow-up

- JS/CSS records in `RemoteRenderer.sys.mjs` use RS `attachments.download()`; the 134 attachment master guard was rolled back; if re-enabled in the future, it will affect this path. Missing data/fallback, errors, and New Tab UI retention must be verified under this New Tab owner against the existing renderer report.
- `RemoteRenderer` RS `.get()` uses the native `loadDumpIfNewer` default; once 134 forces `LOAD_DUMPS`, a newer packaged dump can replace the corresponding local RS collection. Renderer metadata/cache contracts must be verified without claiming collection replacement clears all New Tab data.
- 134 plans to wire the master guard into `Utils.shouldSkipRemoteActivity`, affecting shared JS RS poll/sync and the startup bundle on an empty DB; New Tab's RS consumers, local renderer data, and return contracts must be verified in this todo. This does not control direct `fetch()` or Rust client-local sync that bypass this gate.
- Direct `fetch()` paths such as Frecency Boost favicons differ from the RS attachment API; the existence of the 134 guard must not be used to claim these direct paths are controlled. Remains `audit_pending`; this note does not claim product acceptance.

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-newtab-research-report.md`](../docs/report/2026-10-26-esr-153-102-newtab-research-report.md)

- Patch: `102-newtab.patch` (rebuilt for ESR 153 to target `DiscoveryStreamFeed.sys.mjs` `fetchFromEndpoint()`, intercepting both regular `fetch` and `OHTTP`)
- Prefs: `102-newtab-prefs.json` (paired with `patch.browser.newtab.enabled: true` in `102-browser-prefs.json`)
- **Decision result:** `patch_created`. Following the principle of cutting off all New Tab network activity while retaining local behavior only:
  1. Rebuilt `102-newtab.patch` to move the `patch.browser.newtab.enabled` (fallback `true`) guard up to the `fetchFromEndpoint()` entry (after `if (!endpoint)`), blocking both direct `fetch` and `OHTTP` (`ObliviousHTTP.getOHTTPConfig`).
  2. Added `102-newtab-prefs.json` to disable all ESR 153 remote/telemetry/ads/personalization/weather/wallpaper/sports/messaging/attribution feeds, retaining only local New Tab UI and history/bookmark shortcuts (`feeds.system.topsites`, `feeds.places`, `feeds.prefs`).
  3. Regarding the `RemoteRenderer.sys.mjs` RS attachment noted on 2026-10-29 (for remotely pushed New Tab layouts), it is governed centrally with `134-remotesettings`; this module has already closed the relevant remote feed entrypoints at the source.

## Re-audit Scope

- Compare ESR 153 startup cache, component registry, Trainhop/Nimbus addon, remote renderer, wallpaper/topics/widgets, sponsor protection, and feed callers against the existing patch.
- **140→153 pref migration note:** older Activity Stream/Discoverystream, Pocket, Spocs, layout and feed prefs were removed or reorganized; new `nova`, `selfLoading`, sponsor-protection, image-proxy, wallpaper and trainhop prefs may create coverage gaps.
- Do not assume the old New Tab disable list covers the new pref family or remote/content callers.
- Verify whether any new entrypoint bypasses the existing `DiscoveryStreamFeed` gate or related prefs.
- Record each result as `Observed`, `Inferred`, or `UNKNOWN`.
- Only after re-audit may a new patch or patch revision be proposed; existing todos and patches are retained.

## Changelog

### 2026-12-05 - Skip Nimbus trainhop readiness wait when patch.browser.newtab.enabled is true

- Updated `102-newtab.patch` (`browser/modules/AboutNewTab.sys.mjs`) to resolve `NimbusFeatures.newtabTrainhop.ready()` immediately and skip `scheduleUpdateTrainhopAddonState()` when `patch.browser.newtab.enabled` is enabled, fixing blank `about:newtab` and missing `about:preferences#home` settings when Normandy/Nimbus is disabled.
- Verified via Marionette (`customizeBtn: True`, `searchBox: True`, `topSites: True`, `feedCount: 25`, `hasAboutPrefsFeed: True`).

### 2026-12-03 - Rebuilt 102-newtab.patch (with OHTTP) and completed 102-newtab-prefs.json to cut off all remote feeds (closed as patch_created)

- Per owner decision ("cut off all New Tab networking, keep local behavior only"), rebuilt `102-newtab.patch` for ESR 153 `DiscoveryStreamFeed.sys.mjs` `fetchFromEndpoint()` (`L432`) to `return null;` immediately when `patch.browser.newtab.enabled` is `true`, blocking both direct `fetch` and `OHTTP`.
- Created `102-newtab-prefs.json` to disable all new and existing ESR 153 remote/ad/telemetry/personalization/weather/wallpaper/sports/messaging/attribution feeds (retaining local UI and history/bookmark shortcuts).
- Original files backed up in `.trash/102-newtab-esr153-20261203/`; verified `sha256` restoration consistency and `git apply --check` pass, while actual zero-connection behavior remains to be verified by post-build live tests.

### 2026-10-14 - Re-audit required after ESR 153 New Tab changes

- Kept the existing New Tab privacy principle unchanged.
- Changed lifecycle state to `audit_pending` because upstream architecture and feature surfaces changed materially.
- Required coverage re-verification before altering `102-newtab.patch`.

### 2026-01-03 - Initial audit and patch

- Audit result: patch needed (automatic CDN fetches without user action)
- Strategy: disable centralized collection
