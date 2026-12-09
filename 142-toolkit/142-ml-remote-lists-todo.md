---
number: 142
directory: toolkit
module: ml-remote-lists
status: prefs_only
patch_file: none
last_updated: 2026-12-08T22:40:00+08:00
---

# 142-toolkit-ml-remote-lists

## Conclusion

- Patch: none (`ModelHub.sys.mjs` is protected by [`142-toolkit-ml.patch`](./142-toolkit-ml-todo.md), and the rest are clean native entry gates; transitioned to `prefs_only`)
- Prefs: `142-toolkit-prefs.json`, `142-toolkit-dap-prefs.json`, `142-toolkit-ml-prefs.json`, `112-extensions-prefs.json`, `102-browser-prefs.json`
- Added coverage for Mozilla Model Hub and ML remote items (`browser.ml.modelHubRootUrl=""`, `extensions.ml.enabled=false`, `extensions.formautofill.useml=false`, `toolkit.shopping.ohttp*=""`), remote lists and experiments (`privacy.fingerprintingProtection.remoteOverrides.enabled=false`, `privacy.trackingprotection.allow_list.{baseline,convenience}.enabled=false`, `nimbus.rollouts.enabled=false`), and residual endpoints and background tasks (`toolkit.telemetry.server=""`, `default-browser-agent.enabled=false`, `extensions.webcompat-reporter.enabled=false`, `extensions.systemAddon.update.url=""`, `dap.ohttp.relayURL=""`).

## Audit

### Callchain summary
- Entry: `ModelHub.sys.mjs` / `ext-trial-ml.js:14` (`extensions.ml.enabled`), `FingerprintingWebCompatService.sys.mjs:54` (`remoteOverrides.enabled`), `UrlClassifierExceptionListService.sys.mjs:182` (`allow_list.*`), `ExperimentAPI.sys.mjs:43` (`nimbus.rollouts.enabled`), `nsAppRunner.cpp:284` (`default-browser-agent.enabled`), `BrowserGlue.sys.mjs:906` (`extensions.webcompat-reporter.enabled`)
- Upstream callers: startup / idle / RemoteSettings sync / Windows scheduled task
- Downstream callees: `model-hub.mozilla.org`, `incoming.telemetry.mozilla.org`, `mozilla-ohttp-dap.mozilla.fastly-edge.com`, RemoteSettings allowlists
- Identified background triggers:
  - `all.js:1784` native `extensions.ml.enabled=true`
  - `firefox.js:2171` native `nimbus.rollouts.enabled=true`
  - `firefox.js:3375` native `default-browser-agent.enabled=true` (Windows scheduled task checks this pref)
  - `EngineProcess.sys.mjs:250-255` hardcodes `huggingface.co` / `model-hub.mozilla.org` (already intercepted at the lower layer in `ModelHub.sys.mjs` by `142-toolkit/142-toolkit-ml.patch`, with `browser.ml.modelHubRootUrl=""` for defense-in-depth)

### Decision tree result
- Network?: yes (Model Hub, Telemetry server, Shopping/DAP OHTTP, RemoteSettings allowlist, WebCompat reporter)
- UI entry?: no (or settings page toggle)
- Branch: `prefs_only` (`ModelHub.sys.mjs` is protected by `142-toolkit/142-toolkit-ml.patch`, and the rest are clean native entry gates)
- Status: `prefs_only`

### Layer choice
- Selected layer: pending (expected `prefs_only`)
- Rationale: All are native switches and endpoint URLs explicitly present in `153.8.0esr`; note that `default-browser-agent` documentation indicates the Windows scheduled task itself reads the registry-mapped `default-browser-agent.enabled` only after launch (more complete when paired with `142-toolkit-pingsender` and enterprise policy `DisableDefaultBrowserAgent`).

## Changelog

### 2026-12-03 - Initial audit todo

- Verified `153.8.0esr` `StaticPrefList.yaml`, `all.js`, `firefox.js`, `ExperimentAPI.sys.mjs:43`, `FingerprintingWebCompatService.sys.mjs:54`, `UrlClassifierExceptionListService.sys.mjs:182`, `nsAppRunner.cpp:284`.
