---
number: 154
directory: netwerk
module: useragent
status: patch_created
patch_file: 154-netwerk-useragent.patch
last_updated: 2026-12-08T22:25:00+08:00
patch_created: 2026-03-12
---

# 154-netwerk-useragent

## Conclusion

- Patch: 154-netwerk-useragent.patch
- Prefs: none (compile-time only)
- Prevents rebranded app name from leaking in User-Agent string (`nsHttpHandler.cpp` `isFirefox = true` additive override after `mAppName.EqualsLiteral("Firefox")`) while preserving `#ifdef XP_WIN` around `UA_SPARE_PLATFORM` so Linux keeps its Doctrine P5d `X11;` platform token (`X11; Linux x86_64`). Compile-time switchless UA guard + native platform token alignment.
- **2026-12-08 (Batch 3 `OPT-07`):** Restored upstream `#ifdef XP_WIN` guard around `UA_SPARE_PLATFORM` (fixing the Linux `X11; ` omission against P5d) and preserved `bool isFirefox = mAppName.EqualsLiteral("Firefox");` additively before forcing `isFirefox = true;` (Principle 5).

## Changelog

### 2026-12-03 - Status converged to patch_created (ESR 153 port and apply-check confirmed)

- Confirmed that the ESR 153 patch/prefs for this module were migrated in this round and passed `git apply --check`; formally converged status from `audit_pending` to `patch_created`. Original files backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via post-build live tests.

### 2026-12-02 - Decision confirmed to keep original design and patch rebuilt for ESR 153

- **Decision:** Keep the original compile-time-only change (`Prefs: none`): define `UA_SPARE_PLATFORM` across all platforms and force `bool isFirefox = true;` in `netwerk/protocol/http/nsHttpHandler.cpp` (verified against the reference project to be more complete than only changing `MOZ_APP_UA_NAME`, without requiring global RFP).
- **ESR 153 patch rebuild & verification:** Rebuilt `154-netwerk-useragent.patch` from scoped `git diff` (`diff --check` clean) against `firefox-esr-153.x` (`508788b6f83`) `netwerk/protocol/http/nsHttpHandler.cpp` (aligned with ESR 153 blob index and line numbers), then restored source with `git apply -R` (SHA256 `7868ed79073ebb741ffce174d6962d8f431a40779ce8e839b52ad13db530070e` matches) and passed `git apply --check` (exit 0). Original files backed up in `.trash/154-useragent-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Status remains `audit_pending`; not yet applied or built, with actual HTTP/JS UA output pending subsequent integration and acceptance.

### 2026-03-12 - Initial creation

- Two compile-time changes in nsHttpHandler.cpp

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / both effects unapplied:** Forward check returned 0 / reverse 1; `nsHttpHandler.cpp` matches HEAD. L119-122 still defines `UA_SPARE_PLATFORM` only under `XP_WIN`; L1069 still checks `mAppName.EqualsLiteral(Firefox)`, and L1075+ appends a custom app token when non-Firefox. Both requirements (unconditional all-platform macro and `isFirefox = true`) remain required; changed to `audit_pending` per `exists-and-applied`. Currently having the app name happen to be `Firefox` does not substitute for the all-rebrand Goal.
- **Effects / precedence:** The macro only omits the optional platform token and does not remove `mOscpu`/device/all OS info; `isFirefox = true` in the default builder keeps the existing `mCompatFirefox` version token and avoids the custom app segment, without replacing strings/prefs/policy. Actual `getter:999+` applies RFP spoof first (when eligible), then global override, then dirty `BuildUserAgent`—override does not take precedence over RFP, nor can RFP count as the two compile-time effects being applied.
- **Lifecycle / scope:** Dirty setters at L1224/1316/1322/1340 can trigger rebuilds, so the original `once at startup` phrasing cannot be treated as proof of immutability; original body preserved with this note. This covers UA builder/caller capability and does not prove absence of rebrand leaks or actual traffic across all HTTP/JS/manual-override contexts. Preserved full original leak-prevention Goal without narrowing to current naming only or expanding into a full-fingerprinting policy.
- **Preservation / status:** Marked `audit_pending` after fixed three-member team and parent verification; preserved full `f78` body/Goal and `patch_created: 2026-03-12`, compile-only with no new runtime knob, without inventing `security_audit`. Kept `fixed140` git snapshot native conditional separate from patched working state; did not modify source/artifact/prefs/siblings or run apply/build/runtime tests. Still pending integration of both effects across all platforms/rebrands and authorized acceptance.
