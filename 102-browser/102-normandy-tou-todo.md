---
number: 102
directory: browser
module: normandy-tou
status: prefs_only
patch_file: none
last_updated: 2026-12-03T04:46:00+08:00
---

# 102-browser-normandy-tou

## Conclusion

- Patch: none (`153.8.0esr` native prefs fully intercept at entrypoints, no patch switch needed; moved to `prefs_only`)
- Prefs: `102-normandy-tou-prefs.json`
- Disables Normandy remote experiments (`app.normandy.enabled=false`, `app.normandy.api_url=""`), Terms of Use startup notification (`termsofuse.bypassNotification=true`), and What's New Page (`startup.homepage_override_nimbus_disable_wnp=true`).

## Audit

### Callchain summary
- Entry: `Normandy.init()` (`Normandy.sys.mjs:137`) -> `RecipeRunner.init()` (`RecipeRunner.sys.mjs:90-128`), `OnboardingMessageProvider.sys.mjs:177`, `BrowserContentHandler.sys.mjs:910`
- Upstream callers: browser startup / idle tasks
- Downstream callees: `normandy.cdn.mozilla.net`, ToU modal, WNP startup tab
- Identified background triggers: `RecipeRunner.checkPrefs()` checks `app.normandy.enabled` and `app.normandy.api_url` and skips `run()` when `false`/empty; `termsofuse.bypassNotification=true` skips the ToU notification; `startup.homepage_override_nimbus_disable_wnp=true` disables WNP

### Decision tree result
- Network?: yes (Normandy API, WNP)
- UI entry?: yes (ToU prompt / WNP tab)
- Branch: P1 + P2 + P3 (native entrypoint prefs provide complete interception with no bypass; no unnecessary patch added)
- Status: `prefs_only`

### Layer choice
- Selected layer: `prefs_only` (recommended)
- Rationale: Verified in `153.8.0esr` that `Normandy.sys.mjs`, `RecipeRunner.sys.mjs`, `OnboardingMessageProvider.sys.mjs`, and `BrowserContentHandler.sys.mjs` are all strictly gated by native prefs; per patch switch policy, no redundant patch is added.

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine audit

- Verified `153.8.0esr` callchain (`Normandy.sys.mjs:137`, `RecipeRunner.sys.mjs:90-128`, `OnboardingMessageProvider.sys.mjs:177`, `BrowserContentHandler.sys.mjs:910`) + `trace_dag.py` (`102-normandy-tou.trace.json`).
- Confirmed `prefs_only` satisfies Doctrine P1–P3 without patch; awaiting owner approval.
