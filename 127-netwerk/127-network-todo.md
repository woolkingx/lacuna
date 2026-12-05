---
number: 127
directory: netwerk
module: network
status: prefs_only
last_updated: 2026-12-02T23:34:16+08:00
---

# 127-netwerk-network

## Conclusion

- Patch: none
- Prefs: 127-network-prefs.json
- Network-level prefs (DNS, prefetch, speculative connections, IDN punycode display). Includes `network.IDN_show_punycode = true` from Betterfox Securefox.js to prevent IDN homograph attacks.

## Changelog

### 2026-12-02 - Decision confirmed and HTTP Compression Dictionary disabled (closed as prefs_only)

- **Owner decision:** Retained the existing 18 network/DNS/prefetch/proxy/IDN settings; for HTTP Compression Dictionary Transport added in ESR 153, aligned with LibreWolf by adding `network.http.dictionaries.enable: false` to `127-netwerk/127-network-prefs.json` (disabling dictionary offers and storage at the source without modifying `network.http.accept-encoding.dictionary`, no source patch needed). Original files backed up in `.trash/127-network-esr153-20261202/`.
- **Status and pending verification:** Closed and transitioned to `prefs_only` (`Patch: none`); pending batch generation of `prefs-template.js`, build, and verification of actual network/dictionary behavior.

### 2026-03-08 - Ported Betterfox Securefox.js network prefs

- `network.IDN_show_punycode = true`

## HTTP Compression Dictionary — Initial Research

- **Scope:** ESR 153 adds HTTP Compression Dictionary Transport; this is separate from Firefox language dictionaries and ordinary gzip／deflate／Brotli／zstd compression.
- **Observed upstream:** ESR 153 contains `network.http.dictionaries.enable`, `network.http.accept-encoding.dictionary`, `dcb`／`dcz`, `Available-Dictionary`, `Dictionary-Id`, `Use-As-Dictionary`, and dictionary cache integration.
- **Observed upstream condition:** dictionary negotiation is restricted to HTTPS and is gated by `network.http.dictionaries.enable`; source presence does not prove effective runtime enablement.
- **Observed references:** LibreWolf explicitly sets `network.http.dictionaries.enable=false`. Mullvad and Konform pinned artifacts predate the feature and show no dictionary transport. Camoufox has no dedicated policy; its generic `Accept-Encoding` override may affect negotiation. arkenfox and Tor evidence is currently unavailable／incomplete.
- **Inferred product relevance:** dictionary retrieval and dictionary-aware request headers are network and cache behavior requiring review under Lacuna's background-traffic and partitioning principles.
- **Initial direction (not final decision):** evaluate the minimal explicit gate `network.http.dictionaries.enable=false`; do not yet clear `network.http.accept-encoding.dictionary` or add a source patch.
- **UNKNOWN:** ESR 153 effective packaged value, enterprise／runtime overrides, exact fetch timing, cache partition behavior across containers, private browsing behavior, proxy／HTTP3 behavior, and whether any fingerprint or cross-origin observability remains when the gate is disabled.

## Follow-up Detailed Analysis

- Verify ESR 153 pref packaging and precedence from source to generated defaults.
- Trace dictionary discovery, retrieval, storage, eviction, origin attributes, and containTAB/native container boundaries.
- Check whether dictionary handling causes autonomous background requests or only participates in existing HTTPS requests.
- Compare final policy options: gate-only disablement versus clearing dictionary encodings as well.
- Record each result as `Observed`, `Inferred`, or `UNKNOWN` before making a patch or pref decision.
