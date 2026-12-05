---
number: 110
directory: dom
module: geo
status: prefs_only
last_updated: 2026-12-02T23:11:09+08:00
---

# 110-dom-geo

## Conclusion

- Patch: none
- Prefs: 110-geo-prefs.json
- **Product decision:** Geolocation is fully disabled. `geo.enabled = false` remains the controlling policy.
- The policy includes Firefox network providers, OS geolocation APIs, platform permission prompts, GeoClue/CoreLocation/Windows location paths, and fallback providers. Lacuna does not bind or expose OS location services.
- **ESR 153 recheck:** verify that the new Windows OS API path and other platform providers remain behind the native gate. No source patch is requested unless a provider bypass is observed.

## Recheck Scope

- Compare ESR 140/153 registration and initialization paths for Windows, macOS, Linux and portal providers.
- Confirm `geo.enabled=false` prevents provider startup, permission flow, network fallback and OS API access.
- Record only coverage differences as `Observed / Inferred / UNKNOWN`; do not reopen the full-disable product decision.

## Changelog

### 2026-12-02 - Decision Confirmed and Defense-in-Depth Added for OS Location Providers (Closed as prefs_only)

- **ESR 153 Recheck and Decision:** Confirmed that ESR 153 `Navigator.webidl`, `Geolocation.cpp` (`GetCurrentPosition` / `WatchPosition` / `Init` / `StartDevice`), and all platform providers remain gated behind the native `geo.enabled` check, so no source patch is needed (`Patch: none`). The separate `Region.sys.mjs` path is handled by `142-region`/`102-region` (`browser.region.network.url` and `geo.provider.network.url` are already empty).
- **Prefs Defense-in-Depth Hardening:** Per Option B, kept `geo.enabled: false` in `110-dom/110-geo-prefs.json` and explicitly disabled all OS location providers: `geo.provider.ms-windows-location: false`, `geo.provider.use_winrt: false`, `geo.provider.use_corelocation: false`, and `geo.provider.use_geoclue: false`. Original file backed up in `.trash/110-geo-esr153-20261202/`.
- **Status and Pending Checks:** Closed as `prefs_only`; batch `prefs-template.js` generation, build, and runtime verification remain pending.

### 2026-10-14 - Full geolocation disable decision

- Recorded that Lacuna does not expose Firefox or OS geolocation APIs because the feature binds browser behavior to platform location services.
- Kept the existing prefs-only gate and required ESR 153 provider coverage recheck.
- No source patch added.
