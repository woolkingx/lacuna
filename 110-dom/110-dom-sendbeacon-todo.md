---
number: 110
directory: dom
module: sendbeacon
status: patch_created
patch_file: 110-dom-sendbeacon.patch
last_updated: 2026-12-08T22:20:00+08:00
patch_created: 2026-03-12
---

# 144-dom-sendbeacon

## Conclusion

- Patch: `110-dom-sendbeacon.patch`
- Prefs: `110-dom-sendbeacon-prefs.json` (`patch.dom.sendbeacon.enabled = true`, fail-closed L2 C++ failsafe; paired with L1 `beacon.enabled = false` in `110-beacon-prefs.json`)
- Two-tier `Navigator.sendBeacon()` defense (`OPT-12`): Layer 1 (`beacon.enabled = false`) hides the WebIDL API by default; Layer 2 (`110-dom-sendbeacon.patch`, StaticPrefs guard in `Navigator::SendBeaconInternal()`) returns mock `true` without opening any network connection whenever `SendBeaconInternal()` is reached (including when a user enables `beacon.enabled = true` for compatibility). `patch.dom.sendbeacon.enabled` is registered in `103-staticpreflist`.

## Changelog

### 2026-12-03 - Status Converged to patch_created (ESR 153 Porting and apply-check Confirmed)

- Confirmed that the ESR 153 patch/prefs for this module completed migration in this round and passed `git apply --check`; formally converged status from `audit_pending` to `patch_created`. Original files are backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via live tests after build.

### 2026-12-02 - ESR 153 Patch Rebuilt from Source Diff (Pending Batch Apply and 103 Integration)

- **Comparison with Legacy Patch and Reference Project:** Retained the guard logic from the original `110-dom-sendbeacon.patch` (referencing Konform `bug1961408-mock-sendbeacon.patch`) that returns mock `true` in `SendBeaconInternal()`; `110-dom-sendbeacon-prefs.json` keeps `patch.dom.sendbeacon.enabled = true` (while native `beacon.enabled = false` in `110-beacon-prefs.json` is maintained on a separate layer).
- **ESR 153 Patch Rebuild and Verification:** Matched `firefox-esr-153.x` (`508788b6f83`) `dom/base/Navigator.cpp` actual include order (`BatteryManager.h` moved earlier, `StaticPtr.h` added) and `SendBeaconInternal()` (L1354–1359, after `nsIClassOfService::Background` and before `NS_LOADGROUP_CONTRACTID`), and rebuilt `110-dom/110-dom-sendbeacon.patch` from a scoped `git diff` (`diff --check` clean). Then reverted `Navigator.cpp` with `git apply -R` (SHA256 `ce1d0a47c93fe027bafba7caa47f79426374eb9b99b33b898e00c1374bfef16a` matched) and passed `git apply --check` (exit 0). Original file backed up in `.trash/sendbeacon-esr153-20261202/`.
- **Remaining Dependencies / UNKNOWN:** This item stays `audit_pending` at this checkpoint; not yet actually applied to source (pending batch integration), compile-time depends on `103-staticpreflist`/`103-moz-build` to provide `StaticPrefs_patch.h`, and build, effective prefs, and runtime/JS behavior remain unverified.

### 2026-03-12 - Initial creation (Konform integration)

- Reference: Konform `bug1961408-mock-sendbeacon.patch`
- Insertion point: after class-of-service setup in `SendBeaconInternal()`

### 2026-05-24 - Migrated from 144-dom/ to 110-dom/

- Directory collision cleanup (handbook topology debt). Patch file renamed `144-dom-sendbeacon.patch` → `110-dom-sendbeacon.patch`; YAML number 144 → 110.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / Mechanical Results:** ESR 153 `dom/base/Navigator.cpp` matches HEAD with no `StaticPrefs_patch.h` include or custom guard. Both forward and reverse scoped cached `apply-check` exited with 1; verbose output locates the old include hunk (around line 36) having a different order (`BatteryManager` moved earlier, `StaticPtr` inserted between `privacy` and `StorageAccess`), not an API removal. Forward PASS from other items cannot be reused, and no reject/fuzz guesswork was used. The fixed 140 base also lacked this custom effect; do not treat patched working 140 as baseline or claim ESR 153 newly removed it.
- **Preserved Effect and Limits:** The artifact replies with mock success when the custom pref is `true`, after class-of-service setup and before loadgroup/`AsyncOpen`; ESR 153 around L1354/1366 still shows the normal anchor. URL/body/channel validation occurs earlier, so invalid calls can still raise native errors rather than making all calls unconditionally succeed. This API can be invoked by site scripts without user gesture, which does not mean Gecko automatically sends all analytics/telemetry itself, nor does it prove zero traffic from other APIs or site fallbacks.
- **Actual Values / Dependencies:** JSON/template custom `patch.dom.sendbeacon.enabled=true`; legacy `beacon.enabled=false` still controls binding exposure via `Navigator.webidl:289`. Hiding the API cannot serve as evidence of keeping JS callers working with a success return; do not flip flags unilaterally. The two `103-staticpreflist` declarations and `moz.build` group are also unintegrated and individually `audit_pending`; this `Navigator` artifact does not simultaneously add YAML, and the original body's `default: false` / `144` name / "also adds" statement are historical descriptions—current qualification is governed by the actual `110` artifacts, `true` value, and `103` owning scope without restoring duplicate hunks.
- **Status / UNKNOWN:** Changed to `audit_pending` per the schema's exists-and-applied rule and the unintegrated items above; preserved the latest `cd420ffebba` body/Changelog and `patch_created: 2026-03-12`, and did not add `security_audit` since none existed originally. Only this section and `status`/`last_updated` were updated; no source/patch/pref/policy files were modified and no build/runtime tests were run. Actual ESR 153 package / new realm / JS response / channel behavior remains unverified; do not narrow the original mock-success goal by disabling the native API.
