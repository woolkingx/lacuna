---
number: 102
directory: browser
module: spotlight
status: no_patch_needed
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-03
---

# 102-browser-spotlight

## Conclusion

Research report: [`2026-10-29-esr-153-102-browser-spotlight-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-spotlight-research-report.md)

- Patch: none
- Prefs: none
- Spotlight messaging is UI-only, controlled by ASRouter. No independent network activity. No patch needed.

### 2026-10-29 - Parent research integration

- Parent integrated three completed bounded reviews into [`2026-10-29-esr-153-102-browser-spotlight-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-spotlight-research-report.md).
- Retained `no_patch_needed` for Spotlight itself; no independent fetch/upload path was established.
- Bounded the conclusion to the shared UI/dialog controller and preserved ASRouter/provider acquisition, direct callers, CSP-permitted images, telemetry transport, and backup/AI ownership as separate boundaries.
- Preserved UNKNOWNs for caller reachability, content provenance, effective profile/package state, runtime resource loads, telemetry delivery, and build/runtime/network acceptance.
- No build, runtime, or network acceptance is claimed.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed:** Fixed team and parent compared `browser/components/asrouter/modules/Spotlight.sys.mjs` and `browser/base/content/spotlight.html`/spotlight.js. 153 module changes involve dialog lifecycle/close/metrics context and blocking, with no new request operations added. The shell consists of local chrome resources, though 140 already has a CSP permitting images from specified remote hosts; data sources/actual rendering cannot be inferred as network-free solely from the local shell.
- **Caller check:** Spotlight is a shared UI, and not all callers go through ASRouter. migration/messagepreview already existed in 140; the 153 `BrowserGlue` default prompt goes through `DefaultBrowserCheck`'s `willPrompt` decision, where the actual `browser/components/shell/ShellService.sys.mjs` reader returns false for the existing `browser.shell.checkDefaultBrowser=false`, suppressing this startup display path—though this does not mean startup prefs/telemetry bookkeeping are completely skipped. `FeedbackModal.open` is a user trigger/ASRouter message; new feedback payloads in source may be passed with telemetry context on primary-button actions, without selecting AI data policy here.
- **Dependency limitations:** HTML added a backup widget import; `turn-on-scheduled-backups.mjs` defining the component itself does not mean `connectedCallback` executes, and `InitWidget` post-render and existing Backup source gate gaps must still be handled by the existing backup audit. `AWTelemetry` dispatch already existed in 140; the two ASRouter loader guards do not prove all dialog callers/content/actions are gated.
- **Status conclusion / UNKNOWN:** Retained `no_patch_needed`; checked deltas/callers did not prove any new autonomous request requiring a Spotlight patch. Original f78d goal/rules/body and `security_audit` date are preserved, with only this section appended and `last_updated` updated. Content-dependent resources, actual caller execution/profile/package/runtime network were not verified, no build/runtime tests were run, and this does not claim global zero-network or completion of other audits.
