---
number: 102
directory: browser
module: sessionstore
status: no_patch_needed
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-03
---

# 102-browser-sessionstore

## Conclusion

Research report: [`2026-10-29-esr-153-102-browser-sessionstore-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-sessionstore-research-report.md)

- Patch: none
- Prefs: none
- Session store is local-only (saves/restores tabs). No network activity. No patch needed.

### 2026-10-29 - Parent research integration

- Parent integrated two completed read-only reviews into [`2026-10-29-esr-153-102-browser-sessionstore-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-sessionstore-research-report.md).
- Retained `no_patch_needed`; no sessionstore source or pref change is indicated.
- Bounded the conclusion to local profile persistence, logging, packaged-resource validation, and restore orchestration.
- Preserved the distinction between sessionstore-owned local I/O and restore-triggered page navigation/speculative connections.
- Retained UNKNOWNs for exact call-chain coverage, effective prefs, runtime/profile/network behavior, and global telemetry.
- No build, runtime, or network acceptance is claimed.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed:** Fixed team and parent performed a bounded comparison of 140/153 sessionstore (28 current production files / 19 deltas): SessionFile/Writer/Saver/Startup write profile JSON to local disk; SessionLogger performs LogManager file logging; SessionWindowUI/closed-tab helpers handle user restoration; PageWireframes produces local SVGs. `validateState`'s fetch points to packaged `resource:///modules/sessionstore/session.schema.json`, not an external service. No new autonomous remote-service sink was found.
- **Existing I/O limitations:** Both 140 and 153 have `restoreTabContent`/`_restoreTabEntry` navigation, as well as `prepareConnectionToHost`/hover speculative connect. These tab content/connection paths mean the original "No network activity" cannot serve as absolute proof of zero network activity; this round does not disable existing restore functionality or establish a new policy because of it. Existing `speculative parallel-limit=0` and Places/URLbar `flags=false` are pref evidence, not runtime proof for this item.
- **153 helper check:** SessionStore's `setIcon` call corresponds to `browser/components/tabbrowser/content/tabbrowser.js`, which only allows `chrome`/`about`/`resource`/`data` before assignment. Removal of the old `iconLoadingPrincipal` parameter is an upstream API change; review citations referencing wrong 140 line numbers / old tabbrowser paths were excluded and corrected, and not used as 153 evidence.
- **Status conclusion / UNKNOWN:** Retained `no_patch_needed`; this round did not confirm any new module regression or unfinished source work. Original f78d goal/rules/body and `security_audit` date are preserved, with only this section appended and `last_updated` updated; no build/runtime/profile/network tests were run, page activity and global Glean transport outcomes remain unknown, and no source/pref changes were made.
