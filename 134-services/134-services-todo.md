---
number: 134
directory: services
module: services
status: prefs_only
last_updated: 2026-12-03T02:39:53+08:00
---

# 134-services

## Conclusion

- Patch: none
- Prefs: 134-services-prefs.json
- Master services prefs (RemoteSettings master switch, Sync marker pref). Source-level patches in 134-utils and 134-services-fallback.

### 2026-12-03 - Closed as prefs_only (synced closure with 134-utils/134-services-fallback)

- Closed synchronously with `134-utils-todo.md`, `134-services-fallback-todo.md`, and `134-remotesettings-todo.md` as `prefs_only`; `patch.services.settings.enabled: true` and `patch.services.settings.attachments.enabled: true` in `134-services-prefs.json` are fully implemented by `134-utils.patch` (including `RustSharedRemoteSettingsService` guard) and `134-services-fallback.patch`.
- Original files backed up in `.trash/134-rs-esr153-20261203/`; actual runtime RS behavior remains pending post-build live test verification.

### 2026-10-30 - Corrected Translations blocker

- User confirmed AI is completely disabled; legacy `browser.translations.enable=false` does not require maintaining model downloads or updates. Previously requiring extra in-flight coordination and rolling back the attachment master due to Translations model update flow was an incorrect inference; revoked that blocker and resumed porting the original 140 attachment master with existing `true`/missing protection and `false` native semantics. Existing data is not actively deleted.
- This does not mean other RS attachment callers, security feed freshness, Rust, or actual runtime are verified; still verify their contracts per original todos.

### 2026-10-29 - Attachment cache and in-flight risk

- `Attachments.sys.mjs` defaults its cache key to `record.id`, and `cacheImpl.set` after remote download is asynchronous without awaiting persistence; when old/new records share an ID, simply downloading first and deleting old could delete the new entry, and an old in-flight `set` could also complete after the new `set`. This is same-family context-isolated static review and source evidence, not observed runtime data loss.
- Skipping Translations replacement when master is `true` can prevent that handler from deleting old cache, though record/attachment version compatibility remains UNKNOWN; merely blocking new sync entrypoints also cannot cancel already in-flight sync/download/cache writes. Must be handled alongside `102-translations-todo.md` `false`-native, toggle/in-flight, and local data contracts; attachment master guard remains rolled back and `audit_pending`.

### 2026-10-29 - Attachment master temporarily rolled back (supersedes progress below)

- Comparing old and new sources revealed that both ESR 140.9 and 153 Translations updated-record sync execute `deleteDownloaded(old)` before `download(new)` when an old attachment is already downloaded; this is an inherited contract, not new in 153. If attachment master rejects the new download first, it could leave old attachments deleted without obtaining the new version. This conditional data-loss risk violates this batch's constraint to preserve existing data.
- Therefore, the master guards added to `cacheAll()`/`downloadAsBytes()` were withdrawn; source and `134-services-fallback.patch` were first restored byte-for-byte to the pre-master fallback-only checkpoint, and temporary source was subsequently restored to pre-batch bytes while keeping the fallback-only artifact pending integration. Pre-rollback state is saved in `.trash/rs134-master-risk-rollback-20261029-LDupaOPR/`, and the original pre-master snapshot is in `.trash/rs134-attachment-master-20261029-UJUkFpQJ/`.
- Attachment master reader is unintegrated again; must clarify data/failure contracts with `102-translations-todo.md` and other callers before choosing a safe order again—do not treat the risk as fixed. Keep `audit_pending`.

### 2026-10-29 - Attachment master 153 source/artifact under diagnostics

