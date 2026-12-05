---
number: 102
directory: browser
module: topsites
status: patch_created
patch_file: 102-topsites.patch
last_updated: 2026-12-03T01:40:25+08:00
patch_created: 2026-01-03
patch_updated: 2026-10-30
security_audit: 2026-01-03
---

# 102-browser-topsites

## 2026-10-30 ESR 153 patch and caller contract

- Preserved the existing true/missing guards where `_getRemoteConfig()` returns `[]` and `tippyTop` returns `null`; `getSite()` now returns the original "no result" `null` when `tippyTop` is `null`, avoiding the previous artifact's `null.get()`. When `false`, the native RS client is still obtained; prefs are unchanged.
- `102-topsites.patch` and the temporary 153 source diff are byte-identical; source syntax/whitespace and post-restore `git apply --check` pass. Source has been restored byte-for-byte and is not yet applied globally. Old artifact and source snapshot are in `.trash/topsites153-20261030-BL4nFQ3y/`.
- This does not imply that the separate `TopSitesFeed`/Contile, other direct fetches, or runtime/network behavior are controlled; `audit_pending` was kept at the time, with manual live and product acceptance pending.

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-topsites-research-report.md`](../docs/report/2026-10-26-esr-153-102-topsites-research-report.md)

- Patch: 102-topsites.patch
- Prefs: none
- Top Sites fetches site data from RemoteSettings CDN (fixed URL). Native prefs cannot cover all network paths. Patch disables centralized collection at source.

## Changelog

### 2026-12-03 - Closed as patch_created (confirmed ESR 153 patch and caller contract in place)

- Confirmed `102-topsites.patch` (rebuilt `2026-10-30`, containing `_getRemoteConfig()` returning `[]`, `tippyTop` returning `null`, and the `getSite()` null-guard) passes `git apply --check`, and `102-browser-prefs.json` already sets `patch.browser.topsites.enabled: true`, `browser.topsites.useRemoteSetting: false`, and `browser.topsites.contile.endpoint: ""`.
- Closed as `patch_created`; `browser/extensions/newtab/lib/TopSitesFeed.sys.mjs` belongs to `102-newtab` for independent auditing, and actual zero-RemoteSettings connectivity remains to be verified by post-build live testing.
- Original files backed up in `.trash/102-topsites-esr153-20261203/`.

### 2026-01-03 - Initial audit and patch

- Multiple network exit points identified; native prefs insufficient
- Strategy: disable centralized collection (consistent with region/newtab approach)

### 2026-10-15 - ESR 153 non-audit inspection note

- **Observed / Incomplete:** Both hunks of the original artifact were retained: `_getRemoteConfig` returning `[]` early and `FaviconProvider.tippyTop` returning `null` early; the latest `b807` only changed comment branding. 153 `browser/components/topsites/TopSites.sys.mjs` matches HEAD with neither guard applied; forward scoped HEAD index `apply-check` PASS, reverse check FAIL. Therefore, the patch file being applicable does not mean original source enforcement is complete; native `useRemoteSetting=false` / Contile / sponsored controls do not replace the original decision.
- **Caller contract:** `_getRemoteConfig`'s `[]` matches subsequent iteration, but `getSite` immediately calls `this.tippyTop.get(...)`, which fails on that conditional path when the artifact returns `null`. Both fixed 140 and 153 share the same caller; this is an inherited return-contract issue rather than a new 153 API change, so a forward PASS cannot justify blind application as complete.
- **Pref / Relations:** Original `Prefs: none` is preserved for history; `102-browser-prefs.json` / template actually registers `patch.browser.topsites.enabled=true`. Another set of RemoteSettings/Contile entry points in `browser/extensions/newtab/lib/TopSitesFeed.sys.mjs` exists in both versions, and native controls have corresponding `false` settings; their activation and original coverage boundary are not assumed complete here, nor should discovering a neighboring service cause ad-hoc hunk additions or goal rewrites.
- **Status conclusion / UNKNOWN:** Fixed team and parent changed `patch_created` → `audit_pending` because source was not applied and the `null`/`.get` contract was unclosed. Original `f78d` goal/rules/body, `patch_created`, and `security_audit` dates were preserved, only appending that day's note and `last_updated`; no source/patch/pref edits were made. Actual feed/package/runtime/network outcomes are unknown, unbuilt and untested at runtime; no claim of global NewTab/URLbar zero-network behavior is made.
