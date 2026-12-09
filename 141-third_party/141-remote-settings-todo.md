---
number: 141
directory: third_party
module: remote-settings
status: patch_created
patch_file: 141-remote-settings.patch
last_updated: 2026-12-08T22:40:00+08:00
patch_created: 2026-12-08
patch_updated: 2026-12-08
---

# 141-third_party-remote-settings

## Conclusion

- Patch: `141-remote-settings.patch`
- Prefs: uses `patch.services.settings.enabled` (module-level parent) and `patch.services.settings.attachments.enabled` (`fn.call` child) declared in `134-services/134-services-prefs.json` and mirrored to Rust via `103-build/103-staticpreflist.patch` + `142-toolkit/142-rust-remote-settings.patch` (`GkRust_Init()`).
- Rust Remote Settings Switch Tree & Fallback Removal (`third_party/application-services/components/remote_settings/src/{lib,error,config,service,client}.rs`):
  - Exposes `#[no_mangle] pub extern "C" fn lacuna_remote_settings_set_disabled_fn` and `lacuna_remote_settings_set_attachments_disabled_fn` (zero `Cargo.toml`/`Cargo.lock` edits; standalone Cargo tests default to `false`).
  - Removes silent `RemoteSettingsServer::Prod` fallback on malformed custom URLs via `BaseUrl::unconfigured()` (`"invalid://unconfigured"`, filtered to `None` in `service.client_url()`) inside `config.rs`/`service.rs` plus `url.scheme() == "invalid"` check in `ViaductApiClient::make_request()`, keeping 100% upstream `client.rs` signatures (`0` deleted upstream lines in `client.rs`) and `lacuna_rs_attachments_disabled()` self-contained (`enabled || attachments.enabled`).
- **2026-12-08 (Batch 5 `OPT-16`):** Restored upstream `client.rs` signatures (`RemoteSettingsClientInner`, `ApiClient`, `ViaductApiClient`, `BaseUrl`) via `BaseUrl::unconfigured()` sentinel in `config.rs`/`service.rs` and `url.scheme() == "invalid"` guard in `make_request()`; updated `142-rust-remote-settings.patch` `lacuna_rs_attachments_disabled()` to `enabled || attachments.enabled`.
  - Enforces **module-level shutdown** when `patch.services.settings.enabled == true`: line-1 early returns on `service.sync()` (`Ok(vec![])`), `client.get_records()` / `get_last_modified_timestamp()` (`Ok(None)`), `run_maintenance()` / `reset_storage()` (`Ok(())`), and Info-only `Err(Error::DisabledError)` on `client.sync()` / `get_attachment()` — **zero SQLite open, zero `packaged_collections!` / `packaged_attachments!` reads, zero HTTP, zero console errors, zero panics**.
  - When parent `patch.services.settings.enabled == false`, child `patch.services.settings.attachments.enabled == true` still cleanly blocks network `fetch_attachment()` (`fn.call` level).

## Changelog

### 2026-12-08 - Initial creation & Switch-Tree calibration (module shutdown + fn.call child gate)

- Created `141-third_party/141-remote-settings.patch` covering `lib.rs`, `error.rs`, `config.rs`, `service.rs`, and `client.rs` without modifying `Cargo.toml` or `Cargo.lock`.
- Calibrated `client.rs` to perform strict line-1 module-level early-returns (`0` SQLite/packaged dumps) under `patch.services.settings.enabled`, while preserving independent `fn.call` attachment blocking under `patch.services.settings.attachments.enabled`.
- Added unit tests `test_lacuna_gate_blocks_network_and_preserves_reversibility` and `test_lacuna_attachments_gate_independent_from_rs_gate` in `service.rs`.
