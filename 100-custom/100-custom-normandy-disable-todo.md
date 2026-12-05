---
number: 100
directory: custom
module: normandy-disable
status: patch_created
patch_file: 100-custom-normandy-disable.patch
last_updated: 2026-10-15T12:48:21+08:00
patch_created: 2026-03-12
---

# 100-custom-normandy-disable

## Conclusion

- Patch: 100-custom-normandy-disable.patch
- Prefs: none (compile-time removal makes runtime prefs unnecessary)
- Normandy (experiment/rollout system) and Health Report disabled at compile time via `MOZ_NORMANDY=False` and `MOZ_SERVICES_HEALTHREPORT=False`. Follows Tor Browser approach (BB 41635). Supersedes the previous runtime pref approach (`100-app-normandy-todo.md`, now deleted).

## Patch Strategy

Three-file compile-time disable:

1. **browser/moz.configure** -- `MOZ_NORMANDY=False`, `MOZ_SERVICES_HEALTHREPORT=False`
2. **browser/components/BrowserComponents.manifest** -- `#ifdef MOZ_NORMANDY` guard on `Normandy.uninit`
3. **toolkit/components/moz.build** -- normandy build dir conditional on `CONFIG["MOZ_NORMANDY"]`

## Related Changes

- 100-app-prefs.json: removed 5 Normandy runtime prefs (no longer needed)
- 100-firststartup.patch: renamed to `.disabled` (redundant with compile-time flag)

## Reference

- `konform/patches/tb/bb41635-disable-normandy.patch`
- `konform/patches/disable-data-reporting-at-compile-time.patch`

## Changelog

### 2026-03-12 - Initial creation

- Compile-time Normandy disable targeting firefox-esr 140.1.0
- Replaces previous runtime pref approach

### 2026-10-15 - ESR 153 Recheck Notes

- The original body of this document has been restored to the final ESR 140 version (`f78d2371f0c`); this section only appends check records. The original goal, strategy, structure, and metadata remain unchanged, and the original `patch_created` does not indicate ESR 153 acceptance.
- **Observed:** The fixed three-member team sequentially provided read-only evidence, and parent verified that the current patch matches the three-file source diff in ESR 153 and passed the reverse applicability check; changes consist of two compile flags set to False, a shutdown manifest guard, and a Normandy build directory gate. This check only proves mechanical correspondence between the edited source and the patch.
- **Observed:** `toolkit/components/normandy/moz.build` includes `jar.mn`, which provides `resource://normandy` resources; retained `nimbus/ExperimentAPI.sys.mjs`, `nimbus/lib/ExperimentManager.sys.mjs`, `messaging-system/targeting/Targeting.sys.mjs`, and `utils/ClientEnvironment.sys.mjs` still have paths using shared modules from it. Disabling Health Report also does not equal disabling `MOZ_DATA_REPORTING`, whose configure condition additionally includes telemetry, crashreporter, and Normandy.
- **Inferred:** Unclosed resource dependencies exist between excluding Normandy packaging and retained modules; startup/shutdown guards are insufficient to prove all retained callers are safe. Actual runtime failure cannot yet be claimed.
- **UNKNOWN:** Actual configure values, generated resource mappings, runtime behavior of related paths, and fresh-profile network outcome. No configure, build, or runtime test was run in this round.
- **Check conclusion / Pending decision:** ESR 153 acceptance for 100 is not yet complete. How to handle shared modules remains unapproved; keeping necessary shared resources or adjusting callers are only candidate options, without rewriting the original decision or expanding source/patch scope based on this. Related handbook references are existing `docs/handbook/doctrine.md` (P1–P3) and `proof.html` (Smoke Check); no corresponding build/smoke acceptance evidence exists yet.
- **Same-day follow-up check:** Compared the original 140 patch (`f78d2371f0c`) against the 153 patch, rather than comparing only against unpatched upstream. The original patch also contained `MOZ_APP_VENDOR="Lacuna"`; removing this hunk earlier lost the original override, which has now been restored in the ESR 153 source and regenerated into the patch via `git diff` across the three files. All original patch effects—the two flags, shutdown guard, vendor, and conditional directory gate—are preserved; no other config was found assuming or conflicting with the vendor owner.
- **Same-day verification:** Readback by parent and advisor-file confirmed source/patch are byte-identical, 8 insertions / 4 deletions across three files, and `git diff --check` passed; both parent's reverse check on edited source and forward `git apply --check --cached` on scoped HEAD index passed without modifying the index. The shutdown guard is still missing in upstream 153 and is not redundant. These are source/artifact parity and mechanical applicability evidence, not build/runtime evidence.
- **Risk classification note:** The main shared Normandy resources across Nimbus/messaging/utils and profile state already existed in the pinned ESR 140 source; 153 removed one direct CleanupManager dependency in RemoteSettingsExperimentLoader. Inherited risks cannot pass as verified safe, but should not be uniformly classified as new 153 regressions, nor should exhaustive upfront lookup be a gate for restoring existing patch effects.
- **Current bounded conclusion:** ESR 153 source/artifact parity review for the original 140 patch effects passed; product build/runtime acceptance remains open. Generated resources, effective configure values, existing profiles, vendor-derived paths, and network behavior remain UNKNOWN and will continue to be filled in along subsequent relations; no shared-resource architectural change is approved, and no commit/push was performed.
