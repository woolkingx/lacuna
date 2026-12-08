---
number: 200
directory: ui
module: extensions
status: prefs_only
last_updated: 2026-12-08T20:05:00+08:00
---

# 200-ui-extensions

## Conclusion

- Patch: none
- Prefs: 200-ui-extensions-prefs.json
- Installs bundled `containTAB` (`0.3.1`) under the canonical private ID `containtab@woolkingx.local` (paired with `uBlock0@raymondhill.net`) via `distribution/extensions/*.xpi`, pinned to the toolbar by default via `"default_area": "navbar"` in `distribution/policies.json` so Lacuna policy installs, local builds, and browser storage use the same extension identity.
- Bundles offline extensions (`containTAB 0.3.1` and `uBlock Origin 1.70.0`) under `200-ui/distribution/extensions/` and configures them in `distribution/policies.json` with `"installation_mode": "allowed"` and `"default_area": "navbar"` (toolbar-pinned by default, zero AMO requests).
- Prefs set `extensions.autoDisableScopes = 0` and `extensions.enabledScopes = 15` to ensure policy extensions activate. Prefs also keep WebExtension storage and UUID on uninstall for same-ID reinstall recovery.

## Changelog

### 2026-12-08 - Upgrade bundled containTAB to 0.3.1 and pin bundled extensions to navbar

- Updated `200-ui/distribution/extensions/containtab@woolkingx.local.xpi` from `0.3.0` to `0.3.1` (`320102` bytes; `0.3.0` backed up in `.trash/containtab-0.3.1-20261208/`).
- Added `"default_area": "navbar"` to `containtab@woolkingx.local` and `uBlock0@raymondhill.net` in `200-ui/distribution/policies.json` so both extensions appear pinned on `nav-bar` by default instead of inside the unified extensions menu.

### 2026-12-07 - Switch policies.json ExtensionSettings from normal_installed to allowed (Plan M3 / Review C2)

- Changed `containtab@woolkingx.local` and `uBlock0@raymondhill.net` in `200-ui/distribution/policies.json` from `"installation_mode": "normal_installed"` to `"allowed"`, retaining `"updates_disabled": true` and `"private_browsing": true` on `containtab@woolkingx.local`.
- Prevents policy locks against user uninstallation in `about:addons` and eliminates the `Policies.sys.mjs` fallback to `installAddonFromRepository` (AMO) when no `install_url` is configured.
- Original file backed up in `.trash/m3-ui-policies-20261207/`.

### 2026-12-03 - Aligned ESR 153 deployment scripts and closed as prefs_only

- `scripts/apply_patches.py` and `scripts/generate_prefs.py` are now aligned with `firefox-esr-153.x`; `200-ui-extensions-prefs.json` (`extensions.autoDisableScopes: 0`, `enabledScopes: 15`, `keepStorageOnUninstall: true`, `keepUuidOnUninstall: true`) and `200-ui/distribution/policies.json` (including `containtab@woolkingx.local` and `AIControls`) are in place, closed as `prefs_only`.
- Original files backed up in `.trash/ui-pref-pane-esr153-20261203/`; actual extension installation and policy enforcement remain to be verified via integration and post-build live tests.

### 2026-12-03 - Converged policies.json to purely offline pre-bundled extensions (containTAB + uBlock0)

- Per owner decision, removed `@testpilot-containers` (replaced by custom `containtab@woolkingx.local`) and Bitwarden (`{446900e4-...}`) AMO `force_installed`/`install_url` entries from `200-ui/distribution/policies.json`.
- Changed `uBlock0@raymondhill.net` to `normal_installed` (matching `containtab@woolkingx.local`, installed directly offline from `distribution/extensions/*.xpi` with AMO `install_url` removed).

### 2026-03-13 - Initial creation

- Created distribution/policies.json with ExtensionSettings force_installed

### 2026-05-28 - Switch bundled containTAB to Lacuna dev identity

- Replaced the borrowed `containerise@kinte.sh` add-on identity with `containtab-dev@example.invalid`.
- `apply_patches.py` now copies bundled extension XPIs and prunes stale local XPIs from `distribution/extensions/`.

### 2026-06-13 - Pin containTAB bundled identity

- Replaced the Lacuna-only development ID `containtab-dev@example.invalid` with the canonical private ID `containtab@woolkingx.local`.
- Bundled containTAB XPI now matches the containTAB dev build identity, preventing rule storage namespace drift between local installs and Lacuna policy installs.
- Added browser-level `extensions.webextensions.keepStorageOnUninstall` and `extensions.webextensions.keepUuidOnUninstall` prefs so same-ID uninstall/reinstall keeps rule storage and extension UUID.

### 2026-10-15 - ESR 153 non-audit check notes

- **Present / full new identity:** Followed latest `7eace640149` June 13 body without reverting to old `f78` ID. Canonical containTAB policy key / XPI filename / ZIP manifest `gecko.id` are all `containtab@woolkingx.local`; local uBlock XPI also matches its ID. All four prefs (`0` / `15` / `keepStorage=true` / `keepUuid=true`) match the final effective values in the template and have live readers in `XPIDatabase`/`XPIProvider`/`Extension`. `autoDisable` native is `15`, retention native is `false`; `enabledScopes`'s `SCOPE_ALL` reader fallback cannot be claimed as an explicit native default. Preserved full May 28 / Jun 13 history and same-ID recovery goal without promising cross-ID migration or retention of all DNR/permission data.
- **Concrete gaps / delivery bridge:** `apply_patches.py:98-105/135+` places policy/bundles into source-root `distribution`; `generate_prefs.py:167-186` copies XPIs into existing `bin/distribution/extensions` but does not copy `policies.json`; `package.py` only archives existing `bin` and repo routing still targets `140`/`140.9` rather than `153`. Native `EnterprisePoliciesParent:694-696` reads `XREAppDist/policies.json` and `nsXREDirProvider:476+` uses `GRE dir/distribution`; the inspected pipeline had no bridge from source-root policy to the runtime directory. Exact 153 staging resources were also absent, though not failed solely for missing copy/build: the full force-install Goal lacked a complete implementation delivery chain and could not be narrowed to ID/prefs parity alone, so it was changed to `audit_pending`.
- **Policy / network boundaries:** Kept the three AMO `force_installed` `install_url` entries and containTAB `normal_installed` as-is; original explicitly states AMO downloads on first launch, so do not alter into a new network ban. `Policies:1658+` performs a Repository lookup for `normal`/no-URL when no `existingAddon` is present, so a missing bundle means URL-less cannot guarantee offline behavior; this is conditional capability, not observed traffic, and mode/URL/policy were not altered.
- **Signing is not a proven failure:** Project sets `xpinstall.signatures.required=false`, and both configs explicitly specify empty `MOZ_REQUIRE_SIGNING` and unsigned scopes `app,system`, so native `true` cannot be treated as the project's current value. Actual binary/signature acceptance/activation remains UNKNOWN and was not used alone to downgrade; `audit_pending` was driven by policy delivery / 153 routing rather than claiming unsigned is unusable.
- **Preservation / status:** Fixed three-member team and parent marked `audit_pending` against full June 13 Goal; preserved full original body without adding `patch_created`/`security_audit`. Only updated `status`/`last_updated` and appended facts; did not modify XPI/policy/prefs/source/copy scripts, download/install/execute extensions, run build/runtime tests, or clean up any stale XPI. Full policy and bundle delivery plus authorized acceptance remain required.
