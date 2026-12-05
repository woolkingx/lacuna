---
number: 142
directory: toolkit
module: crashreporter
status: no_patch_needed
last_updated: 2026-12-03T20:22:00+08:00
security_audit: 2026-01-03
---

# 142-toolkit-crashreporter

## Conclusion

- Patch: none
- Prefs: none
- Crash reporter has no autonomous network activity (requires explicit user action to submit). No patch needed.

### 2026-10-15 - ESR 153 non-audit check notes

- **Goal -> Existing compile-off, no new decision added:** `--disable-crashreporter` in `firefox-patch/mozconfig:23-25` and `mozconfig.linux:22-24` maps via `toolkit/moz.configure:3474-3482`; `toolkit/crashreporter/moz.build:31/72-75/100` builds native reporter / client app / `CrashSubmit` only in the enabled branch. `toolkit/components/crashes/moz.build:18+` separately gates generated `CrashManager`, `CrashService`, `RemoteSettingsCrashPull`, and manifest; `BrowserGlue.sys.mjs:959-964` also gates startup on `AppConstants.MOZ_CRASHREPORTER`. When built with existing settings supplied, no gap requiring a new source patch was established for this entry, so bounded `no_patch_needed` is retained; freedom from autonomous network does not rely solely on a UI pref.
- **Original always-user text must be scoped to enabled variant:** `auto_submit` in Rust `config.rs:177` can be enabled via env, `logic.rs:109` runs `send_crash_ping` first before UI/auto branching at 115, and `settings.rs` `submit_report` defaults to `true`; thus original "requires explicit user action" cannot serve as a universal theorem for all builds/modes. fixed140 already had the pre-UI ping and `Glean ConfigurationBuilder(true)`, not a new 153 leak; 153 `glean.rs:35-66` adds reading `profile/prefs.js` `healthreport-upload`, yet still falls back to `true` when profile/file/key is missing or read fails. Template `healthreport=false` is not a guarantee for all standalone/pre-profile SDK scenarios; do not invent new knobs or re-enable the disabled reporter here.
- **On-demand metadata / submission differ:** `browser/modules/ContentCrashHandlers.sys.mjs:803` calls `toolkit/components/crashes/RemoteSettingsCrashPull.sys.mjs.start`, which reads `browser.crashReports.onDemand` at line 31 (`StaticPrefList.yaml:1504` native `true`), creates the `crash-reports-ondemand` RS client at lines 68-73, and runs `get`/listens to `sync`; `CrashService` does not own this fetch, nor can shared `autoSubmit2=false` be said to block all metadata queries. This is a conditional capability when reporter is enabled, not an observed request; existing compile/startup gates above cover approved configuration without adding `onDemand=false` or endpoint policy.
- **Scope / UNKNOWN:** Shared `sendReport`/`autoSubmit` defaults and manual consent, local dump/metric, and Glean uploader/ASAN/OS each have distinct boundaries; preserve all original Goals and existing off decisions without generalizing network-free status across all crash variants/full SDK/system-wide. Inspected sources match HEAD; this round did not supply `.mozconfig`/build/run, so actual binary/profile/deployment/traffic remain UNKNOWN—do not downgrade this entry solely due to shared build unknowns or claim product acceptance.
- **Metadata:** Preserved original `f78d` full body, `no_patch_needed`, and `security_audit: 2026-01-03`; only updated `last_updated` and this section, with no source/prefs/patch/build-config/sibling changes and no imported sibling dates.

### 2026-12-03 - ESR 153.8 On-Demand Crash Pull defense-in-depth todo

- **Observed:** `toolkit/components/crashes/RemoteSettingsCrashPull.sys.mjs:15,31` uses `browser.crashReports.onDemand` (default `true`) to subscribe to the Remote Settings `crash-reports-ondemand` collection; there is also `browser.crashReports.cleanupCheck.enabled = true`.
- **Boundary:** Currently `--disable-crashreporter` disables `toolkit/components/crashes/moz.build` at compile time, but `prefs-template.js` did not yet explicitly set `browser.crashReports.onDemand = false` and `browser.crashReports.cleanupCheck.enabled = false`.
- **Resolved:** Added `browser.crashReports.onDemand = false` and `browser.crashReports.cleanupCheck.enabled = false` in `102-browser-prefs.json` as defense in depth (keeping `no_patch_needed`).
