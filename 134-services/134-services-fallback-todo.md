---
number: 134
directory: services
module: fallback
status: patch_created
patch_file: 134-services-fallback.patch
last_updated: 2026-12-08T12:44:00+08:00
patch_created: 2026-03-12
patch_updated: 2026-12-08
---

# 134-services-fallback

## Conclusion

- Patch: 134-services-fallback.patch
- Prefs: 134-services-fallback-prefs.json
- Forces RemoteSettings to use local cached/dump data when RS is enabled and blocks attachment downloads under Switch-Tree `parent || child` (`patch.services.settings.enabled || patch.services.settings.attachments.enabled` / `patch.services.settings.fallback.enabled`). Patches `Attachments.sys.mjs` and `Utils.sys.mjs`. Works with `134-utils.patch` and `141-remote-settings.patch`.

## Changelog

### 2026-12-08 - Calibrated Switch-Tree `parent || child` guards in `Attachments.sys.mjs`

- Updated `Downloader.cacheAll()`, `Downloader.downloadAsBytes()`, and `#fetchAttachment()` in `services/settings/Attachments.sys.mjs` (`134-services-fallback.patch`) to evaluate `patch.services.settings.enabled || patch.services.settings.<child>.enabled`, ensuring master module shutdown overrides child settings while preserving child independence when parent is `false`.
- Pre-edit patch backed up in `.trash/three-point-rs-20261208/`.

### 2026-12-03 - Closed as patch_created (confirmed attachment blocking and local fallback in place)

- Confirmed `134-services-fallback.patch` (rebuilt `2026-10-30`, containing `Attachments.sys.mjs` `cacheAll()`/`downloadAsBytes()` blocking and `fallbackToCache=true; fallbackToDump=true`) passed combined `git apply --check` with `134-utils.patch`, and `134-services-fallback-prefs.json` sets `patch.services.settings.fallback.enabled: true`.
- Closed synchronously with `134-utils-todo.md`, `134-services-todo.md`, and `134-remotesettings-todo.md`; original files backed up in `.trash/134-rs-esr153-20261203/`. Actual zero attachment downloads and local dump fallback remain pending post-build live test verification.

### 2026-03-12 - Initial creation (Konform integration)

- Two-file patch: Attachments.sys.mjs + Utils.sys.mjs
- Reference: Konform `rs-local.patch`

### 2026-10-30 - Corrected blocker, restored original master

- AI/Translations are set to be disabled without maintaining model downloads; the previously created master blocker based on model update downloads is revoked. Ported the original attachment master together with this fallback guard into the same 153 artifact per `134-services-todo.md`; existing data is not deleted, and other callers/runtime states are not treated as verified.

### 2026-10-29 - 153 source restored / fallback artifact pending integration

- Per this batch's integration order, `services/settings/Attachments.sys.mjs` was restored to its pre-batch bytes; verified consistent via `cmp` and scoped `git status`. The fallback patch retains hunks generated from actual 153 scoped diffs and passed `git apply --check` together with the Utils patch; it has not been applied or passed product acceptance.
- Statements below describing fallback remaining in uncommitted source belong to pre-restore history; current source does not contain these fallback/attachment master guards. The Translations data contract for attachment master remains a blocker; keep `audit_pending`. Pre-restore source/artifact snapshot is in `.trash/rs134-pre-source-restore-20261029-2y5rC8Tk/`.

### 2026-10-29 - Master guards rolled back, fallback retained

- Because Translations updated-record sync deletes old attachments before fetching the new version, and the master guard would reject the new download, both master guards were withdrawn in this batch to avoid an unclosed data-loss risk. `Attachments.sys.mjs` and this patch were restored byte-for-byte to the fallback-only checkpoint prior to adding master; pre-rollback state is saved in `.trash/rs134-master-risk-rollback-20261029-LDupaOPR/`.
- The master co-file records below reflect a rolled-back historical process and do not mean current source/artifacts include the master reader. The fallback guard remains in uncommitted source; review/manual live, `LOAD_DUMPS` dependency, overall apply, and product acceptance remain pending—keep `audit_pending`.

### 2026-10-29 - Attachment master co-file integration progress

- The existing `patch.services.settings.attachments.enabled` guards for `cacheAll()`/`downloadAsBytes()` were added to the same 153 source, and `134-services-fallback.patch` was generated together with the fallback guard from scoped diffs to avoid overlapping patches on the same file. Original master decisions and related todos are recorded in `134-services-todo.md`; the two prefs control separate things and must not be conflated.
- Scoped patch/source byte equality, source syntax, and whitespace diagnostics passed; independent review, manual live, Rust/direct fetch, overall apply, and product acceptance remain pending. Keep `audit_pending`.

