# Changelog

All notable changes to Lacuna are documented here.

## [153.8.0-l2] - 2026-12-05

### UI
- Moved `category-lacuna` to the top of the Settings navigation sidebar and renamed it to `Lacuna Setting`.

## [153.8.0-l1] - 2026-12-05

### UI
- Added `200-ui-preferences-visibility.patch` and `patch.ui.preferences.{sync,passwords,ai}.hide` switches (`UI Visibility` section in `about:preferences#lacuna`) to hide disabled Account & Sync, Passwords & Autofill, and AI Controls categories when their underlying feature prefs are off.

## [153.8.0-l0] - 2026-12-05

### Base
- Rebased on Firefox ESR 153.8.0 (`FIREFOX_153_8_0esr_RELEASE`).

### Extensions & Policies
- Bundled containTAB 0.3.0 (`containtab@woolkingx.local`) with `updates_disabled: true`, `private_browsing: true`, and `extensions.quarantinedDomains.enabled = false`.
- Restored manual language pack search (`extensions.getAddons.langpacks.url`) while keeping automatic background updates disabled.

### Patches & Prefs
- Fixed `AboutNewTab.sys.mjs` hanging on `NimbusFeatures.newtabTrainhop.ready()` when Normandy/Nimbus is disabled (`102-newtab.patch`), restoring `about:newtab` rendering and `about:preferences#home` settings.
- Hardened ESR 153 privacy prefs (461 prefs, 28 `patch.*` toggles) with offline-only `policies.json`.

## [1.0.1] - 2026-04-16

### Security
- Rebased on Firefox ESR 140.9. Includes all upstream CVE fixes and security patches from Mozilla since ESR 140.0.

### Extensions
- Replaced CanvasBlocker with containTAB 0.2.2 (bundled)
- containTAB policy: `normal_installed` (uses bundled xpi, no AMO fetch)
- Removed CanvasBlocker from `policies.json`

### Privacy
- Enabled ETP Standard (`privacy.trackingprotection.enabled = true`)
- Rationale: containTAB defaultContainer opens a fresh container per tab; an empty cookie store is itself a fingerprint. ETP Standard is the natural mitigation without patching or simulation.

### Prefs
- 235 privacy prefs (up from 232)
- Added Windows JumpList privacy prefs (`browser.taskbar.lists.frequent/recent.enabled = false`)

### Patches
- 31 source patches (up from 30)
- Added 102-browser-jumplist: disable frequent/recent history reading in Windows JumpList

---

## [1.0.0] - 2026-03-18

First public release. Based on Firefox ESR 140.

### Core
- 232 privacy prefs blocking all known Firefox background connections
- 30 source patches across 7 module groups (browser, toolkit, services, dom, netwerk, security, custom)
- All patches toggleable via `about:preferences#lacuna`
- Portable mode: `data/` directory next to binary = self-contained profile

### Platforms
- Windows x64 (cross-compile via `--target=x86_64-pc-windows-msvc`)
- Linux x64 (native build)

### Branding
- Custom name, icon, about dialog (Lacuna Browser, fork of Firefox)
- New tab page wordmark

### Bundled Extensions
- uBlock Origin 1.70.0
- Containerise 3.9.0
- CanvasBlocker 1.12

### Build System
- `apply_patches.py` — 4-stage deploy (patches, resources, l10n, prefs+extensions)
- `generate_prefs.py` — aggregate *-prefs.json into prefs-template.js, auto-copy to obj-*/dist/bin/
- `regenerate_patches.py` — rebuild .patch files from ESR diff
- `generate_pane.py` — generate preferences UI from prefs.json
- Dual mozconfig: `mozconfig` (Windows), `mozconfig.linux` (Linux)

### Blocked Categories
- Telemetry (Glean, ping sender, data submission)
- Remote Settings (auto-sync)
- ASRouter (campaigns, CFR, What's New)
- New Tab (Discovery Stream, Pocket)
- Extensions (blocklist auto-update, system addon installs)
- Search (remote engine sync)
- GMP (automatic codec downloads)
- Region detection (IP-based)
- Safe Browsing (remote list updates)
- Updates (background checks)
- Normandy (remote experiments)
- Network (User-Agent, addon origin headers)
- DOM (navigator.sendBeacon)
- Fonts (remote fingerprint exposure)
