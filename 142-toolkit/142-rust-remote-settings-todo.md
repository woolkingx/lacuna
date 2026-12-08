---
number: 142
directory: toolkit
module: rust-remote-settings
status: patch_created
patch_file: 142-rust-remote-settings.patch
last_updated: 2026-12-08T12:20:00+08:00
patch_created: 2026-12-08
---

# 142-toolkit-rust-remote-settings

## Conclusion

- Patch: `142-rust-remote-settings.patch`
- Prefs: reads `patch.services.settings.enabled` and `patch.services.settings.attachments.enabled` via `static_prefs::pref!` (`RelaxedAtomicBool`, `rust: true` in `103-build/103-staticpreflist.patch`).
- Registers both `StaticPrefs` callback gates inside `toolkit/library/rust/shared/lib.rs` (`#[cfg(not(target_os = "android"))] GkRust_Init()`), bridging live desktop pref state into `remote_settings` without changing any `Cargo.toml` or `Cargo.lock`.

## Changelog

### 2026-12-08 - Initial creation (`GkRust_Init` StaticPrefs C-ABI bridge)

- Created `142-toolkit/142-rust-remote-settings.patch` registering `lacuna_rs_disabled` and `lacuna_rs_attachments_disabled` in `GkRust_Init()`.
