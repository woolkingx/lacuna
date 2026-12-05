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

- Patch: `142-toolkit-dap.patch` (`patch.telemetry.dap.enabled=true` gates `DAPSender.sys.mjs:161-179,280`, blocking both Telemetry and non-Telemetry bypasses)
- Prefs: `142-toolkit-dap-prefs.json` (explicitly sets `user_characteristics_ping.opt-out=true`, `toolkit.telemetry.dap.*`, `shutdownPingSender.enabledFirstSession=false`)
- Per Doctrine P3: `nsUserCharacteristics::ShouldSubmit()` is gated by a native pref, but `DAPSender.sys.mjs` is independent of Telemetry prefs and is called directly by `NewTabAttributionService.sys.mjs:9`, requiring a patch switch at the shared lower-layer `DAPSender` to block it.

## Audit

### Callchain summary
- Entry: `nsUserCharacteristics::ShouldSubmit()` (`nsUserCharacteristics.cpp:1287-1300`), `DAPSender.sendDAPMeasurement()` (`DAPSender.sys.mjs:161-179`)
- Upstream callers: `NewTabAttributionService.sys.mjs:9` (directly imports `DAPSender`), `DAPTelemetrySender.sys.mjs`, idle/shutdown observers
- Downstream callees: `HPKEConfigManager.decodeKey` → `generateReport` → `sendReport` (verified via `callchain/index.js`)
- Identified background triggers:
  1. `toolkit.telemetry.user_characteristics_ping.opt-out` defaults natively to `false`; `ShouldSubmit()` checks this pref first at `nsUserCharacteristics.cpp:1298` → cleanly blocked by native pref.
  2. **Bypass finding**: `DAPSender.sys.mjs` does not check `toolkit.telemetry.dap.enabled`; `NewTabAttributionService` bypasses `DAPTelemetrySender` and directly calls `DAPSender.sendDAPMeasurement`.

### Decision tree result
- Network?: yes (DAP endpoints, HPKE key fetch, report upload)
- UI entry?: no
- Branch: P1 + P3 (native prefs cannot block non-Telemetry callers, meeting patch switch criteria)
- Status: `patch_created`

### Layer choice
- Selected layer: `patch_created` (`DAPSender.sys.mjs` + `patch.telemetry.dap.enabled`) + `142-toolkit-dap-prefs.json`
- Rationale: Reference projects rely solely on clearing DAP prefs; per Lacuna Doctrine P3 (intercept at the shared lowest layer) and P4 (`patch.telemetry.dap.enabled` defaults to `true`), `DAPSender` itself must be blocked to completely eliminate bypasses.

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine P3 bypass finding

- Verified `nsUserCharacteristics.cpp:1287-1300` (`opt-out` checked before `sendOnce`) and `DAPSender.sys.mjs:161-179` via `trace_dag.py` + `callchain/index.js`.
- Identified `NewTabAttributionService.sys.mjs:9` direct `DAPSender` bypass; recommended `patch.telemetry.dap.enabled` switch awaiting owner approval.
