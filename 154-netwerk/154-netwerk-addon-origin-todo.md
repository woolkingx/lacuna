---
number: 154
directory: netwerk
module: addon-origin
status: patch_created
patch_file: 154-netwerk-addon-origin.patch
last_updated: 2026-12-08T22:25:00+08:00
patch_created: 2026-03-12
---

# 154-netwerk-addon-origin

## Conclusion

- Patch: 154-netwerk-addon-origin.patch
- Prefs: 154-netwerk-addon-origin-prefs.json
- Extensions leak unique `moz-extension://<UUID>` in Origin headers, enabling cross-site tracking. Patch consolidates 4-mode behavior control (`0`=null, `1`=strip, `2`=keep, `3`=scramble) into `ResolveAddonOriginHeader()` for both existing-header and new-header paths in `nsHttpChannel::SetOriginHeader()`, while preserving Referrer-Policy `"null"` decisions (`originURI == nullptr`). Pref: `network.http.addonOriginBehavior` (`uint`, default `0`, retained for config compatibility).
- **2026-12-08 (Batch 3 `OPT-08`):** Extracted shared `ResolveAddonOriginHeader()` helper eliminating the duplicated 4-mode `switch`/UUID logic and fixed the existing-header path so `originURI == nullptr` (Referrer-Policy `"null"`) is never overwritten by `existingHeader` re-parsing.

## Changelog

### 2026-12-03 - Status converged to patch_created (ESR 153 port and apply-check confirmed)

- Confirmed that the ESR 153 patch/prefs for this module were migrated in this round and passed `git apply --check`; formally converged status from `audit_pending` to `patch_created`. Original files backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via post-build live tests.

### 2026-12-02 - Decision confirmed, prefs format fixed, and ESR 153 patch rebuilt

- **Decision & Prefs fix:** Kept the original 4-mode (`0`=null, `1`=strip, `2`=native keep, `3`=random UUID) and dual existing/new header path design. Added the standard `preferences` outer wrapper (`network.http.addonOriginBehavior: 0`) to `154-netwerk/154-netwerk-addon-origin-prefs.json` so `generate_prefs.py` does not skip it.
- **ESR 153 patch rebuild & verification:** Aligned with `firefox-esr-153.x` (`508788b6f83`) `netwerk/protocol/http/nsHttpChannel.cpp` `SetOriginHeader()` (L11709-11794) and `(void)` style (replacing old `Unused <<`), rebuilt `154-netwerk-addon-origin.patch` from scoped `git diff` (`diff --check` clean), then restored source with `git apply -R` (SHA256 `5bf464eeea160ac3c384b2e7485665fa0ab1039b6f92f158e12a76c69984ab79` matches) and passed `git apply --check` (exit 0). Original files backed up in `.trash/154-addon-origin-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Status remains `audit_pending`; not yet applied or built, with the 4 modes, redirect/CORS, and actual HTTP header behavior pending subsequent integration and acceptance.

### 2026-03-12 - Initial creation

- Four-mode addon origin header control
- Refactored `shouldNullifyOriginHeader` -> `getPossiblyNullOriginURI` for scheme detection
- Konform reference design

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / 4 modes and dual paths unapplied:** Both forward and reverse checks in 153 returned 1; `nsHttpChannel.cpp` matches HEAD, still using `shouldNullifyOriginHeader` with no custom reader. Retained full scope for mode 0 null/default (including unknown values), 1 strip, 2 native keep, 3 UUID scramble, and both existing/new header paths; changed to `audit_pending` per `exists-and-applied` without substituting partial native null behavior for the other modes.
- **Type / projection:** Artifact calls `Preferences::GetUint(network.http.addonOriginBehavior, 0u)` directly in two places rather than relying on a new `StaticPrefList` entry; the flat JSON scalar `0` was skipped by `generate_prefs.py`'s `preferences`-wrapper reader, so the key is absent from the template. If the reader were applied it could fall back to `0`, but 153 has no reader, so fallback or pref parity cannot be treated as implemented. Did not add `StaticPref`, alter the enum, or reduce to mode 0 only.
- **Nullable / policy differences:** Changing the helper to `already_AddRefed<nsIURI>` is not just a rename: URI parse failure changes from `false` to `nullptr`, potentially turning previously untouched headers to `null`; on the existing path after native-null it can still re-parse original `existingHeader` and mode 3 can rewrite a random `moz-extension` origin whereas mode 2 keeps native's nulled result; on the new path after mode 3, later policy can still null it. These are existing artifact semantics / unresolved contract details, neither patched during review nor claimed equivalent to native. UUID computes `GenerateUUID` per hook and release-asserts format; per-request/redirect sequence behavior is not runtime-proven.
- **Boundaries / preservation:** Native `SystemPrincipal`/`URI-null`/`sendOriginHeader`/GET/CORS exits remain; not claiming all HTTP/headers are controlled, and header capability is not observed traffic. Marked `audit_pending` after fixed three-member team and parent verification; preserved full `f78` original Goal/body and `patch_created: 2026-03-12`, without inventing `security_audit`, keeping `fixed140` original snapshot separate from patched working state. Did not modify source/artifact/JSON/template/siblings or run apply/build/runtime tests; full integration/acceptance of all 4 modes and both paths is still needed without narrowing the Goal or adding an extension-blocking policy.
