---
number: 112
directory: extensions
module: distro-addon-upgrade
status: patch_created
patch_file: 112-distro-addon-upgrade.patch
last_updated: 2026-12-07T22:15:00+08:00
patch_created: 2026-12-07
---

# 112-extensions-distro-addon-upgrade

## Conclusion

- Patch: `112-distro-addon-upgrade.patch`
- Prefs: `112-distro-addon-upgrade-prefs.json` (`patch.extensions.distro_upgrade.enabled: true`)
- Captures `buildIdChanged` in `XPIProvider.checkForChanges()` prior to `XPIStates.scanForChanges()` (which overwrites `extensions.lastAppBuildId`) and triggers `installDistributionAddons()` on `aAppChanged || (buildIdChanged && patch.extensions.distro_upgrade.enabled)` so same-ESR builds (`153.8.0-l2` -> `153.8.0-l3`) upgrade bundled `distribution/extensions/*.xpi` via `XPIInstall.installDistributionAddon()` without reinstalling user-removed addons or touching equal-version installs.

## Changelog

### 2026-12-07 - Refresh bundled distribution addons on appBuildID changes (Plan M4 / Review Mj1)

- Captured `buildIdChanged` before `XPIStates.scanForChanges()` in `XPIProvider.sys.mjs:checkForChanges()`.
- Passed `buildIdChanged` to `installDistributionAddons()` gated by `patch.extensions.distro_upgrade.enabled` (default `true`).
- Verified clean `git apply -R --check` in `firefox-esr-153.x`.
