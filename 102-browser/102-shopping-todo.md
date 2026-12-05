---
number: 102
directory: browser
module: shopping
status: no_patch_needed
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-03
---

# 102-browser-shopping

## Conclusion

Research report: [`2026-10-29-esr-153-102-browser-shopping-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-shopping-research-report.md)

- Patch: none
- Prefs: none
- Shopping review checker disabled by native controls. No patch needed.

### 2026-10-29 - Parent research integration

- Parent integrated three completed bounded reviews and parent source checks into [`2026-10-29-esr-153-102-browser-shopping-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-shopping-research-report.md).
- Retained `no_patch_needed`; no shopping source or pref change is indicated.
- Bounded the conclusion to the absence of an active shopping/review-checker implementation, actor/build registration, startup entry point, and shopping-specific network sink in both fixed snapshots.
- Qualified the historical “disabled by native controls” wording; current evidence primarily demonstrates feature/entry-point absence.
- Preserved UNKNOWNs for historical removal rationale, unrelated commerce/sidebar/SERP features, and build/runtime/network behavior.
- No build, runtime, or network acceptance is claimed.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed:** Neither fixed140 nor 153 tracked trees contain `browser/components/shopping` or `toolkit/components/shopping`; bounded owner checks of `BrowserGlue`/`DesktopActorRegistry`/component `moz.build`/`firefox.js` found no Review Checker hook. Legacy 153 `ShoppingProduct`/`ShoppingSidebar`/`ReviewChecker`/`shopping.experience2023` production symbols had no matches; 140 only had old sidebar docs examples, not active entries. Profiles shopping SVG / SERP telemetry tests are identically named assets, not this feature.
- **Status conclusion:** Fixed team and parent retained `no_patch_needed`; the current source feature/entrypoint does not exist, and no unfinished work requiring new patches/prefs was found. The original "native controls" wording is preserved, though not as evidence that 153 still has an active control reader; this records absence across both fixed snapshots without claiming it was only removed in 153. Original f78d goal/rules/body and `security_audit` date are preserved, with only today's notes appended and `last_updated` updated.
- **UNKNOWN:** Earlier removal time/reason, other commerce/AI features, and runtime/network outcomes. No build/runtime tests were run; do not extrapolate to all sidebar/shopping activity being disabled.
