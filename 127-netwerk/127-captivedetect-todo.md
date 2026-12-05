---
number: 127
directory: netwerk
module: captivedetect
status: no_patch_needed
last_updated: 2026-10-15T16:19:50+08:00
security_audit: 2026-01-03
---

# 127-netwerk-captivedetect

## Conclusion

- Patch: none
- Prefs: 127-captivedetect-prefs.json
- Captive portal detection pings Mozilla's canonical URL to check network connectivity. Disabled via native prefs: `network.captive-portal-service.enabled = false` stops the service, `captivedetect.canonicalURL = ""` removes the target URL as defense-in-depth. No source patch needed.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / actual configuration owner:** This JSON only contains `captivedetect.canonicalURL=""` (same value in template365); `network.captive-portal-service.enabled=false` is actually in the sibling 127-network config/template—do not falsely claim both values are in this JSON. These are requested overrides, not observed live profile effective values; this does not accept other issues in the sibling module.
- **Two distinct gates:** In 153, `netwerk/base/nsIOService.cpp:1473–1479,1617–1626` actually starts/stops the service on startup/pref change per master; `PerformCheck` in `netwerk/base/CaptivePortalService.cpp:57–90` returns when `!mStarted`/uninitialized/busy, and `Stop` cancels the timer and aborts/drops the detector. The other layer is JS `toolkit/components/captivedetect/CaptiveDetect.sys.mjs::checkCaptivePortal` around line 295+, which rejects before queuing/XHR when the constructor-cached URL is empty without falling back to a hardcoded Mozilla URL; the URL check is not mistakenly attributed to C++ `PerformCheck`.
- **Activation / qualification:** Relevant sources all match HEAD, and fixed140 preserves the same native/JS shape with no new gap seen in this captive scope. The URL is a constructor snapshot, not an arbitrary in-flight/hot URL filter; privileged recheck may still rearm the local timer, yet a stopped `PerformCheck` still will not launch a probe—do not claim all objects/timers cease to exist. Separate connectivity-service / OS network detection has its own scope; capability presence does not equal observed captive requests, nor does it justify claiming zero OS network traffic.
- **Conclusion / UNKNOWN:** Retained `no_patch_needed` and f78d full original body/`security_audit:2026-01-03` (the latter does not represent a new 153 audit); did not add `patch_created` since none existed originally. Only appended this section/`last_updated`, with no source/pref/policy changes and no build or runtime tests. If the configuration takes effect before startup/relevant checks, existing native controls suffice to disable this feature; actual profile state, prior detector state, and packet results remain unverified—do not write static checks as a global network PASS.
