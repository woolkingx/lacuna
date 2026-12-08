---
number: 142
directory: toolkit
module: content-relevancy
status: patch_created
patch_file: 142-content-relevancy.patch
last_updated: 2026-12-08T12:27:00+08:00
patch_created: 2026-12-08
---

# 142-toolkit-content-relevancy

## Conclusion

- Patch: `142-content-relevancy.patch`
- Prefs: none (links existing `patch.services.settings.enabled` with native `toolkit.contentRelevancy.enabled` / Nimbus `shouldEnable`; zero new `patch.*` switch).
- Fixes upstream unconditional `RustRelevancyStoreManager` / `SharedRemoteSettingsService.rustService()` instantiation inside `ContentRelevancyManager.init()` by lazily constructing the Rust store only in `#enable()` when `!Services.prefs.getBoolPref("patch.services.settings.enabled", true) && this.shouldEnable`, while observing `patch.services.settings.enabled` and safely cleaning up the shutdown blocker/store on disable.

## Changelog

### 2026-12-08 - Initial creation (lazy-store linkage to existing RS switch, zero new pref)

- Created `142-toolkit/142-content-relevancy.patch` (`ContentRelevancyManager.sys.mjs`).
- Avoided adding a parallel `patch.*` switch; relies directly on native `shouldEnable` + existing `patch.services.settings.enabled` (`200-ui` unchanged).
