---
number: 142
directory: toolkit
module: datareporting
status: prefs_only
last_updated: 2026-10-15T17:35:34+08:00
---

# 142-toolkit-datareporting

## Conclusion

- Patch: none
- Prefs: 142-datareporting-prefs.json
- Data reporting prefs (health report, telemetry upload policy). Compile-time telemetry disable handled by 124-toolkit-telemetry-default and 124-toolkit-glean. These prefs provide runtime defense-in-depth.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / all three controls:** Own JSON and template consistently set one entry each to false: datareporting.policy.dataSubmissionEnabled, datareporting.healthreport.uploadEnabled, datareporting.usage.uploadEnabled. all.js:3724–3741 sets true under MOZ_DATA_REPORTING / desktop MOZ_SERVICES_HEALTHREPORT conditions; the original false declaration for healthreport in StaticPrefList.yaml:2561 is a separate layer, so conditional effective defaults must not be conflated as inherently false or uniformly true across all builds. fixed140 already had the same usage / healthreport roles, so these are not new invalid 153 keys.
- **JS requirement -> reader:** In toolkit/components/telemetry/app/TelemetryReportingPolicy.sys.mjs, the getter at line 424 and canUpload at line 810 reject via policy false; TelemetrySend.sys.mjs:1586 additionally checks policy, 1604–1628 checks official/unified/FHR, etc., while 864–878 clearing crash annotations is a distinct effect. healthreport=false does not eliminate the sendingEnabled deletion special-case; UsageReporting.sys.mjs:39/53 disables the usageReporting ping via usage false, while usageDeletionRequest at line 49 is independently enabled and lines 154–163 can submit on a falling-edge. Existing deletion behavior is preserved; no new exception policy is added here, nor is it claimed that all transports are offline.
- **FOG / SDK scope:** toolkit/components/glean/src/init/upload_pref.rs:81–96 determines set_collection_enabled from healthreport upload and negative-port recording; a negative telemetry.fog.test.localhost_port can retain recording, but viaduct_uploader.rs:46–51 directly fakes success, so outbound bypass must not be falsely reported merely because recording=true. Standalone crashreporter separately reads profile/prefs.js and can default to true on missing/readfail, handled by the existing compile-off owner; do not use this template value to claim all SDK / pre-profile contexts are disabled, nor equate local records with transmission.
- **Original Goal / compile division:** Runtime defense-in-depth indeed has the three effective readers above, so bounded prefs_only is retained rather than downgrading merely because other source owners are pending. Original 124 references and full text are preserved; current counterparts are 142-toolkit-telemetry-default.patch (forcing TelemetryPrefValue false) and 142-toolkit-glean.patch (adding glean_disable_upload to gkrust features), which do not remove the entire SDK, nor does this entry claim they are already applied or all modes are accepted. Neither the three runtime controls nor the original compile-layer goals are trimmed, and no values are changed or new policy selected.
- **metadata / UNKNOWN:** Preserved full f78d body / three false values, only updating last_updated and appending this section; originally had no patch_created / security_audit, so no dates are imported from sibling entries. Did not modify source / prefs / patch / template / sibling, and ran no build or runtime tests; actual profile / build / all SDK / network acceptance remains UNKNOWN, and limited source evidence is not generalized as full product disablement.
