---
number: 142
directory: toolkit
module: search
status: patch_created
patch_file: 142-toolkit-search.patch
last_updated: 2026-12-03T02:36:02+08:00
patch_created: 2026-03-12
patch_updated: 2026-10-30
---

# 142-toolkit-search

## 2026-10-30 ESR 153 patch port

- `142-toolkit-search.patch` ported the three original interceptions to 153 `SearchEngineSelector.sys.mjs`: when true/missing, filter to DDG engine and preserve metadata, override global defaults / clear specific defaults, and block configuration/overrides update callbacks; when false, take the native path. Filtering runs before writing to the Rust selector and does not alter user-added engines or prefs.
- Patch and temporary 153 source diff are byte-identical; source syntax/whitespace checks and post-revert `git apply --check` passed. Temporary source was reverted byte-for-byte and the patch is not yet applied globally; old artifact and source snapshot are in `.trash/search153-20261029-C2m0O2yi/`.
- This item does not substitute for 134 JS/Rust RS, icon attachment, actual manual search, or runtime/network verification; kept `audit_pending`, no product acceptance claimed.

## 2026-10-29 Shared RS attachment related todo

- `search-config-icons` in `ConfigSearchEngine.sys.mjs` uses local `attachments.get()`, and on missing/update can use `attachments.download()` at idle; the 134 attachment master guard was rolled back; if re-enabled in the future, it will affect this entry point. Must check missing icons, fallback, idle retry, engine metadata, and manual custom engine/search contracts under this search owner.
- `SearchEngineSelector` config/overrides `.get()` uses native `loadDumpIfNewer` defaults; after 134 forces `LOAD_DUMPS`, newer packaged dumps can replace the corresponding local RS collection. Must check selector/Rust state and local records, without claiming user-added custom engines were deleted.
- 134 plans to wire the existing master into `Utils.shouldSkipRemoteActivity` so JS RS startup bundle/poll/direct sync return early; this owner must verify local dumps for `search-config-v2`/overrides, empty results/`db.clear()`, and JS/Rust selector initialization. Even though source dumps are listed in `services/settings/dumps/main/moz.build`, this must not be treated as acceptance of actual packaging or manual search.
- The `SearchUtils.ENGINES_URLS` production URL hunk from 140 `134-utils.patch` has no same-named table in 153; 153 `SearchEngineSelector` uses JS RS clients for `search-config-v2`/overrides. The 153 scoped patch for 134 wires master into `Utils.shouldSkipRemoteActivity`, which if applied later will affect startup bundle/poll/direct sync for these clients; currently 153 source is reverted and unapplied; this is a 153 data-flow mapping, not an item-by-item equivalence to the old production/stage URL table. Original DDG/metadata/callbacks, manual engines, and 134 Rust coverage remain handled by their respective owners.
- Search config main data, icon attachments, and browser SERP categorization are distinct collections; the DDG filter or a single guard must not be used to claim the remaining paths are controlled. Kept `audit_pending`; this note does not claim product acceptance.

## Conclusion

- Patch: 142-toolkit-search.patch
- Prefs: 142-toolkit-search-prefs.json
- Filters search engine config to DuckDuckGo only when `patch.search.engines.enabled = false` (default). Three interception points in SearchEngineSelector.sys.mjs: (1) filter `_configuration` array to DDG + metadata records, (2) block `_onConfigurationUpdated`, (3) block `_onConfigurationOverridesUpdated`. Works with 134-utils.patch (blocks RS URLs) and 134-services-fallback.patch (forces local dumps). Users can still add custom engines via OpenSearch or extensions.

## Changelog

### 2026-12-03 - Closed as patch_created (fixed default DDG, preserved manual additions, no automatic online list fetch)

- Closed as `patch_created` per owner principles (fixed default engine, preserve OpenSearch / extension manual additions, no automatic online list fetching).
- Confirmed `142-toolkit-search.patch` (`2026-10-30` port of the three interceptions in ESR 153 `SearchEngineSelector.sys.mjs`) passed `git apply --check`, and `142-toolkit-search-prefs.json` already sets `patch.search.engines.enabled: true` (`true` enables filtering / blocking remote update callbacks).
- RemoteSettings `LOAD_DUMPS` and network blocking for `search-config-v2` / `search-config-icons` belong to the `134-services` / `134-remotesettings` audit; actual DDG fixed default, manual additions, and absence of remote updates are deferred to post-build live test verification.
- Original files backed up in `.trash/142-toolkit-search-esr153-20261203/`.

### 2026-03-12 - Initial creation (Konform integration)

- DDG-only filtering in SearchEngineSelector.sys.mjs
- Reference: Konform `bb43525-no-rs-searchengines.patch`

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / unapplied:** Both forward and reverse artifact checks are 1; 153 SearchEngineSelector.sys.mjs matches HEAD and lacks a patch.search.engines.enabled reader; schema exists-and-applied is unmet, so changed to audit_pending. JSON / template:503 actually sets true, and all three getBoolPref(key, true) calls in the artifact protect when true and take the original path when false; historical discrepancy exists with the original body wording "false/default", both preserved without flipping values or resetting policy.
- **Full effect preserved:** Not only DDG engine records, but also non-engine metadata, defaultEngines.globalDefault / globalDefaultPrivate=ddg, specificDefaults=[], and blocking both configuration / overrides update callbacks must be preserved—not merely verifying the pref or only passing the first filter. Manual OpenSearch / user engines / extensions remain distinct entry points permitted by the original Goal without adding a global engine ban.
- **153 actual model:** Lines 89–128 load v2 data into #configuration and Rust #selector.setSearchConfig / setConfigOverrides, and fetch:219 uses the Rust selector; callbacks:368/395 directly update Rust data. Contexts like public cache / rustSelectorFeatureGate in the old artifact have changed, so modifying only the JS cache cannot be treated as Rust being controlled. SearchUtils:175/183 still uses search-config-v2 / overrides-v2; actual dumps have 156 engine records including ddg, defaultEngines globalDefault=google, and 10 specificDefaults, so v1 removal does not retire this Goal.
- **Dependencies / history:** Filtering occurs after RS data is fetched, so it does not by itself prove no initial fetch or no network across all RS; other coverages such as Utils URL / LOAD_DUMPS and Fallback attachments still await handling and cannot substitute for the missing hook in this entry. fixed140 original unpatched source and working140 patched state must be separated; true polarity is the existing artifact semantics, and no actual traffic was observed.
- **Status / preservation:** Check by fixed trio and parent changed status to audit_pending; preserved full f78d Goal/body and patch_created:2026-03-12 without inventing security_audit. Only modified status / last_updated and appended notes; did not modify artifact / source / JSON / template / sibling, and ran no apply / build / runtime tests. Awaits full 153 integration and authorized acceptance of all three interceptions and both modes, without reducing to pref-only or setting a new engine policy independently.
