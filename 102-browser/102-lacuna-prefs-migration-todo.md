---
number: 102
directory: browser
module: lacuna-prefs-migration
status: patch_created
patch_file: 102-lacuna-prefs-migration.patch
last_updated: 2026-12-07T22:05:00+08:00
patch_created: 2026-12-07
---

# 102-browser-lacuna-prefs-migration

## Conclusion

- Patch: `102-lacuna-prefs-migration.patch`
- Prefs: none (consumes generated `100-custom/LacunaPrefsMigration.sys.mjs`, staged at `browser/components/LacunaPrefsMigration.sys.mjs` / `resource:///modules/LacunaPrefsMigration.sys.mjs`)
- Hooks `profile-do-change` in `BrowserGlue._init()` so legacy `l0-l2` `prefs.js` user overrides matching `00-lacuna.js` defaults (plus retired `patch.lacuna.prefs.loaded`, empty `extensions.getAddons.langpacks.url`, and empty FxA URL overrides when `identity.fxaccounts.enabled == false`) are cleared safely before `policies-startup`, `addons-startup`, `profile-after-change`, and UI startup. Preserves all explicit user customizations (`userVal !== defaultVal`).

## Changelog

### 2026-12-07 - Added early profile-do-change legacy prefs migration hook (Plan M2)

- Registered `LacunaPrefsMigration.sys.mjs` in `browser/components/moz.build` (`EXTRA_JS_MODULES`).
- Added `"profile-do-change"` observer in `BrowserGlue._init()` / `BrowserGlue.observe()` calling `lazy.LacunaPrefsMigration.migrateOnStartup()`.
- Verified clean `git apply -R --check` in `firefox-esr-153.x`.
