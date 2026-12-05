---
number: 142
directory: toolkit
module: dap
status: patch_created
patch_file: 142-toolkit-dap.patch
last_updated: 2026-12-03T04:46:00+08:00
---

# 142-toolkit-dap

## Conclusion

- Patch: `142-toolkit-dap.patch`（`patch.telemetry.dap.enabled=true` 閘控 `DAPSender.sys.mjs:161-179,280`，阻斷 Telemetry 與非 Telemetry 旁路）
- Prefs: `142-toolkit-dap-prefs.json`（顯式關閉 `user_characteristics_ping.opt-out=true`、`toolkit.telemetry.dap.*`、`shutdownPingSender.enabledFirstSession=false`）
- 依 Doctrine P3：`nsUserCharacteristics::ShouldSubmit()` 受原生 pref 閘控，但 `DAPSender.sys.mjs` 獨立於 Telemetry prefs 且被 `NewTabAttributionService.sys.mjs:9` 直接呼叫，須於共用底層 `DAPSender` 加 patch switch 封鎖。

## Audit

### Callchain summary
- Entry: `nsUserCharacteristics::ShouldSubmit()` (`nsUserCharacteristics.cpp:1287-1300`)、`DAPSender.sendDAPMeasurement()` (`DAPSender.sys.mjs:161-179`)
- Upstream callers: `NewTabAttributionService.sys.mjs:9`（直接 import `DAPSender`）、`DAPTelemetrySender.sys.mjs`、idle/shutdown observers
- Downstream callees: `HPKEConfigManager.decodeKey` → `generateReport` → `sendReport`（經 `callchain/index.js` 驗證）
- Identified background triggers:
  1. `toolkit.telemetry.user_characteristics_ping.opt-out` 原生預設 `false`，`ShouldSubmit()` 於 `nsUserCharacteristics.cpp:1298` 先檢查此 pref → 原生 pref 可乾淨阻斷。
  2. **旁路發現**：`DAPSender.sys.mjs` 不檢查 `toolkit.telemetry.dap.enabled`；`NewTabAttributionService` 繞過 `DAPTelemetrySender` 直接呼叫 `DAPSender.sendDAPMeasurement`。

### Decision tree result
- Network?: yes（DAP endpoints、HPKE key fetch、report upload）
- UI entry?: no
- Branch: P1 + P3（原生 pref 無法阻斷非 Telemetry 呼叫方，符合 patch switch 必要條件）
- Status: `patch_created`

### Layer choice
- Selected layer: `patch_created`（`DAPSender.sys.mjs` + `patch.telemetry.dap.enabled`）＋ `142-toolkit-dap-prefs.json`
- Rationale: 參考專案僅靠清空 DAP prefs；依 Lacuna Doctrine P3（於共用最底層攔截）與 P4（`patch.telemetry.dap.enabled` 預設 `true`），必須封鎖 `DAPSender` 本體才能徹底杜絕旁路。

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine P3 bypass finding

- Verified `nsUserCharacteristics.cpp:1287-1300` (`opt-out` checked before `sendOnce`) and `DAPSender.sys.mjs:161-179` via `trace_dag.py` + `callchain/index.js`.
- Identified `NewTabAttributionService.sys.mjs:9` direct `DAPSender` bypass; recommended `patch.telemetry.dap.enabled` switch awaiting owner approval.
