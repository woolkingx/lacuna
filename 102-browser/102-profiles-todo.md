---
number: 102
directory: browser
module: profiles
status: patch_created
patch_file: 102-profiles.patch
last_updated: 2026-12-08T22:15:00+08:00
patch_created: 2026-12-03
---

# 102-browser-profiles

Research provenance: [`2026-10-26-esr-153-102-profiles-research-report.md`](../docs/report/2026-10-26-esr-153-102-profiles-research-report.md)

## Conclusion

- **2026-12-08 (Batch 1 `OPT-02`):** Inverted `patch.browser.profiles.enabled` to Doctrine positive block-by-default polarity (`true` = disable Selectable Profiles UI & shared SQLite datastore, `false` = allow upstream behavior) in `102-profiles.patch`, `102-profiles-prefs.json`, and `generate_pane.py` label.

- **Decision result:** `patch_created` ([`102-profiles.patch`](./102-profiles.patch) + [`102-profiles-prefs.json`](./102-profiles-prefs.json)).
- **Added Patch Switch:** `"patch.browser.profiles.enabled": true` (`true` = disable UI & shared SQLite datastore, paired with `"browser.profiles.enabled": false`).
- **Core rationale:** In ESR 153, even when `browser.profiles.enabled = false`, `SelectableProfileService.#init()` still calls `await ProfilesDatastoreService.storeID` before checking `isEnabled`, triggering `ProfilesDatastoreService.#initConnection()` -> `maybeCreateStoreID()` -> creating `Profile Groups/` and the `<storeID>.sqlite` single shared DB. This violates Lacuna portable's principle of "strict isolation by separate directories with no shared DB" and cannot be blocked by the native pref alone.
- **Patch implementation:**
  - `toolkit/profile/ProfilesDatastoreService.sys.mjs`: Checks `patch.browser.profiles.enabled` (fallback `true`) in `#init()` and `getStartupMigrationConnection()`, exiting immediately when `true` to completely block creation of `storeID`, `Profile Groups/`, and `<storeID>.sqlite`.
  - `browser/components/profiles/SelectableProfileService.sys.mjs`: Checks `patch.browser.profiles.enabled` (fallback `true`) at the start of `#getEnabledState()` and `#init()`, returning `false` / exiting immediately when `true` to avoid pre-registering Nimbus observers or triggering datastore initialization.
  - Legacy `profiles.ini`, `-P` / `-profile`, `about:profiles`, and `201-portable` independent directory mechanisms remain completely preserved and unaffected.

## Scope to verify later

- Trace the `browser.profiles.enabled` gate, profile selector/creation UI, startup initialization, and all caller conditions in ESR 153.
- Check whether the gate is overridden by channel, enterprise policy, distribution policy, or profile state.
- Separate local profile management from FxA/Sync, Backup archive/restore, containers, and portable profile handling.
- Compare LibreWolf, Mullvad, and Tor 153 profile treatment; do not infer from their unrelated Backup or FxA settings.
- Check whether an old ESR 140 channel-dependent pref or policy remains in Lacuna and whether it has stale polarity or precedence.
- Record `Observed`, `Inferred`, and `UNKNOWN`; no implementation until the product scope is explicit.

## Decision boundary

- Do not disable or enable Profiles solely because ESR 153 changes the upstream default.
- If Lacuna's portable profile model makes profile management redundant or risky, record that as a separate product decision before adding a pref or lock.
- Do not infer account/Sync/Backup behavior from the Profiles gate.

## Acceptance

- ESR 153 profile-management entrypoints and effective pref precedence are classified.
- Profile management is separated from Backup, FxA/Sync, containers, and portable-profile behavior.
- Any Lacuna action is supported by an explicit product decision and bounded source verification.

## Changelog

### 2026-12-03 - Created 102-profiles.patch and added patch switch to completely disable single shared DB

- Confirmed `browser.profiles.enabled = false` alone cannot stop `SelectableProfileService.#init()` from prematurely calling `ProfilesDatastoreService.storeID` and creating the `Profile Groups/<storeID>.sqlite` shared DB.
- Adopted `patch_created`: created `102-profiles.patch` (adding the `patch.browser.profiles.enabled` switch with default fallback `true` in `ProfilesDatastoreService.sys.mjs` and `SelectableProfileService.sys.mjs`), and set `"patch.browser.profiles.enabled": false` in `102-profiles-prefs.json`.
- Verified `sha256` restoration consistency and `git apply --check` pass; legacy `profiles.ini` / `-P` / `-profile` / `201-portable` independent directories remain unchanged.

### 2026-12-03 - Decided on prefs_only to disable upstream Selectable Profiles (prohibit shared DB)

- Per owner architectural decision, adopted `prefs_only`, created `102-profiles-prefs.json` setting `"browser.profiles.enabled": false` (`patch_file: none`).
- Confirmed Mozilla Selectable Profiles' shared SQLite datastore (`storeID`) mixes multi-profile metadata into a single DB, conflicting with the portable "full isolation by separate directories" principle; any future portable multi-profile feature will be designed separately using an independent-directory model.
- Original files backed up in `.trash/102-profiles-esr153-20261203/`; `BlockAboutProfiles` may be evaluated in `200-ui` during integration if needed.

### 2026-10-15 - Recorded ESR 153 Profiles preference migration

- Added a dedicated todo because `browser.profiles.enabled` changes scope between ESR 140 and ESR 153.
- Deferred product decision and implementation pending bounded caller and policy analysis.

### 2026-12-03 - ESR 153.8 Nimbus Profiles Datastore Sync & Arkenfox Cross-Profile Warning Todo

- **Observed gap:** The following prefs added in `153.8.0esr` (default `true`) were not yet included in `prefs-template.js`:
  - `nimbus.profilesdatastoreservice.read.enabled`
  - `nimbus.profilesdatastoreservice.sync.enabled`
  - `services.sync.prefs.sync.nimbus.rollouts.enabled`
- **Resolved:** Added `nimbus.profilesdatastoreservice.{read,sync}.enabled = false` and `services.sync.prefs.sync.nimbus.rollouts.enabled = false` to `102-profiles-prefs.json`.
