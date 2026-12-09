# Changelog

All notable changes to Lacuna are documented here.

## [153.8.0-l4] - 2026-12-09

### Privacy, Guards & Switch Hygiene
- **Fail-closed switches, dead-pref cleanup & polarity tooling (`100-custom` / `102-browser` / `142-toolkit` / `scripts`):** Fixed `102-window-title.patch` (`patch.browser.window_title.generic`) fallback to fail-closed `true`; inverted `patch.browser.profiles.enabled` (`102-profiles`) to `true` (block by default); replaced dead `browser.urlbar.recentsearches.enabled` with real ESR 153 `browser.urlbar.recentsearches.{featureGate,suggest.recentsearches}=false`; retired `112-pocket-prefs.json` and pruned `15` upstream-removed/deprecated ESR prefs + orphaned `patch.browser.urlbar.enabled`; split `112-systemaddon-prefs.json` cleanly; added Principle 6 (`owner-locked` explicit off-pref retention) and extended `audit_pref_polarity.py --strict` for multiline JS `Services.prefs.getBoolPref("patch.*", ...)` scans.
- **Manual remote language pack update (`102-browser`):** Added `102-languages.patch` (`patch.browser.languages.manual_remote.enabled`, default `true`) to suppress unprompted `services.addons.mozilla.org` language-tools pre-fetching on `about:preferences#paneLanguages` (`config/languages.mjs`), placing an explicit Check/Update button (`languages.ftl`) directly after Preferred language while retaining `intl.multilingual.downloadEnabled=true` for user-initiated fetches and explicitly disabling `intl.multilingual.aboutWelcome.languageMismatchEnabled=false`.
- **Native fallback restoration & low-layer consolidation (`102-browser` / `113-gfx` / `134-services` / `141-third_party` / `142-toolkit` / `154-netwerk`):** Guarded Translations Settings Redesign (`translations.js`), deduplicated `ext-browser.js` via `_lacunaShouldGuardWindow()`, eliminated `URLFormatter` / `UpdateUtils` `defineLazyGetter` hot-toggle cache trap with platform-accurate `WINNT`/`Linux` tokens and `%OS_VERSION%` encoding fix, restored intact `#ifdef XP_WIN` UA fallback (`nsHttpHandler.cpp`), unified `ResolveAddonOriginHeader()` and fixed `Referrer-Policy` `"null"` overwrite (`nsHttpChannel.cpp`), added switchable `patch.telemetry.default.enabled` (`142-toolkit-telemetry-default`) with `Preferences::InitializeUserPrefs()` re-evaluation, extracted `gfxPlatformFontList::AppendEchoFontList()` to close Linux Fontconfig bypass while preserving `font.system.whitelist` for CJK correctness, guarded `FxAccounts.canConnectAccount()` (`134-fxaccounts.patch`), split `ModelHub.sys.mjs` into `142-toolkit-ml.{patch,prefs.json}` with `browser.ml.chat.enabled=false`, and restored upstream `remote_settings/src/{client,lib}.rs` public signatures (`BaseUrl::unconfigured()` + `ViaductApiClient` guard).

### Endpoints & Portable Architecture
- **Option-A toggleable endpoint standardization (`100-custom` / `scripts`):** Moved `9` verified toggleable endpoint URLs (`browser.region.network.url`, `geo.provider.network.url`, `browser.topsites.contile.endpoint`, `extensions.systemAddon.update.url`, `browser.ml.modelHubRootUrl`, `browser.smartwindow.{endpoint,worldcup.endpointURL}`, `browser.newtabpage.activity-stream.unifiedAds.endpoint`, `browser.newtabpage.trainhopAddon.xpiBaseURL`) to Option A (`16` total Default-branch exempt keys) paired with `LacunaPrefsMigration.sys.mjs` (`MIGRATION_VERSION = 3`) one-time upgrade cleanup while preserving post-v3 explicit user overrides and keeping pure telemetry/SB sinks at `""`.
- **Portable C++ `nsIXREDirProvider` IDL SSOT & cache/lookup fixes (`201-portable`):** Added scriptable `nsIXREDirProvider.idl` members (`portableDataMode`, `portableAnchorDirectory`, `contractPortablePath`, `expandPortablePath`) with POD-bool `ResolvePortableDataDir()` caching and `TryContractUnderAnchor()`, hardened `AddonManagerStartup::Addon::FullPath()` `~/` fail-fast resolution, migrated parent-process JS callers (`Extension*`, `XPI*`) to `Ci.nsIXREDirProvider` while keeping child `sharedData` IPC, and fixed `Extension.cachePermissions()` to re-contract `schemaURLs` to `~/` before persisting `StartupCache.manifests`.

## [153.8.0-l3] - 2026-12-08