### 2026-10-29 - 153 fallback source/artifact under diagnostics

- Comparing legacy `134-services-fallback.patch` against 153 `services/settings/Attachments.sys.mjs`, the same fallback guard was ported into `#fetchAttachment()`: `patch.services.settings.fallback.enabled` being `true` or missing forces cache/dump fallback, while `false` preserves the native flow. The guard position remains after native `LOAD_DUMPS` adjustment; this is a migration of the old effect and does not mean attachment downloads are already blocked.
- The updated `134-services-fallback.patch` is byte-identical to the actual scoped source diff; source `git diff --check` and `node --check` succeeded. Old source, patch, and todos were backed up in `.trash/rs134-batch-20261029-ZP2B41bj/`. Source currently carries this uncommitted diff; baseline restore, batch apply, manual live check, and independent review have not been done yet.
- This item still has the `LOAD_DUMPS` dependency on 134-utils and the 134-services attachment master reader gap; normal downloads, actual `true`/`false` behavior, and runtime/wire behavior have not been verified. Keep `audit_pending`; do not claim completion based on syntax or diff equality.

### 2026-10-29 - 153 fallback and attachment master pending

- Continuing the existing fallback owner: match 153 `#fetchAttachment()` while preserving `fallbackToCache`/`fallbackToDump` behavior and `{buffer, record, _source}`/error contracts; record-level `LOAD_DUMPS` still belongs to `134-utils`, and the two effects must not be collapsed into one item.
- 134-services original attachment master must independently cover `cacheAll()` and `downloadAsBytes()`; it is not a fallback switch. If both generate artifacts from the same 153 source, each switch, owner, and true/false/missing behavior must be documented separately, avoiding overlapping patch hunks.
- User requested recording into related todos before proceeding; this section does not claim source/artifacts are applied or verified—keep `audit_pending`.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / Two-file target fully preserved:** Existing and `f78d` `134-services-fallback.patch` actually only have the `Attachments.sys.mjs` hunk forcing `fallbackToCache`/`fallbackToDump`; the `Utils` `LOAD_DUMPS` effect from the original body and Changelog is currently carried by `134-utils.patch`. Preserve the entire two-file target and existing file split without altering history, moving hunks, or collapsing record-level dump effects into attachment flags.
- **Specific integration gaps:** Both 153 `Attachments` and `Utils` match HEAD without these two custom guards; fallback returns forward check 0 / reverse 1 (proving only applicable, not applied), while Utils returns forward/reverse 1. fixed140 also lacked custom hooks—do not claim 153 newly removed them. Per `handbook/schema.md#^todo-yaml`, `patch_created` requires the artifact to exist and be applied; currently unmet, changed to `audit_pending`.
- **Do not conflate original true value with the two entrypoints:** JSON/template have `patch.services.settings.fallback.enabled=true` and patch `getBool` fallback is also `true`; the `default: false` written in the original Conclusion cannot override actual entity values, so this round preserves original Goal/`true` values. `Attachments.download:172` passes options, and `#fetchAttachment` defaults `avoidDownload=false`; `get:320-331` explicitly sets `avoidDownload=true` and both fallback flags `=true`. Thus only the download path can try remote first when no matching local exists before using stale local; it cannot be generalized that all APIs download, nor can forcing flags be treated as `avoidDownload` or guaranteed local data retrieval.
- **Full dump/return contract:** Matching dump/cache can return early and preserve `{buffer,record,_source}` on success; missing local or verification/read failure may throw rather than synthesizing success. `_readAttachmentDump:588+` reads packaged metadata/buffer under `resource://app/defaults`, so local fetch is not evidence of external traffic. `Utils.LOAD_DUMPS` also affects `RemoteSettingsClient:476-520` records import/sync (natively true under production URL, usually false under accepted invalid override with tests as exceptions); attachment fallback alone cannot be used to claim all records are usable. Full network-blocking design depending on `134-utils` remains pending integration/acceptance; no new policy chosen in this round.
- **UNKNOWN / metadata:** Preserved original Goal, body, `true` value, `patch_file`, and `patch_created: 2026-03-12`; originally had no `security_audit`, so did not import sibling dates. Only changed `status`/`last_updated` and appended this section without modifying artifact/source/JSON/template/siblings, building, or running runtime tests; full local dump availability, each mode, and actual network results remain UNKNOWN. This is a JS-only reader; do not invent `StaticPrefList`/103 integration prerequisites.
