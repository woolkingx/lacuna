---
number: 142
directory: toolkit
module: ml-remote-lists
status: prefs_only
patch_file: none
last_updated: 2026-12-03T05:15:00+08:00
---

# 142-toolkit-ml-remote-lists

## Conclusion

- Patch: none（`ModelHub.sys.mjs` 已由 `102-genai-hardening.patch` 保護，其餘為乾淨原生入口閘控；已轉 `prefs_only`）
- Prefs: `142-toolkit-prefs.json`、`142-toolkit-dap-prefs.json`、`112-extensions-prefs.json`、`102-browser-prefs.json`
- 補齊 Mozilla Model Hub 與 ML 遠端項（`browser.ml.modelHubRootUrl=""`、`extensions.ml.enabled=false`、`extensions.formautofill.useml=false`、`toolkit.shopping.ohttp*=""`）、遠端名單與實驗（`privacy.fingerprintingProtection.remoteOverrides.enabled=false`、`privacy.trackingprotection.allow_list.{baseline,convenience}.enabled=false`、`nimbus.rollouts.enabled=false`）、以及殘留端點與背景任務（`toolkit.telemetry.server=""`、`default-browser-agent.enabled=false`、`extensions.webcompat-reporter.enabled=false`、`extensions.systemAddon.update.url=""`、`dap.ohttp.relayURL=""`）。

## Audit

### Callchain summary
- Entry: `ModelHub.sys.mjs` / `ext-trial-ml.js:14` (`extensions.ml.enabled`)、`FingerprintingWebCompatService.sys.mjs:54` (`remoteOverrides.enabled`)、`UrlClassifierExceptionListService.sys.mjs:182` (`allow_list.*`)、`ExperimentAPI.sys.mjs:43` (`nimbus.rollouts.enabled`)、`nsAppRunner.cpp:284` (`default-browser-agent.enabled`)、`BrowserGlue.sys.mjs:906` (`extensions.webcompat-reporter.enabled`)
- Upstream callers: startup / idle / RemoteSettings sync / Windows scheduled task
- Downstream callees: `model-hub.mozilla.org`、`incoming.telemetry.mozilla.org`、`mozilla-ohttp-dap.mozilla.fastly-edge.com`、RemoteSettings allowlists
- Identified background triggers:
  - `all.js:1784` 原生 `extensions.ml.enabled=true`
  - `firefox.js:2171` 原生 `nimbus.rollouts.enabled=true`
  - `firefox.js:3375` 原生 `default-browser-agent.enabled=true`（Windows 排程任務檢查此 pref）
  - `EngineProcess.sys.mjs:250-255` 硬寫死 `huggingface.co` / `model-hub.mozilla.org`（已由既有 `102-genai-hardening.patch` 於 `ModelHub.sys.mjs` 底層攔截，並以 `browser.ml.modelHubRootUrl=""` 作縱深防禦）

### Decision tree result
- Network?: yes（Model Hub、Telemetry server、Shopping/DAP OHTTP、RemoteSettings allowlist、WebCompat reporter）
- UI entry?: no（或屬設定頁開關）
- Branch: `prefs_only`（`ModelHub.sys.mjs` 已受 `102-genai-hardening.patch` 保護，其餘為乾淨原生入口閘控）
- Status: `prefs_only`

### Layer choice
- Selected layer: pending（預期 `prefs_only`）
- Rationale: 均為 `153.8.0esr` 明確存在之原生開關與端點 URL；注意 `default-browser-agent` 說明文件指出 Windows 排程任務本身會啟動後才讀 registry 映射的 `default-browser-agent.enabled`（搭配 `142-toolkit-pingsender` 與企業政策 `DisableDefaultBrowserAgent` 更完整）。

## Changelog

### 2026-12-03 - Initial audit todo

- Verified `153.8.0esr` `StaticPrefList.yaml`, `all.js`, `firefox.js`, `ExperimentAPI.sys.mjs:43`, `FingerprintingWebCompatService.sys.mjs:54`, `UrlClassifierExceptionListService.sys.mjs:182`, `nsAppRunner.cpp:284`.