### Portable Mode & Seamless Upgrade
- **Portable `.ini` & cache/JSON `~/` equivalence (`201-portable`):** Updated `nsXREDirProvider::{GetPortableAnchorDir,EqualOrContains,ToPortableTildePath,FromPortableTildePath,ResolveDescriptorWithTilde,ShouldUsePortableTildeForProfile}` (`~/` = `<GREBinDir>` when `!MOZ_APP_DATA && IsPortableDataMode()` and profile lives inside `<GREBinDir>`, leaving `--profile /ext/...` and cross-drive targets untouched as absolute paths), paired with fixed `"lacuna-portable"` install hash (preserving path-based `MultiInstanceLock` isolation), Linux `$HOME/.mozilla` decoupling (with `!aLocal` `.lacuna` compat), `nsToolkitProfileService` leaf/cross-OS/case recovery & deterministic disk pre-scan, `compatibility.ini` `~/` contraction (`aNeedsTildeRewrite` without `InvalidateQuotaCache()`), unified `NS_GetSpecialDirectory` lookup in `AddonManagerStartup::Addon::FullPath()`, and `patch.portable.cache_tilde.enabled` (default `true`) across `Extension.sys.mjs`, `ExtensionCommon.sys.mjs`, `XPIProvider.sys.mjs`, and `XPIDatabase.sys.mjs` so `webext.sc.lz4`, `addonStartup.json.lz4`, and `extensions.json` contract/expand `~/` / `jar:~/` paths & URIs seamlessly across directory moves.
- **Default-branch preference layering (`100-custom` / `102-browser` / `103-build`):** Replaced one-time `prefs-template.js` -> `prefs.js` copying (`103-preferences.patch` retired) with Firefox native descending-ASCII `browser/defaults/preferences/00-lacuna.js` (`pref(...)`, Option A exemption for the 7 FxA/Sync URLs so UI opt-in & reset recover upstream defaults), paired with `LacunaPrefsMigration.sys.mjs` (`MIGRATION_VERSION = 2`) running at `"profile-do-change"` in `BrowserGlue` to clean redundant `l0–l2` `user_pref` entries and retired `"https://%.invalid"` overrides while preserving explicit user customizations.
- **Bundled extension upgrade & policy fix (`112-extensions` / `200-ui`):** Captured `buildIdChanged` prior to `XPIStates.scanForChanges()` in `XPIProvider.sys.mjs` so same-ESR upgrades refresh bundled `distribution/extensions/*.xpi` when newer without re-installing user-removed add-ons; updated bundled `containTAB` to `0.3.1` (`containtab@woolkingx.local`) and updated `distribution/policies.json` `ExtensionSettings` from `"normal_installed"` to `"allowed"` with `"default_area": "navbar"` so both `containTAB` and `uBlock Origin` pin directly to the toolbar by default without AMO fallback requests.

### Remote Settings, UI & Runtime Stability
- **Switch-tree Remote Settings isolation (`103-build` / `134-services` / `141-third_party` / `142-toolkit`):** Retired `"https://%.invalid"` URL poisoning and `134-remotesettings-prefs.json` (`141-remote-settings.patch`, `142-rust-remote-settings.patch`, `134-utils.patch`, `134-services-fallback.patch`, `142-content-relevancy.patch`). Added `RelaxedAtomicBool` `StaticPrefs` (`patch.services.settings.{enabled,attachments_enabled}`) bridged via `GkRust_Init()` (`AtomicUsize` callbacks) to Rust `remote_settings` (short-circuiting HTTP/attachments/SQLite before network or DB creation with `Error::DisabledError`), added `Utils.fetch()` external rejection & `maybeSync()` guard in JS, deferred `RustRelevancyStoreManager` creation in `ContentRelevancyManager.sys.mjs`, and added a runtime `patch.services.settings.enabled` observer for clean `true -> false` opt-in without wiping local dumps.
- **Hierarchical settings pane & maintenance buttons (`200-ui`):** Updated `about:preferences#lacuna` (`generate_pane.py`) with indented parent/child trees (`45` preference controls across `12` sections including `Portable Mode`), inverse cross-module FxAccounts/Sync linkage with 7-URL `clearUserPref` Option A restoration, one-way `feature -> *.hide` category sync, and top **Sync / Clean Legacy Overrides** and **Reset All Lacuna Settings** buttons.
- **Runtime console error guards (`134-services` / `102-browser` / `112-extensions` / `142-toolkit`):** Added `patch.services.fxaccounts.enabled`, `patch.browser.fxaccounts.guard.enabled`, `patch.toolkit.fxa_callers.guard.enabled`, `patch.browser.canvas_prompt.guard.enabled`, `patch.browser.actors.favicon_scheme_guard.enabled`, `patch.browser.ext_browser.window_guard.enabled`, `patch.toolkit.rfp_loadcontext_guard.enabled`, `patch.extensions.closed_conduit_guard.enabled`, and `patch.extensions.top_non_pb_window_guard.enabled` (`&&` conjunct / expected-value guard contracts).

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
- Hardened ESR 153 privacy prefs (461 JSON pref entries, 28 `patch.*` toggles; +3 `patch.ui.preferences.*.hide` switches in `l1` = 464 JSON entries / 451 unique pref keys / 31 `patch.*` toggles) with offline-only `policies.json`.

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
