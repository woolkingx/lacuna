---
number: 110
directory: dom
module: dom-webauthn
status: prefs_only
patch_file: none
last_updated: 2026-12-03T20:22:00+08:00
---

# 110-dom-webauthn

## Conclusion

- Patch: none
- Prefs: `110-dom-prefs.json` (`security.webauthn.related_origin_requests_mode = 2`, `MODE_PROMPT`)
- Per owner decision, retained `MODE_PROMPT` (`2`): cross-subdomain / related-origin WebAuthn requests display a consent prompt before initiating `.well-known/webauthn` verification to avoid silent failures, while explicitly managing it in `110-dom-prefs.json`.

## Audit

### Observed in ESR 153.8.0
- `dom/webauthn/nsIWebAuthnRelatedOriginFetcher.idl:20-23`:
  - `MODE_DISABLED = 0`
  - `MODE_NO_PROMPT = 1`
  - `MODE_PROMPT = 2` (default)
- `dom/webauthn/WebAuthnRelatedOriginFetcher.sys.mjs:64,89`:
  - `xhr.open("GET", \`https://${aRpId}/.well-known/webauthn\`);`
- `dom/webauthn/WebAuthnTransactionParent.cpp:535`: reads `StaticPrefs::security_webauthn_related_origin_requests_mode()`.

### Pending decisions
1. Evaluate whether `security.webauthn.related_origin_requests_mode` should default to `0` (`MODE_DISABLED`, preventing sites from triggering extra `.well-known/webauthn` outbound requests), or retain `2` (prompting after user interaction) with `200-ui` considerations.
2. Evaluate compatibility impact (some cross-subdomain / related-origin passkey logins may rely on ROR).
