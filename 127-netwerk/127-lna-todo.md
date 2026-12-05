---
number: 127
directory: netwerk
module: lna
status: prefs_only
patch_file: none
last_updated: 2026-12-02T23:15:31+08:00
---

# 127-netwerk-lna

## Conclusion

- **Feature definition:** Local Network Access (LNA) controls website requests across public / private / local address spaces; it does not establish network routing and is not specifically built to serve intranet sites.
- **Product principle:** External public origins must not autonomously connect to private LAN, localhost, or local network services. Intranet usage must operate under explicit, controlled permission/origin contexts.
- **Key semantics:** Do not treat `network.lna.enabled=false` as a safe disablement; source evidence shows it may bypass LNA checks. Lacuna should retain the LNA engine and tighten its blocking gates.
- **Candidate direction:** Confirm an effective combination of `network.lna.enabled=true`, pending request blocking, tracker blocking, WebSocket checks, top-level navigation, and private-to-localhost checks; details await source audit.
- **Current status:** `audit_pending`. This todo currently records product principles and does not mean prefs or source patches have been decided.

## Scope to verify later

- Address-space transition, permission pending, and deny/bypass branches in `netwerk/protocol/http/nsHttpTransaction.cpp`.
- Same-origin, top-level navigation, tracker, captive portal, and permission paths in `netwerk/protocol/http/nsHttpChannel.cpp`.
- Creation, persistence, revocation, and delegation of `network.localhost`/`network.localnetwork` permissions in `netwerk/base/LNAPermissionRequest.cpp`.
- Defaults, channels, policies, and precedence for `network.lna.enabled`, `blocking`, `block_trackers`, `websocket.enabled`, `allow_top_level_navigation`, and `local-network-to-localhost.skip-checks`.
- **140→153 pref migration note:** add the new permission layer `permissions.default.local-network`, `permissions.default.loopback-network`, and `permissions.expireUnused.*`; LNA coverage is not complete if only `network.lna.*` is checked.
- Whether callers such as fetch/XHR, Worker, SharedWorker, WebSocket, iframe, service worker, and navigation can bypass the same gate.
- Differences across public→private, public/private→local, same-origin, private browsing, captive portal, enterprise policy, and extension contexts.
- LNA settings from other reference projects serve only as evidence and are not automatically ported.

## Decision boundary

- Do not use `network.lna.enabled=false` as a blocking policy unless new source evidence proves its semantics are not a bypass.
- Do not expand "allow intranet sites" into "allow all external sites to connect to LAN".
- Do not add prefs, locks, or source patches before implementation details are finalized.
- Use prefs-only if native LNA gates are sufficient; if an independent caller bypass exists, a Lacuna patch must be added at that caller/source gate.

## Acceptance

- Clearly distinguish address-space classification, permission, blocking, and actual network result.
- Confirm external public origins cannot trigger private/local network requests without explicit authorization.
- Confirm WebSocket, Worker, iframe, navigation, and captive portal have no uncovered bypasses.
- Label all conclusions `Observed / Inferred / UNKNOWN`; do not claim actual packet results before runtime/platform verification.

## Changelog

### 2026-12-02 - Decision confirmed and 127-lna-prefs.json created (closed as prefs_only)

- **Owner decision:** External websites should not connect to intranets or local `localhost`, but intranet sites and `localhost` opened directly by the user via the browser itself (address bar / bookmarks, i.e., `SystemPrincipal`) should work normally.
- **Prefs tightened (`127-netwerk/127-lna-prefs.json`):** Retained the LNA engine and tightened all loose native defaults:
  - `network.lna.enabled: true`, `network.lna.blocking: true`, `network.lna.block_trackers: true`
  - `network.lna.websocket.enabled: true` (closes WebSocket LNA bypass)
  - `network.lna.local-network-to-localhost.skip-checks: false` (prevents intranet from skipping checks to hit `localhost`)
  - `network.lna.defer_https_check: false` (checks private-network HTTPS before the TLS handshake)
  - `network.lna.allow_top_level_navigation: false` (prevents external sites from automatically gaining intranet access via top-level navigation/redirects; direct browser opens still work)
  - `permissions.default.local-network: 0`, `permissions.default.loopback-network: 0` (pins default to Ask)
  - Original files backed up in `.trash/127-lna-esr153-20261202/`.
- **Status and pending verification:** Closed and transitioned to `prefs_only` (no source patch needed); pending batch generation of `prefs-template.js`, build, and runtime live-test acceptance (including external redirects, WebSocket, Worker, and manual intranet/`localhost` opening).

### 2026-10-15 - Established strict LNA boundary

- Added the product principle that public origins must not autonomously reach private or local network services.
- Recorded that LNA should remain enabled as a protection layer; implementation details require later audit.
- Deferred prefs and source changes until all request and permission paths are verified.
