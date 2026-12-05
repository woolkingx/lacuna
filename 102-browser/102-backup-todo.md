---
number: 102
directory: browser
module: backup
status: patch_created
patch_file: 102-backup.patch
last_updated: 2026-10-29T00:00:00+08:00
patch_created: 2026-10-29
---

# 102-browser-backup — goal-first ESR 153 research plan

## Goal and evidence boundary

Lacuna's Doctrine P1/P4 requires **no outbound request without explicit user action**; P2 preserves the manual UI, and P3 demands complete interception coverage. First identify unwanted effects, then prove their native control or a remaining gap. Manual backup/restore/import and Profiles staging/recovery are constraints on any interception, not grounds to allow an uninitiated request. Purely local I/O is not itself proof of a P1 network violation (Logic branch A); separately document local data-collection concerns without relabelling them as HTTP.

Source baseline: `firefox-esr-153.x` HEAD `508788b6f8314edb3c33905f6d56c3fe6b087670`, `firefox-patch` HEAD `7eace64014933bab218b5fbfaab6edb12bf9c173`. Source paths below refer to ESR 153. See [Backup research report](../docs/report/2026-10-26-esr-153-102-backup-research-report.md), [Doctrine](../docs/handbook/doctrine.md#^principles), [Logic](../docs/handbook/logic.md#^branches), [Schema](../docs/handbook/schema.md#^patch-semantics) and [Layer](../docs/handbook/layer.md#^choice-rule). The three guards and switch names are now adopted as this plan's artifact scope. This todo replaces its previous feature-disablement conclusion; historical source observations remain available in its Git history and the report. The patch/prefs artifacts are structurally verified; no delivered runtime traffic or product acceptance is claimed.

## 1. Trace triggers to distinct effects

| Trigger and effect | Primary-source observation | Network inference / next proof |
|---|---|---|
| Browser startup | `BrowserGlue.sys.mjs:1292–1299` reads `browser.backup.enabled` before `BackupService.init()`. `BackupService.sys.mjs:1320–1333` calls `GleanPings.profileRestore.submit()` and then creates service, post-recovery work and scheduler. Other UI, ASRouter, Settings and Profiles callers can also call `init()`; startup pref is not their reader. | Ping submit is a diagnostic handoff, **not evidence of an HTTP request**. Check effective Glean upload/transport in the built product and requests observed at startup and on non-startup init; don't broaden startup pref semantics. |
| Idle measurements and archive scheduling | `BackupService.sys.mjs:4968–5027` calls `takeMeasurements()` before checking `scheduled` and archive status. `:4396–4444` samples disk space/resource sizes and records Glean metrics; scheduled/archive gates govern normal archive dispatch only. | This proves a conditional local sampling path even when scheduled is false; not a demonstrated outbound request. Record whether the module goal also explicitly includes stopping local sampling; audit Glean collection separately from transport. |
| Regeneration and queued auto work | `BackupService.sys.mjs:1388–1397` debouncer and `:4955–4961` lead to `createBackupOnIdleDispatch()`; `:5123–5181` captures scheduled value and, even when false, can check a local path and remove an old archive in `finally`. | Local I/O/deletion risk, **not HTTP proof**. Verify native gates, old-file state and already-queued work independently; decide if local-background policy requires a control before choosing a guard. Do not silently delete existing user data to test this. |
| Post-recovery ping | `BackupService.sys.mjs:4031–4101` handles local recovery file, records restored-profile metric and calls `GleanPings.postProfileRestore.submit()`; restore completion calls `profileRestore.submit()` at `:3343`. `backup/pings.yaml:8–36` defines separate pings (profile-restore includes client ID). | A previous manual restore may precede a later unattended startup submit. Measure transport in that scenario; do not infer consent for every later request from the earlier restore. Preserve recovery work, removal and resolver. |
| Backup templates and URL values | `BackupService.sys.mjs:1205–1222` schema fetch uses `chrome://`; `:2372–2455` template/resources are chrome URLs and `resolveDownloadLink()` (`:1544–1566`) returns a configured URL string without requesting it. | Neither `fetch(chrome://…)` nor a returned HTTPS link proves a Backup-owned remote request. Audit archive rendering with source-resolved URI and actual runtime requests; avoid a fictitious URL switch. |
| Backup add-ons vs extension migration | `backup/resources/AddonsBackupResource.sys.mjs` copies local metadata and XPI for recovery. Chrome migration instead reaches `MigrationUtils.installExtensionsWrapper()` → `AMBrowserExtensionsImport.stageInstalls()` → `AddonRepository._fetchPaged()` and `ServiceRequest` GET. | The AMO request is real source-level network capability, but not on the local Backup recovery call chain. Track its effective native migration gate and runtime proof under the owning migration/extensions module; do not absorb it into Backup's patch or erase it from the cross-module privacy inventory. |

### DAG trace performed (not inferred from function names)

The required static trace was run against ESR 153 with the handbook callchain analyzer from `firefox-release/tools/callchain/`, using `--root /home/claude/projects/lacuna/firefox-esr-153.x`. Its JSON result for `BackupService.init` correctly enumerated local callees but returned no callers for class-qualified/dynamic lazy calls; therefore its caller result is incomplete and was cross-checked against an exact-source inventory. The inventory found these production edges:

```text
BrowserGlue startup condition(browser.backup.enabled)
  └─ lazy.BackupService.init()
       ├─ GleanPings.profileRestore.submit()
       ├─ checkForPostRecovery()
       │    ├─ IOUtils.exists/readJSON/remove(post-recovery)
       │    ├─ restoredProfileLaunched.record()
       │    └─ GleanPings.postProfileRestore.submit()
       ├─ initBackupScheduler()
       │    └─ idle / Places / AddonManager / storage / sanitizer observers
       └─ initStatusObservers()

BackupUIParent / Settings / ProfilesParent / ASRouter / AboutWelcome
  └─ BackupService.init() or init().postRecoveryComplete

idle observer ──onObserve("idle")──> onIdle()
  ├─ first idle: takeMeasurements()
  │    ├─ disk-space/profile/resource measurement
  │    └─ Glean.browserBackup.* recording
  └─ scheduled && archive enabled && due
       └─ createBackupOnIdleDispatch()
            ├─ shouldAttemptBackup()
            └─ idleDispatch callback
                 ├─ if captured scheduled: createBackup()
                 └─ finally: maybeCleanupDesktopIni() + IOUtils.remove(old archive)

profile/storage deletion observers ──> debounceRegeneration()
  └─ DeferredTask after debounce
       └─ archive enabled && not aborted
            └─ createBackupOnIdleDispatch() [does not itself re-read scheduled]

BackupUIParent user messages
  ├─ TriggerCreateBackup ──> createBackup(reason=manual)
  ├─ EnableScheduledBackups ──> setScheduledBackups(true) + createBackup(reason=first)
  ├─ DisableScheduledBackups ──> cleanupBackupFiles() + setScheduledBackups(false)
  └─ restore / file chooser / encryption operations ──> restore/create/local data paths
```

The trace establishes the actionable gap: `browser.backup.scheduled.enabled=false` blocks the normal idle branch in `onIdle()`, but it does **not** block first-idle `takeMeasurements()` or the regeneration DeferredTask. Those are local I/O/collection effects, not yet HTTP. The direct Backup `fetch()` calls resolve `chrome://` archive/schema assets; `resolveDownloadLink()` only returns a URL string. Backup-owned outbound transport is therefore not a separate `fetch()` DAG: its only identified network-capable edge is `GleanPings.*.submit()` into shared Glean.

Source evidence describes reachable code, not whether the packaged profile executes it. No captured HTTP traces, effective deployed prefs, build-feature proof or manual/Profiles runtime verdict are provided by this document.

## 2. Compare native controls and identify remaining gap

- Current `102-browser/102-browser-prefs.json` sets `browser.backup.enabled=false`, `browser.backup.scheduled.enabled=false` and five `browser.backup.template.fallback-download.*` defaults to `""`. `browser/app/profile/firefox.js:3489–3500` declares the first two (upstream scheduled already false) plus platform-dependent archive/restore prefs. Keep values and implementation distinct: file configuration is not proof of effective values or product traffic.
- `browser.backup.enabled` covers **BrowserGlue's startup call to init only**. It is the correct startup gate, but it is not a global `BackupService.init()` master: non-startup `BackupService.init()` calls are legitimate independent entries. Do not blanket-return from `init()`, because BackupUIParent, Profiles, Settings, ASRouter and AboutWelcome share that initialization path. Instead control its uninitiated diagnostics side effects separately. `scheduled=false` covers normal idle archive creation, not pre-gate measurements or all dispatcher-local cleanup. `archive.enabled`/`restore.enabled` have platform, encryption and other existing constraints; do not replace their status logic or use them as a telemetry master.
- `142-toolkit/142-datareporting-prefs.json` sets native `datareporting.healthreport.uploadEnabled=false`. ESR 153 `toolkit/components/glean/src/init/mod.rs:44–53` passes `upload_enabled || recording_enabled` to Glean; `upload_pref.rs:77–96` observes that pref and test localhost setting. `viaduct_uploader.rs:46–67` has a conditional `disable_upload`/localhost fast path and `:80–98` a POST path. `142-toolkit/142-toolkit-glean.patch` requests compile-time upload disable. These are **native/global controls, not a Backup diagnostic switch**, and no effective binary or profile behavior has yet been proven. Recording can also differ from uploading; a collection-mode transition can cause a deletion-request ping (`upload_pref.rs:89–96`). Explicitly audit effective settings, test port, build feature, capture and temporal pref changes before deciding that a Backup-specific submit guard is necessary for P1.

**Current research decision:** Do not add a Backup-local network switch merely because the module has local work or Glean calls. The identified submit edges are owned by shared Glean, and Lacuna already has the cross-module control `142-toolkit/142-toolkit-glean.patch` requesting unconditional `glean_disable_upload`, plus `datareporting.healthreport.uploadEnabled=false`. That control is the required path to meet P1 for Backup pings; it must be applied and verified in the integrated build. Until then, transport is UNKNOWN—not permission to leave it uncontrolled and not proof of PASS.

The remaining Backup-local gap is confirmed background data collection and automatic regeneration/local cleanup. These are privacy-relevant uninitiated effects even when transport is disabled: `takeMeasurements()` reads profile state and records Backup metrics; the regeneration DeferredTask can enter `createBackupOnIdleDispatch()` without re-reading `scheduled`, allowing the original cleanup path to run without creating a replacement archive. They are distinct from Glean transport, but the repo goal requires suppressing both.

## 3. Plan minimal control only for proven residual behavior

1. In `102-browser/102-browser-prefs.json`, retain native defaults `browser.backup.enabled=false`, `browser.backup.scheduled.enabled=false`, and empty fallback-download URLs. In `142-toolkit/142-datareporting-prefs.json`, retain `datareporting.healthreport.uploadEnabled=false`. Verify generated prefs, package inclusion and effective profile values separately.
2. Integrate the existing `142-toolkit/142-toolkit-glean.patch`, which unconditionally enables `glean_disable_upload`; this is the shared transport control for Backup `GleanPings.*.submit()` and is not duplicated in Backup.
3. Add the following `patch.*` defaults to the Backup prefs artifact, with true/missing enabling the protective interception and false following the original path:
   - `patch.browser.backup.measurements.enabled=true`: guard `BackupService.takeMeasurements()` before profile reads or Glean metric recording. The async method must return its normal resolved shape; no archive, restore or manual operation is skipped.
   - `patch.browser.backup.regeneration.enabled=true`: guard the `#regenerationDebouncer` callback before `createBackupOnIdleDispatch()`. A skipped queued regeneration must not enter the dispatcher or its `finally` cleanup, and must not alter manual create/restore. False follows the original callback unchanged.
   - `patch.browser.backup.init-diagnostics.enabled=true`: guard only init-triggered `GleanPings.profileRestore.submit()` and post-recovery `GleanPings.postProfileRestore.submit()`. `BackupService.init()`, `checkForPostRecovery()` file processing, promise resolution, scheduler setup and shared callers continue unchanged. Manual restore telemetry at the separate user-action call site is not covered by this startup guard.
4. Create the planned `102-backup.patch` only at these existing behavior points. Do not blanket-return from `BackupService.init()`, add a native-master consumer, redesign the DAG, add a queue/state machine, or create cross-module inheritance. `*-todo.md` owns this rationale and verification; `*-prefs.json` owns defaults; `*.patch` owns only the three evidenced interceptions. `100-custom` integration is last.

## 4. Falsifiable acceptance and protection of shared paths

| Requirement | Necessary later evidence (not yet PASS) |
|---|---|
| P1/P4: no uninitiated outbound Backup request | First prove integrated `142-toolkit-glean.patch` is applied and `datareporting.healthreport.uploadEnabled=false` reaches the effective profile; then capture clean startup, idle, regeneration, non-startup init and post-recovery startup with user-action timestamps and transport destinations. Distinguish HTTP request, ping submit and local I/O. Any request escaping the shared Glean control reopens the control decision; no Backup-local submit guard is accepted merely from static call presence. |
| Native control is actually delivered | Inspect generated prefs, packaged/default and effective profile values, relevant native reader and compiled Glean feature; no assumption that a JSON file or source patch equals the delivered binary. |
| Background data collection, init diagnostics and regeneration are stopped | With the three patch defaults true/missing, idle must not read measurement inputs or record Backup metrics; init must not submit profile/post-recovery diagnostics; queued regeneration must not enter dispatcher or cleanup. With each switch false, its original path remains available for controlled compatibility checks. |
| P2/P3: manual and shared contracts hold | With original native allow conditions, manual create/restore/import, encryption, Profiles copy/edit and post-recovery still function; original result/exception, resolver, timer, staging/manifest and existing data lifecycle remain unchanged. Check native-denied states too. AMO migration is evaluated independently. |

Static source and this todo are research evidence, not product acceptance. Coding-stage manual live diagnostics and independent Testing on a fixed committed state must stay separate. Record each test case ↔ handbook requirement, captured evidence, unresolved platform/build conditions and owner decision before marking a final status.

## Changelog

### 2026-10-29 — Artifact act and structural verification

- Set lifecycle to `patch_created` and registered `102-backup.patch` plus the three protective pref defaults.
- Generated the patch canonically from the ESR 153 source diff; it contains four textual hunks covering three logical guards, then restored the ESR source byte-identically.
- Verified JSON/schema, todo metadata, scoped diff shape, patch applicability, fallback polarity and source boundaries.
- Build integration, generated/effective prefs, runtime manual/shared flows, and captured network behavior remain unperformed and are not PASS claims.

### 2026-10-29 — Goal-first re-research

Added the required bounded `trace_dag.py` source manifest, callchain flattening, directional UNKNOWN handling and DAG-evidence-to-plan gate. The solidified plan now treats `takeMeasurements()`, init-triggered diagnostics and queued regeneration as privacy-relevant uninitiated effects, not merely local non-network activity. It uses existing native prefs and shared Glean upload disable, plus three narrowly scoped Backup `patch.*` guards; it does not blanket-block `BackupService.init()` or redesign business logic.

Supersedes this todo's 2026-10-15 conclusion that portable Lacuna must remove manual Backup or that every caller must obey `browser.backup.enabled`. Source evidence for native startup control, local background work, Glean submissions and AMO ownership is retained with explicit network-proof limits. The three Backup guards are now represented by the approved prefs and patch artifacts; build/runtime/network/product acceptance remains a separate UNKNOWN boundary.
