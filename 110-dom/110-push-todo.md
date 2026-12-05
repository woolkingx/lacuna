---
number: 110
directory: dom
module: push
status: no_patch_needed
last_updated: 2026-10-15T15:09:22+08:00
security_audit: 2026-01-03
---

# 110-dom-push

## Conclusion

- Patch: none
- Prefs: none
- Web Push API maintains persistent WebSocket to Mozilla push server. Critical network exposure when enabled, but native controls (`dom.push.enabled = false`) provide complete protection. No patch needed.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / Two Existing Gates:** Shared `110-dom/110-dom-prefs.json` and template lines 214–215 both set `dom.push.enabled=false` and `dom.push.connection.enabled=false`; no separate prefs file was added for this row. `dom/push/PushComponents.sys.mjs:19–28` checks the master pref before normal service import/init and throws `NOT_AVAILABLE` when `false`; `browser/components/BrowserGlue.sys.mjs:1085–1095` handles that disabled startup case. `dom/push/PushManager.cpp:420` also checks the master pref and `ServiceWorkersEnabled`.
- **Transport / Version Qualification:** `dom/push/PushService.sys.mjs:30,242–260,305` handles the connection flag/state from the `dom.push.` branch and can disconnect a running service when `false`; `dom/push/PushServiceWebSocket.sys.mjs:52,470–476` checks the relative `connection.enabled` pref before socket creation. Fixed 140 had the same bounded gates, and no new ESR 153 bypass was found. The original complete-protection conclusion is bounded by these two configured native controls and the inspected paths, and should not be treated as proof that a single master hot-toggle prevents execution across all cached or privileged direct imports.
- **Conclusion / UNKNOWN:** Keep `no_patch_needed`, retain the original `f78d` body and `security_audit: 2026-01-03`, and only append this section and `last_updated`; the shared DOM `audit_pending` status was solely due to the separate MediaSession effect and does not imply these two live Push controls failed. No source/pref/policy files were modified and no build/runtime tests were run; effective profile/package/existing-connection timing has not yet been live-tested, nor are conclusions drawn about OS notifications or zero overall network traffic. Do not request a new patch based on generic runtime unknowns.
