---
number: 127
directory: netwerk
module: portal-service
status: no_patch_needed
last_updated: 2026-10-15T16:25:13+08:00
---

# 127-netwerk-portal-service

## Conclusion

- Patch: none
- Prefs: none (covered by 127-captivedetect)
- Captive portal service protection documented in 127-captivedetect-todo.md. Three-layer defense: native pref disable, empty canonical URL, runtime pref guard. This is a supplementary audit note; see 127-captivedetect for the authoritative record.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / supplementary record and owner:** This item has no independent patch/prefs; the referenced authoritative `127-captivedetect-todo.md` actually exists and has checked sibling 127-network's master false and captivedetect JSON's empty URL. Maintain this existing authority boundary without creating a second control/acceptance registry or importing that record's historical Jan 03 `security_audit` into this entry.
- **Three-layer semantic qualification:** The actual native mechanism is `nsIOService` calling Start/Stop by pref at startup/runtime change, C++ `CaptivePortalService::PerformCheck` checking initialized/busy/`mStarted`, and JS `CaptiveDetect.sys.mjs::checkCaptivePortal` rejecting a constructor-cached empty URL before queuing/XHR. The runtime layer is a pref-driven native state gate, not C++ reading an extra custom key or three separate pref guards. Retain the original wording without fabricating extra protection or adding a source patch because of it.
- **History and non-self-authorization:** Older 8f5 notes once listed `patch.network.captive-portal-service.enabled=false` and blank `canonicalContent`; the current f78 body and existing artifacts have no such independent custom knob, so do not claim it currently has a reader or is deployed, nor unilaterally revive or alter values here. Current authoritative native controls already fulfill the stop-probe goal when the requested configuration is active, with no evidence requiring a third independent custom effect; do not select a new policy from legacy wording.
- **Conclusion / UNKNOWN:** Retained `no_patch_needed` and f78d full original body, only appending this section/`last_updated`; did not add `patch_created`/`security_audit` since none existed originally. This does not mean all objects/timers disappear, nor is it a hot URL filter or connectivity/OS/global-network PASS. No source/pref/policy changes and no build/runtime tests performed; actual profile deployment, prior detector/local timer, and traffic remain unverified in the authoritative record and are not falsely closed in this supplement.
