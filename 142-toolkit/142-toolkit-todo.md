---
number: 142
directory: toolkit
module: toolkit
status: prefs_only
last_updated: 2026-10-15T18:26:03+08:00
---

# 142-toolkit

## Conclusion

- Patch: none
- Prefs: 142-toolkit-prefs.json
- Master index for toolkit-level prefs (misc toolkit defaults). Source patches in separate module-specific todos (region, search, etc).

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / all 13 values:** JSON matches `template:479-497`: `patch.app.update.enabled=true`, 11 native booleans `=false`, `coverage.endpoint.base=""`. Verified all keys rather than a single key; preserved all values and the master-index role. Native readers cover Unified, archive, newProfile/update/BHR/firstShutdown/shutdown-sender, and Coverage enabled/endpoint; archive controls local retention, not upload. `CoveragePing:33/48` dual-gate and `BHR:128` remain active; do not assume setting FHR `false` causes Coverage to honor the same opt-out.
- **Retired keys / specific rationale:** On source HEAD, `app.update.enabled` appears only in historical comments noting `UpdateTelemetry` removed the pref; `dailyPing.enabled` has no current reader and is not treated as an active global daily gate. Custom `app.update` markers also have no current source/authored-patch reader, as `142-update-todo` explicitly records that the Mar 12 patch was superseded by `--disable-updater`, which is still declared in `root mozconfig:36` / `Linux:31`; this is an explicit retirement/delegation rather than an unowned missing control. Native `update-config`/installation settings for `app.update.auto` are not equivalent to a permanent lock to `false`.
- **Descriptor limitations:** The JSON `"Manual updates still work"` wording cannot serve as proof of current compile-off state: `AboutDialog:14/103` etc. require `MOZ_UPDATER` to load/build updater UI. Original descriptor/values are preserved and noted as stale without self-authorizing value changes or adding a manual-update policy; the separate `update` entry still requires its own full compile/pref verification.
- **Scope / status:** Fixed three-member team and parent kept `prefs_only` per this entry's master-defaults goal; pending source-owned Region/Search/Glean/Pingsender/TelemetryDefault items are not falsely claimed as applied here, nor do sibling gaps make the master data format incomplete. This is not proof of no-network across all Toolkit/SDKs; effective binary/external env and runtime remain unknown, and config text does not constitute deployment PASS.
- **Preservation:** Preserved full `f78d` original body/Goal, updated only `last_updated` and appended facts without inventing `patch_created`/`security_audit`. Did not modify source/JSON/template/patch/siblings, did not build or run runtime tests, and did not revive retired hooks or expand product policy.
