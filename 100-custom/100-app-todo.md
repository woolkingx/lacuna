---
number: 100
directory: custom
module: app
status: prefs_only
last_updated: 2026-10-15T12:55:33+08:00
---

# 100-custom-app

## Conclusion

- Patch: none
- Prefs: 100-app-prefs.json
- Master index for app-level prefs. Normandy runtime prefs removed (now handled by compile-time disable in 100-custom-normandy-disable). Remaining prefs cover app-level defaults.

### 2026-10-15 - ESR 153 Non-Audit Check Notes

- **Observed:** The seven `100-app-prefs.json` names/types/values match the original 140 artifact (`f78d2371f0c`); parent item-by-item verification confirmed all seven values match in the generated `prefs-template.js` (this does not claim the entire template is unchanged). Sequential read-only review by the fixed three-member team found no new regressions in this configuration slice.
- **Observed:** 153 defaults or readers for studies/update/support prefs still exist; the removal of the original five Normandy runtime prefs has historical lineage, and compile-time behavior is handled by the standalone Normandy todo. Retaining related names upstream does not mean this JSON missed a migration, nor does it prove Normandy product acceptance is complete.
- **Existing constraints:** `toolkit/components/timermanager/UpdateTimerManager.sys.mjs` in both 140 and 153 caps `timerMinimumDelay=86400` seconds to at most 300 seconds and `timerFirstInterval=86400000` milliseconds to at most 120000 milliseconds; configuration values must not be mischaracterized as achieving a 24-hour timer delay. `nsUpdateService.manifest` has an update interval cap of 86400 seconds, and the corresponding setting is within this limit.
- **UNKNOWN:** Actual profile/package template delivery, effective runtime scheduling/UI/network; no build or runtime test was run in this round.
- **Status conclusion:** Retain `prefs_only` (pref override, no source patch); no configuration migration gap requiring a revert to incomplete was found. Original goal/decisions/body are preserved, with only the date updated and this section appended—no new timer behavior requirements added, and no JSON/source modified.
