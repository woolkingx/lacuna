---
number: 102
directory: browser
module: ipprotection
status: prefs_only
patch_file: none
last_updated: 2026-12-03T04:51:02+08:00
---

# 102-browser-ipprotection

## Conclusion

- Patch: none (native `browser.ipProtection.enabled=false` already blocks at the very start of `IPProtectionService.init()`; no patch switch needed)
- Prefs: 102-ipprotection-prefs.json
- Firefox ESR 153 adds built-in IP Protection (Mozilla VPN); `browser.ipProtection.enabled=false` blocks `IPProtectionService.init()`, though `BrowserComponents.manifest` still calls `IPProtectionActivator.init()` on window-ready.

## Audit

### Callchain summary
- Entry: `browser/components/BrowserComponents.manifest` (`browser-first-window-ready` -> `IPProtectionActivator.init()`)
- Upstream callers: `IPProtectionHelpers.sys.mjs` -> `toolkit/components/ipprotection/IPProtectionActivator.sys.mjs`
- Downstream callees: `IPProtectionService.sys.mjs`, `IPPNimbusHelper`, `IPProtectionServerlist`, `IPPProxyManager`, `IPPFxaAuthProvider`
- Identified background triggers: automatically runs `IPProtectionActivator.init()` / `.uninit()` on window ready and close

### Decision tree result
- Network?: yes (`vpn.mozilla.org` / guardian endpoint / serverlist when enabled)
- UI entry?: yes (`browser/components/preferences/config/privacy.mjs` `ipprotection` section and onboarding prompts)
- Branch: A (native gate provides full coverage; adopt `prefs_only`)
- Status: `prefs_only`

### Layer choice
- Selected layer: L1 (`prefs_only`)
- Rationale: `IPProtectionService.init()` immediately returns on `!this.featureEnabled` (`browser.ipProtection.enabled=false`) before `helper.init()`, with no connect-before-check or bypass issue; per patch switch policy, no redundant patch is added.

## Changelog

### 2026-12-03 - Closed as prefs_only based on behavior analysis (fully blocked natively)

- Observed `153.8.0esr` `IPProtectionService.sys.mjs`, `IPProtectionActivator.sys.mjs`, and `firefox.js:3553-3597`.
- Reference: Konform 153 (`disable-ipprotection.patch`, `optedOut=true`), LibreWolf (`upgradeNotAvailable=true`).
