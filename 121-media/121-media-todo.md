---
number: 121
directory: media
module: media
status: prefs_only
last_updated: 2026-12-02T23:42:14+08:00
---

# 121-media

## Conclusion

- Patch: none
- Prefs: 121-media-prefs.json
- Media playback prefs (autoplay, codec, WebRTC). No source patch needed; GMP network blocking handled by 121-gmp.
- **Product minimum principle (2026-10-15):** WebRTC must not expose the user's host／local IP address. Existing ICE privacy prefs remain the baseline.
- Do not automatically disable all WebRTC or force relay-only; other ICE, mDNS, relay, proxy, DTLS／SFrame details remain open for evidence-based final decision.

## WebRTC Recheck

- Reconfirm `media.peerconnection.ice.default_address_only`, `ice.no_host`, and `ice.proxy_only_if_behind_proxy` effective scope.
- Compare Tor relay-only／disabled strategy, Mullvad／LibreWolf hardening, Camoufox candidate spoofing, and Konform defaults as reference evidence.
- Verify whether new ESR 153 WebRTC／DTLS features create IP exposure or fingerprint surface.
- **ESR 140→153 pref migration evidence:** `media.webrtc.enable_pq_dtls` was replaced by `media.webrtc.enable_pq_hybrid_kex` and `media.webrtc.send_mlkem_keyshare`; ESR 153 defaults both new controls to `true` in the pinned source.
- Existing Lacuna prefs do not set either new ML-KEM／PQ-DTLS pref. Therefore Lacuna has no explicit ML-KEM close or migration coverage at present.
- Reference profiles that disable WebRTC at compile/runtime avoid this path indirectly; Mullvad／LibreWolf do not provide evidence of a dedicated 153 ML-KEM disable override. Do not infer that the old pref name still controls the new path.
- Decide separately whether the minimum no-host-IP principle also requires ML-KEM／PQ-DTLS disablement for compatibility, fingerprint, or negotiation reasons.
- Record `Observed / Inferred / UNKNOWN`; keep the minimum IP non-disclosure principle separate from optional WebRTC compatibility choices.

## Changelog

### 2026-12-02 - Decision confirmed to keep ICE baseline and PQ-DTLS native defaults (closed as prefs_only)

- **Owner decision:** Kept the existing 13 entries in `121-media/121-media-prefs.json` unchanged (WebRTC remains available, with `ice.default_address_only: true`, `ice.no_host: true`, and `ice.proxy_only_if_behind_proxy: true` maintaining the baseline of not exposing host/local IP addresses, without forcing `relay-only`; `Patch: none`).
- **ESR 153 new options watch note:** For the two new options added in ESR 153 replacing the old `media.webrtc.enable_pq_dtls`—`media.webrtc.enable_pq_hybrid_kex` and `media.webrtc.send_mlkem_keyshare` (both native default `true`)—decided not to override them for now and keep the native defaults, **but flagged them as mandatory items to monitor in follow-up live testing** (checking actual WebRTC DTLS/ML-KEM negotiation, compatibility, fingerprint impact, and non-disclosure of host/local IPs during post-build live testing). Original files backed up in `.trash/121-media-esr153-20261202/`.
- **Status and pending verification:** Closed and transitioned to `prefs_only`; pending batch generation of `prefs-template.js`, build, and live browser WebRTC testing and monitoring.

### 2026-10-15 - Established minimum WebRTC privacy principle

- Kept WebRTC available under the existing product scope.
- Fixed the minimum requirement as non-disclosure of host／local IP addresses.
- Deferred relay-only, full disablement, and other detailed WebRTC choices pending reference comparison and source verification.

### 2026-10-15 - Corrected ESR 153 PQ-DTLS pref migration

- Corrected the earlier assumption that ESR 153 had no ML-KEM／PQ-DTLS source surface.
- Recorded the migration from `media.webrtc.enable_pq_dtls` to `media.webrtc.enable_pq_hybrid_kex` and `media.webrtc.send_mlkem_keyshare`.
- Confirmed existing Lacuna media prefs do not cover the new names; no implementation was added.
