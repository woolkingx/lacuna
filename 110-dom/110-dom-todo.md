---
number: 110
directory: dom
module: dom
status: patch_created
patch_file: 110-dom.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-12-02
---

# 110-dom

## Conclusion

- Patch: 110-dom.patch
- Prefs: 110-dom-prefs.json
- DOM-level prefs (Web Push, notifications, misc API restrictions) plus `MediaMetadata::FetchArtwork()` guard (`patch.dom.mediasession.enabled = true`) to prevent unprompted MediaSession artwork fetches without breaking playback JS APIs.

## Changelog

### 2026-12-03 - Status Converged to patch_created (ESR 153 Porting and apply-check Confirmed)

- Confirmed that the ESR 153 patch/prefs for this module completed migration in this round and passed `git apply --check`; formally converged status from `audit_pending` to `patch_created`. Original files are backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via live tests after build.

### 2026-12-02 - Removed Dead MediaSession Key and Added FetchArtwork Patch

- **Decision and Prefs Update:** After checking Git history and ESR 153 source, confirmed `dom.media.mediasession.enabled` has no reader in either ESR 140 or ESR 153 (an early legacy dead key), while `MediaMetadata::FetchArtwork()` still fetches page-specified cover artwork URLs via `NS_NewChannel` + `FetchDecodedImage`. Per decision, removed the invalid `dom.media.mediasession.enabled` from `110-dom/110-dom-prefs.json` and added `patch.dom.mediasession.enabled: true` (retaining the remaining 6 active native DOM keys).
- **ESR 153 Patch Creation and Verification:** Added a `Preferences::GetBool("patch.dom.mediasession.enabled", true)` guard at the start of `FetchArtwork()` in `firefox-esr-153.x` (`508788b6f83`) `dom/media/mediasession/MediaMetadata.cpp` (without depending on `103-staticpreflist`), returning `MediaMetadataBasePromise::CreateAndResolve(aMetadata, __func__)` directly when enabled to preserve the always-resolve contract without breaking the `navigator.mediaSession` JS API. Generated `110-dom.patch` from scoped `git diff` (`diff --check` clean), reverted `MediaMetadata.cpp` with `git apply -R` (SHA256 `4069bea4b7bc9465a81210d839fa39c55b45354dc13a5eb196a319c27937c30b` matched), and passed `git apply --check` (exit 0). Original file backed up in `.trash/110-dom-esr153-20261202/`.
- **Remaining Dependencies / UNKNOWN:** Remains `audit_pending` at this checkpoint; not yet applied, `prefs-template.js` not yet generated, and not yet built—actual MediaSession playback / OS media controls / network behavior await subsequent integration and verification.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / Seven-Item Parity:** All seven `false` values in the JSON match the template item-for-item with single identical values. Six still have native readers: `dom.push.enabled` (`PushComponents.sys.mjs:20` / `PushManager.cpp:420`), `dom.battery.enabled` (`Navigator.webidl:137`, `ChromeOnly`), `dom.gamepad.enabled` (`GamepadManager.cpp:56`), `dom.serviceWorkers.enabled` (`ServiceWorkerUtils.cpp:46–50` master `false` early return), `dom.webnotifications.enabled` (`Notification.cpp:232`), and Push connection in the next bullet. These are per-layer controls and do not extend to disabling all OS capabilities or guaranteeing zero internal network traffic.
- **Do Not Misclassify Push as Dead:** `dom/push/PushService.sys.mjs:30,305–308,423` and `dom/push/PushServiceWebSocket.sys.mjs:52,470–476` read `connection.enabled` via the `dom.push.` branch, returning `null` before socket creation when `false`. Grepping only the full pref name misses indirect readers; the initial claim of no reader has been corrected—do not drop this independent connection gate just because the master pref is `false`.
- **Specific Open Gap:** `dom.media.mediasession.enabled` has no reader in ESR 153 source/definitions; `dom/webidl/Navigator.webidl:355` has no pref gate, `dom/base/Navigator.cpp:2284` instantiates `MediaSession` directly, and the `dom/media/mediasession/MediaSession.cpp:72–80` constructor also lacks this gate. Fixed 140 likewise had no such key and no gate around WebIDL line 350, so this is an inherited gap rather than an ESR 153 removal. Having `false` in JSON does not mean the restriction is active; do not substitute `media.hardware*` or other prefs with different semantics as a replacement.
- **Status / UNKNOWN:** Changed the single todo to `audit_pending`, flagging only that MediaSession intent/effect needed owner clarification and verification; kept all six remaining active `false` prefs and the original `f78d` body intact without splitting the todo, retiring keys, or adding a global API disable decision. Only this section and `status`/`last_updated` were updated; no `patch_created`/`security_audit` dates existed originally, so none are added. No source/pref/policy files were modified and no build/runtime tests were run. Actual profile/package/existing-realm/background lifecycles remain unknown; source gate verification is not full-system functional acceptance.