- Added the existing `patch.services.settings.attachments.enabled` reader to `cacheAll()` and `downloadAsBytes()` in 153 `services/settings/Attachments.sys.mjs` per the 140 historical guard: `true`/missing returns `null` and throws `Downloader.DownloadError` respectively, while `false` preserves the native path. This guard does not affect normal web Downloads API; local attachment fallback remains controlled by the other existing switch.
- To avoid two overlapping patches for the same source file, `134-services-fallback.patch` was updated in this batch from the scoped source diff together with the fallback guard; decisions and switches for master vs. fallback still belong to this todo and the fallback todo respectively and are not merged into a single semantic. The patch is byte-identical to the current source diff, and syntax/whitespace diagnostics passed; exact backups exist for old source/artifacts. Related source still has uncommitted changes; independent review, manual live, and overall apply are incomplete.
- This source change is limited to JS RS `Downloader`; it cannot be used to claim Rust RS, direct fetches, startup bundles, or all official service downloads are blocked. Keep `audit_pending`; no product acceptance executed.

### 2026-10-29 - Original attachment master decision pending

- 140 history `61fdffe0f1e`'s `134-services-attachments.patch` blocked `cacheAll()` and `downloadAsBytes()` using `false=protection` at the time; after `8f5dc7ec6d1` that artifact was removed, and current `patch.services.settings.attachments.enabled=true` has no reader in inspected artifacts or 153 source. Preserve current true/false/missing polarity and original goal, without substituting fallback flags for master.
- Pending within the 134 owner: compare 153 `Attachments.sys.mjs` bulk `null`, bytes `DownloadError`, local cache/dump fallback, and existing caller contracts; control only RS official service attachments, without conflating normal web downloads or all system-principal requests into the same path. Related fallback owner todos are recorded in `134-services-fallback-todo.md`.
- This section states the exact contract pending work and does not mean a reader/patch has been generated, applied, or verified; keep `audit_pending`.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / Original Goal and two `true` values preserved:** Actual JSON only has `patch.services.settings.enabled` and `patch.services.settings.attachments.enabled`, both bool `true` and matching the template one-to-one. History `7eb7dbf2ddf` explicitly defined `true=protection/blocked`—do not override from the literal word `enabled`, nor flip values to `false` to evade missing readers; preserve master, attachment blocking, and original Sync text scope.
- **Two distinct specific gaps:** Master has `134-utils.patch` `SERVER_URL`/`LOAD_DUMPS`/legacy `SearchUtils` effects, yet 153 `Utils` still matches HEAD with no guard and artifact forward/reverse both return 1; attachment master has no reader at all in current authored `*.patch`, not merely an unapplied guard. 153 settings/sync sources lack both custom reads; searching `services`/`browser`/`toolkit` in the fixed140 commit for the attachments key also yielded 0 exact matches, so do not claim 153 newly removed it or pretend the master was inherited. Thus `prefs_only` cannot represent completed original source-dependent protection; changed to `audit_pending`.
- **Do not substitute another flag:** `134-services-fallback.patch` reads `patch.services.settings.fallback.enabled`, not `attachments.enabled`; its applicable-but-unapplied status (forward 0 / reverse 1) and cache/dump effects cannot be treated as attachment master being implemented. Preserve original full effects and respective ownership without moving hunks, adding new policies, or assuming all downloads stopped just because fallback succeeds.
- **Original Sync marker text / existing decision:** Own JSON across `8f5 -> 7eb -> f78` always had only these two RS keys and no Sync marker. Read 134-sync's existing single-FxA-gate/`Prefs: none` decision; actual `services/sync/Weave.sys.mjs:142-146` uses username and `identity.fxaccounts.enabled`. This is another owner's control/coverage—do not add a third key, re-request a Sync product decision, or substitute the native Sync gate for these two RemoteSettings gaps; preserve original generic text while noting the corresponding gap.
- **UNKNOWN / metadata:** Preserved `f78d` original Goal/full body/values without modifying source/patch/JSON/template/siblings; this is an integration/missing-reader issue for JS-only readers, so do not fabricate 103 or `StaticPrefList` prerequisites. Unbuilt, with runtime/profile/mode and actual network acceptance UNKNOWN; the gap is physical source evidence, not solely sibling pending. Originally had no `patch_created`/`security_audit`, so do not import 134-sync Jan03; only changed `status`/`last_updated` and appended this section.
