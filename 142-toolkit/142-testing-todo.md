---
number: 142
directory: toolkit
module: testing
status: no_patch_needed
last_updated: 2026-10-15T17:56:12+08:00
security_audit: 2026-01-03
---

# 142-toolkit-testing

## Conclusion

- Patch: none
- Prefs: none
- Testing infrastructure has no network activity in production builds. No patch needed.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / config-to-test-tree:** Existing mozconfig:56 / mozconfig.linux:42 have --disable-tests; root moz.configure:91–101 maps ENABLE_TESTS, and toolkit/toolkit.mozbuild:176–187 includes mochitest / xpcshell / modules test trees based on that value. Root moz.build still traverses testing, so it cannot be claimed that all testing code is removed; testing/modules/moz.build declares TESTING_JS_MODULES, and frontend/context.py:3088+ defines a test-only destination, which is not equivalent to ordinary modules in the runtime distribution.
- **Production / opt-in boundary:** package-manifest.in:203–207 can package remote chrome depending on ENABLE_WEBDRIVER; disable-tests does not disable WebDriver. RemoteAgent starts with enabled=false and only registers a final-ui-startup listener after being enabled via --remote-debugging-port at command-line-startup; Marionette has explicit entry points via MOZ_MARIONETTE env var presence / --marionette. Test HTTP servers, listening capability, and packagable support do not equal autonomous production outbound activity; no WebDriver ban is added so P1/P2 manual developer support is not broken. Production probes such as GFX having "test" in their names does not mean this entry's test harness is active, nor is it claimed they are all unpackaged or have no OS activity.
- **History / verification scope:** fixed140 already had the same remote / test-module / toolkit build layering; related 153 sources match HEAD here. No owned production autonomous request gap was found; effective build / package / external env and runtime remain untested, so config declarations cannot be treated as binary proof, nor downgraded solely due to shared deployment UNKNOWNs. No test harness, build, or runtime tests were run in this round.
- **Status / preservation:** Bounded check by fixed trio and parent retains no_patch_needed; preserved full f78d original body / Goal and security_audit:2026-01-03, only updating last_updated and appending this section. Did not modify source, prefs, patch, or sibling, and do not claim a new security audit / system-wide no-network acceptance.
