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

- Patch: none（原生 `browser.ipProtection.enabled=false` 已於 `IPProtectionService.init()` 最前端擋住，不需 patch switch）
- Prefs: 102-ipprotection-prefs.json
- Firefox ESR 153 新增內建 IP Protection（Mozilla VPN），`browser.ipProtection.enabled=false` 可阻斷 `IPProtectionService.init()`，但 `BrowserComponents.manifest` 仍在視窗就緒時呼叫 `IPProtectionActivator.init()`。

## Audit

### Callchain summary
- Entry: `browser/components/BrowserComponents.manifest` (`browser-first-window-ready` → `IPProtectionActivator.init()`)
- Upstream callers: `IPProtectionHelpers.sys.mjs` → `toolkit/components/ipprotection/IPProtectionActivator.sys.mjs`
- Downstream callees: `IPProtectionService.sys.mjs`、`IPPNimbusHelper`、`IPProtectionServerlist`、`IPPProxyManager`、`IPPFxaAuthProvider`
- Identified background triggers: 視窗就緒與關閉時自動執行 `IPProtectionActivator.init()` / `.uninit()`

### Decision tree result
- Network?: yes (`vpn.mozilla.org` / guardian endpoint / serverlist，當啟用時)
- UI entry?: yes (`browser/components/preferences/config/privacy.mjs` `ipprotection` 區塊與導流提示)
- Branch: A（原生 gate 已完全覆蓋，採 `prefs_only`）
- Status: `prefs_only`

### Layer choice
- Selected layer: L1（`prefs_only`）
- Rationale: `IPProtectionService.init()` 於 `!this.featureEnabled`（`browser.ipProtection.enabled=false`）在 `helper.init()` 之前直接 `return`，無先連網後檢查或繞過問題，依 patch switch 原則不新增多餘 patch。

## Changelog

### 2026-12-03 - 依行為分析結案為 prefs_only（原生已完全阻斷）

- Observed `153.8.0esr` `IPProtectionService.sys.mjs`、`IPProtectionActivator.sys.mjs` 與 `firefox.js:3553-3597`。
- Reference: Konform 153 (`disable-ipprotection.patch`、`optedOut=true`)、LibreWolf (`upgradeNotAvailable=true`)。
