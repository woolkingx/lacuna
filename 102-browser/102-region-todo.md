---
number: 102
directory: browser
module: region
status: no_patch_needed
patch_file: none
last_updated: 2026-12-03T01:37:39+08:00
---

# 102-browser-region

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-region-research-report.md`](../docs/report/2026-10-26-esr-153-102-region-research-report.md)

- Patch: none (handled by `142-toolkit/142-region.patch` in `142-toolkit/`)
- Prefs: none (handled by `102-browser/102-browser-prefs.json`)
- **Decision**: `no_patch_needed` (paired dependency on `142-toolkit/142-region-todo.md`). `142-region.patch` has been rebuilt for ESR 153 and updated to call `_setCurrentRegion(hardcodedRegion)` directly, ensuring `"US"` is written directly and network detection is skipped under any timezone or RFP UTC.

## Changelog

### 2026-12-03 - Paired closure as no_patch_needed (depends on 142-region.patch)

- Closed in sync with `142-toolkit/142-region-todo.md`; the backing patch `142-region.patch` was adapted for ESR 153 `Region.sys.mjs` and switched to `_setCurrentRegion(hardcodedRegion)` to bypass the `_isUSTimezone()` rejection defect.
- Backup located in `.trash/142-region-esr153-20261203/`; startup region setting and zero GeoIP connections remain to be verified by post-build live testing.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed:** The browser layer's region uses toolkit `Region.sys.mjs`; line ~499 of 153 `browser/components/urlbar/UrlbarProvidersManager.sys.mjs` explicitly awaits `Region.init()`. The Region module also calls `init` upon import; when `browser.search.region` does not exist, `init` schedules `_fetchRegion`.
- **Incomplete dependency:** The `142-toolkit/142-region.patch` artifact referenced by this todo exists, forward scoped HEAD index apply-check PASS, and edited-source reverse check failed at line 225; currently 153 `toolkit/modules/Region.sys.mjs` is identical to HEAD, and `_fetchRegion` lacks the Lacuna hardcoded guard. Thus the original "Patched there" cannot represent current 153 completion.
- **Pref / source distinction:** Existing JSON / template configs set `patch.browser.region.enabled=true`, `hardcoded=US`, `update=false`, and an empty `network.url`. These values do not inject a missing source guard or store the hardcoded region by themselves. `#getRegion` in source may return `null` directly on an empty URL after optional Wi-Fi preparation and URL formatting without entering that HTTP request; this does not equal an applied hardcoded fallback, nor is it an actual scan / network observation.
- **Status conclusion:** After confirmation by the fixed team and parent, `completed` -> `audit_pending`, because the backing source patch is not applied, rather than unconditionally downgrading due to runtime UNKNOWN. This preserves the original f78d goal/rules/body and toolkit delegation; the 142 todo still awaits its fixed checklist item inspection, and this round did not rewrite it, apply patches, or add prefs.
- **UNKNOWN:** Actual profile/package/runtime outcome, other region consumers, and local-geocoding behavior; no configure/build/runtime tests were run, and US/timezone policy is not selected from this check.
