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

- Compare ESR 140／153 registration and initialization paths for Windows, macOS, Linux and portal providers.
- Confirm `geo.enabled=false` prevents provider startup, permission flow, network fallback and OS API access.
- Record only coverage differences as `Observed / Inferred / UNKNOWN`; do not reopen the full-disable product decision.

## Changelog

### 2026-12-02 - 決策確認並補齊 OS location provider 縱深防禦（結案為 prefs_only）

- **ESR 153 複查與決策：** 確認 ESR 153 `Navigator.webidl`、`Geolocation.cpp`（`GetCurrentPosition`／`WatchPosition`／`Init`／`StartDevice`）與各平台 provider 皆位於 `geo.enabled` 原生 gate 之後，無需新增 source patch（`Patch: none`）。`Region.sys.mjs` 獨立路徑由 `142-region`／`102-region` 處理（`browser.region.network.url` 與 `geo.provider.network.url` 已為空）。
- **Prefs 縱深防禦補強：** 依選項 B 在 `110-dom/110-geo-prefs.json` 保留 `geo.enabled: false`，並補齊停用所有 OS 定位 provider：`geo.provider.ms-windows-location: false`、`geo.provider.use_winrt: false`、`geo.provider.use_corelocation: false`、`geo.provider.use_geoclue: false`。原檔備份於 `.trash/110-geo-esr153-20261202/`。
- **狀態與待驗：** 結案轉為 `prefs_only`；尚待批次生成 `prefs-template.js`、build 與 runtime 驗證。

### 2026-10-14 - Full geolocation disable decision

- Recorded that Lacuna does not expose Firefox or OS geolocation APIs because the feature binds browser behavior to platform location services.
- Kept the existing prefs-only gate and required ESR 153 provider coverage recheck.
- No source patch added.
