---
number: 142
directory: toolkit
module: glean
status: patch_created
patch_file: 142-toolkit-glean.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-12
---

# 124-toolkit-glean

## Conclusion

- Patch: 124-toolkit-glean.patch
- Prefs: none (compile-time only)
- Glean telemetry upload enabled by default in official Firefox builds. Patch unconditionally enables `glean_disable_upload` Rust feature flag in `gkrust-features.mozbuild`, disabling upload at compile time regardless of `MOZILLA_OFFICIAL`. Requires full rebuild.

## Changelog

### 2026-12-03 - Converged status to patch_created (ESR 153 port and apply-check verified)

- Confirmed that the ESR 153 patch/prefs for this module completed migration in this round and passed `git apply --check`, formally converging status from `audit_pending` to `patch_created`; original files backed up in `.trash/converge-17-esr153-20261203/`, and actual runtime behavior is deferred to post-build live test verification.

### 2026-12-02 - Decision confirmed and closed viaduct_uploader.rs exceptions (Option B)

- **Owner decision:** Keep `Prefs: none` (layered separately from `142-datareporting-prefs.json`); in addition to unconditionally enabling `glean_disable_upload` in `toolkit/library/rust/gkrust-features.mozbuild`, add an early-return guard in `toolkit/components/glean/src/init/viaduct_uploader.rs`: whenever compiled with `cfg!(feature = "disable_upload")`, unconditionally return `UploadResult::http_status(200)`, closing the original `X-Debug-ID` (`debug_tagged`) and `localhost_port > 0` bypass conditions.
- **ESR 153 patch rebuild and verification:** Rebuilt `142-toolkit-glean.patch` from scoped `git diff` (`diff --check` clean) across the two sources on `firefox-esr-153.x` (`508788b6f83`), then reverted both sources with `git apply -R` (SHA256 matching) and passed `git apply --check` (exit 0). Original files backed up in `.trash/142-glean-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Kept `audit_pending`; not yet actually applied or full-rebuilt; Cargo feature resolution and actual runtime/wire behavior await subsequent integration and acceptance.

### 2026-03-12 - Initial creation

- Comment out `MOZILLA_OFFICIAL` conditional, make `glean_disable_upload` unconditional

### 2026-05-24 - Migrated from 124-toolkit/ to 142-toolkit/

- Directory collision cleanup (handbook topology debt). Patch file renamed `124-toolkit-glean.patch` → `142-toolkit-glean.patch`; YAML number 124 → 142.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / applicable but unapplied:** Actual artifact is 142-toolkit-glean.patch, fully preserving the unconditional glean_disable_upload effect. 153 forward check=0 / reverse=1; gkrust-features.mozbuild:60–61 matches HEAD and is still gated by if not MOZILLA_OFFICIAL. schema.html:141 patch_created requires exists **and applied**, so changed to audit_pending; mechanical applicability does not equal completed integration.
- **Full Goal / build graph:** Cannot substitute existing native unofficial branch feature, pref false, or unbuilt state for the full original regardless-MOZILLA_OFFICIAL goal. toolkit/library/rust/moz.build:5–7 reads the feature list and builds gkrust; gkrust-shared/ prefix is prepended at the end of the list, root Cargo depends on shared, shared/Cargo.toml:161 forwards to fog_control/disable_upload, and toolkit/components/glean/Cargo.toml:26–30 defines that feature while explicitly noting collection is retained. This chain supports the original artifact mechanism, but does not yet make both official / unofficial modes take the feature unconditionally.
- **Feature semantic boundaries:** FOG desktop init uses ViaductUploader; viaduct_uploader.rs:46–60 fakes 200 on negative localhost_port, or when port0 / no X-Debug-ID and feature enabled, while the positive port / debug-tag exceptions already existed in 140. This is not a global proof stopping local recording, all SDKs, or all transports. Standalone CrashReporter's own SDK/uploader, Android test-init uploader=None, and normal Kotlin SDK are distinct entry points; do not add platform / manual-debug policies via this entry or claim all are protected by the gkrust feature.
- **History preservation:** fixed140 remains conditional while working140 already has the unconditional effect, compared separately; f78d legacy 124 full Goal/body and cd420ffebba May24 topology migration are both preserved without scrubbing title / legacy Patch wording, and the actual artifact differs from legacy 124 only in branding comment changes. Retained patch_created:2026-03-12 without inventing security_audit from changelog dates.
- **Status / next steps:** Check by fixed trio and parent records audit_pending; remaining work is 153 source integration and subsequent acceptance originally requiring a full rebuild, without shrinking the original dual-mode Goal. Did not modify source / artifact / prefs / sibling, and ran no apply, build, or runtime tests; this round only corrects metadata and factual notes without authorizing self-directed changes to feature/SDK behavior.
