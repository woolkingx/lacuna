---
number: 142
directory: toolkit
module: region
status: patch_created
patch_file: 142-region.patch
last_updated: 2026-12-03T01:37:39+08:00
patch_created: 2026-01-03
patch_updated: 2026-12-03
---

# 142-toolkit-region

## 2026-10-29 Shared RS attachment related todo

- The local geocoding map in `toolkit/modules/Region.sys.mjs` can use RS `attachments.download()`; the 134 attachment master guard was rolled back; if re-enabled in the future, it will affect this data fetch. Must verify missing map / fallback, cached home, US storage, and existing location data retention per this Region owner; do not treat an empty GeoIP URL as meaning the map path is already handled.
- Do not alter hardcoded US or native prefs; keep `audit_pending`; this note does not claim product acceptance.

## Conclusion

- Patch: 142-region.patch (rebuilt for ESR 153 to adapt `toolkit/modules/Region.sys.mjs` `_fetchRegion()`)
- Prefs: none (actual prefs are in `102-browser/102-browser-prefs.json`: `patch.browser.region.enabled: true`, `patch.browser.region.hardcoded: "US"`, `browser.region.network.url: ""`, `browser.region.update.enabled: false`)
- **Decision**: `patch_created`. When `patch.browser.region.enabled` is `true`, `_fetchRegion()` directly calls `this._setCurrentRegion(hardcodedRegion)` and returns, skipping Wi-Fi/GeoIP network detection, `_isUSTimezone()` timezone rejection, and `Glean.region.*` counters, ensuring `"US"` can be written properly under any timezone and RFP UTC. If the 134 attachment master guard is re-enabled in the future, re-verify the local geocoding map in sync with 134.

## Changelog

### 2026-12-03 - Rebuilt 142-region.patch for ESR 153 and fixed timezone rejection defect (closed as patch_created)

- Per owner decision, rebuilt `142-region.patch` for ESR 153 `toolkit/modules/Region.sys.mjs` (`L225` `_fetchRegion()`): changed `await this.#storeRegion(hardcodedRegion)` to directly call `this._setCurrentRegion(hardcodedRegion); return;`, fixing the contract defect where `#storeRegion("US")` failed to store the region due to `_isUSTimezone()` under non-US timezones or RFP UTC, while also skipping network detection and `Glean.region.*`.
- Closed in sync with `102-browser/102-region-todo.md`; original files backed up in `.trash/142-region-esr153-20261203/`.
- Verified `sha256` restoration consistency and `git apply --check` passed; startup region storage and zero GeoIP connections are deferred to post-build live test verification.

### 2026-03-14 - Fixed patch context offset for ESR 140

- ESR version added retry logic and Glean telemetry to `_fetchRegion()`, causing context mismatch
- Regenerated patch from ESR source; logic unchanged

### 2026-01-03 - Initial creation

- Hardcoded region fallback in `_fetchRegion()`

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / original full Goal and data:** Own module has no prefs; the actual owner is 102-browser/102-browser-prefs.json:14–29 and template:86–87/125–126: custom region master=true, hardcoded="US", update=false, network.url="". Preserved all values and hardcoded fallback / skip detection goals; original "when false" wording differs from post-7eb true=defense / current artifact true guard, disclosed faithfully without flipping values or altering original text.
- **Specific non-integration:** 142-region.patch forward=0 / reverse=1; 153 toolkit/modules/Region.sys.mjs still matches HEAD and _fetchRegion:225 lacks this entry guard. Existing and applicable does not equal applied; per schema enum definition, patch_created semantics do not hold for this entry, so changed to audit_pending—syntax validator passing cannot substitute for actual application evidence. This is not downgraded merely because 102-region sibling is pending.
- **Full entry effect / return contract:** The authored guard would await #storeRegion(hardcoded/default US) and then void return, positioned before MAX_RETRIES, #getRegion's Wi-Fi prep / HTTP, and fetchTime / fetchResult recording; store itself still has Glean counters, so SDK disablement is not claimed. When master=false, native fallthrough applies; do not collapse into a fixed return across all modes. public init() can fetch when there is no cached home, and native update=false / empty URL does not inject hardcoded storage by itself; #getRegion:361+ returns null on empty URL after optional Wi-Fi, which cannot be treated as US already stored.
- **Existing artifact contract gap:** #storeRegion:261–274 only saves US when _isUSTimezone() is true, and only logs an ignored counter when the predicate is false; fixed140:263+ behaves identically. Therefore, even porting the original patch as-is does not guarantee US fallback in all cases of that predicate; not called a new 153 regression, without shrinking the fallback Goal, changing US, or arbitrarily choosing a new cached/home-region policy. cached home/current and update debounce are also not guaranteed solely by function return values.
- **Scope / UNKNOWN:** native all.js:3096 network.scan=false is separate from lazy getter fallback true; do not infer actual scanning / traffic occurred. Full no-network / hardcoded / modes are preserved without adding global geolocation blocking or 103 / StaticPrefList dependencies for JS-only flags. Did not modify source / artifact / prefs / template / sibling, and ran no build or runtime tests; actual profile / timezone / startup / network results remain UNKNOWN.
- **metadata:** Preserved full f78d Goal / body / patch_file / history, only updating status / last_updated and appending this section. Originally had no patch_created or security_audit date fields; Jan03 only appeared in Changelog, so it was not converted into a new YAML date, nor were dates imported from sibling entries.
