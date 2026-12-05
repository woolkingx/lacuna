---
number: 102
directory: browser
module: asrouter
status: patch_created
patch_file: 102-asrouter.patch
last_updated: 2026-10-29T00:00:00+08:00
patch_created: 2026-01-03
---

# 102-browser-asrouter

## Conclusion

- Research report: [`2026-10-29-esr-153-102-asrouter-research-report.md`](../docs/report/2026-10-29-esr-153-102-asrouter-research-report.md)
- Patch: 102-asrouter.patch
- Prefs: none
- ASRouter fetches remote messaging configs (What's New, CFR, onboarding) from Mozilla servers automatically. Patch disables centralized collection at source.

## Changelog

### 2026-01-03 - Initial audit and patch

- Audit result: patch needed (automatic background fetch of remote messages)
- Strategy: disable centralized collection

### 2026-10-29 - Parent research integration

- Parent integrated the history/solution, ESR 140→153 difference, and DAG/security evidence into [`2026-10-29-esr-153-102-asrouter-research-report.md`](../docs/report/2026-10-29-esr-153-102-asrouter-research-report.md).
- Retained `patch_created`: the two existing guards still cover the direct remote HTTP and Remote Settings/attachment loaders in ESR 153.
- Preserved the boundary that local providers, Nimbus `remote-experiments`, targeting-side service activity, Spotlight telemetry, global Remote Settings sync, cached state, and already in-flight work are not proven covered by this patch.
- Runtime pref delivery, caller reachability, build/package, and network transport remain UNKNOWN; no product acceptance is claimed.

### 2026-10-15 - ESR 153 Non-Audit Check Notes

- **Observed:** Compared against original todo/patch `f78d2371f0c` and pinned ESR 140 and 153 source; the current patch keeps the two original interception points `_remoteLoader()` and `_remoteSettingsLoader()`, returning `[]` before cache/fetch/Remote Settings message and attachment handling when `patch.browser.asrouter.enabled` is true (default true), and preserving the original path when false. Provider dispatch and message-groups Remote Settings routing keep original behavior.
- **Observed:** Parent verified the source diff and patch are byte-identical, and `git diff --check`, forward apply-check against scoped HEAD index, and reverse check on edited source all passed; the three fixed-team members sequentially provided read-only reviews and found no new 153 regressions in this slice. Source/patch were not modified.
- **Document discrepancy:** The original `Prefs: none` text is retained; the actual existing pref is registered in `102-browser-prefs.json` and set to true by `100-custom/prefs-template.js`. This section only records the discrepancy without rewriting the original decision.
- **Inferred / Inherited boundaries:** Local providers are not disabled by these two gates; Nimbus/remote-experiments, global Remote Settings sync, telemetry, and other network callers are not globally disabled by this patch; early return does not clear existing cache/attachments. None of the above may substitute for a new definition of the original goal or full network acceptance.
- **UNKNOWN:** Actual profile pref delivery, runtime caller reachability, build/package, and network behavior; no configure/build/runtime test was run in this round.
- **Status conclusion:** Per the `docs/handbook/schema.md#^todo-yaml` semantics for an existing and applied patch, `patch_created` is retained; completing this round's migration check does not mean product runtime acceptance is complete. Original goal/rules/structure are preserved, with only the date updated and this section appended.
