---
number: 134
directory: services
module: remotesettings
status: superseded
last_updated: 2026-12-08T12:20:00+08:00
---

# 134-services-remotesettings

## Conclusion

- Patch: none (superseded by switch-gated JS/Rust Transform guards in `134-utils.patch`, `141-remote-settings.patch`, and `142-rust-remote-settings.patch`)
- Prefs: retired (`134-remotesettings-prefs.json` moved to `.trash/three-point-rs-20261208/134-remotesettings-prefs.json.retired`)
- Upstream `services.settings.server` remains untouched on Default branch for clean `patch.services.settings.enabled = false` opt-out; legacy stale `"https://%.invalid"` user prefs are cleared on startup via `LacunaPrefsMigration` (`MIGRATION_VERSION = 2`).

### 2026-12-08 - Superseded invalid-URL seed in favor of switch-gated Transform isolation

- Retired `134-remotesettings-prefs.json` (`services.settings.server = "https://%.invalid"`) to `.trash/three-point-rs-20261208/` because passing an unparseable IDNA domain triggered silent `RemoteSettingsServer::Prod` fallback + `IdnaError` inside `remote_settings`.
- Replaced with reversible `StaticPrefs` + JS/Rust Transform entry guards (`134-utils`, `141-remote-settings`, `142-rust-remote-settings`) and unnecessary Rust handler shutdown (`ContentRelevancy`, `SuggestBackendRust`, `ContextId`).

### 2026-12-03 - Closed as prefs_only (synced with 134-utils completing Rust Shared RS guard)

- Closed synchronously with `134-utils-todo.md`, `134-services-fallback-todo.md`, and `134-services-todo.md` as `prefs_only` (`134-remotesettings-prefs.json` keeps `services.settings.server: "https://%.invalid"`).
- `134-utils.patch` now covers both JS `Utils.sys.mjs` (`SERVER_URL`/`shouldSkipRemoteActivity`/`LOAD_DUMPS`) and `RustSharedRemoteSettingsService.sys.mjs` (`sync()` and `#makeServer()` to prevent falling back to the production URL), paired with `134-services-fallback.patch` to block attachment downloads.
- Original files backed up in `.trash/134-rs-esr153-20261203/`; actual zero RS connections remain pending post-build live test verification.

### 2026-10-29 - AI/ML collections handoff

The AI/ML shutdown requires coverage of `ai-window-prompts`, `ai-window-telemetry-prompts`, `ai-window-telemetry-triggers`, `ml-inference-request-options`, `ml-onnx-runtime`, `ml-inference-options`, `ml-inference-words-block-list` and `ml-model-allow-deny-list`. Preserve the existing shared owner and its switches; distinguish startup bundle/get, timer/push poll, collection sync and attachment downloads. The [AI hardening patch](../102-browser/102-genai-hardening.patch) only guards AI-owned callers and ModelHub; it does not replace this shared migration. Existing 134 artifacts remain unintegrated, and neither an invalid server URL nor caller-local gates prove absence of DNS/traffic. Keep status `audit_pending` until this owner's source work and verification are complete.

### 2026-10-29 - URLbar collection owner handoff

- **Incoming dependency from `102-browser/102-urlbar`:** `browser/components/urlbar/UrlbarSearchTermsPersistence.sys.mjs` registers `RemoteSettings("urlbar-persisted-search-terms")` during `browser-idle-startup` and calls `RemoteSettingsClient.get()` with the native default `syncIfEmpty=true`.
- **Shared-path coverage:** changing that caller to `get({ syncIfEmpty: false })` would only remove the empty-DB implicit sync. It would not cover `RemoteSettingsComponents`' daily timer or push/startup `RemoteSettings.pollChanges()`; `pollChanges()` can call `client.maybeSync()` for the collection, and `_client()` can recreate a known client from local DB or packaged dump.
- **Owner decision required here:** define and implement the shared RemoteSettings/collection-level control that covers timer, push/startup poll, and direct sync without silently breaking unrelated RemoteSettings consumers or manual UI flows. The existing `134-utils.patch` and `134-services-fallback.patch` artifacts are not integrated into ESR-153 source and are not acceptance evidence.
- **Return contract to [102-urlbar](../102-browser/102-urlbar-todo.md):** URLbar follows the 140 split of responsibilities, closing its research decision as `no_patch_needed` with no new URLbar patch or dedicated prefs. This module owns the 153 migration of the existing RS solution and collection coverage acceptance, and must not block the URLbar research decision because this item is still incomplete. Retain `urlbar-persisted-search-terms` get/timer/push and local-data/manual-flow acceptance cases.

### 2026-10-30 - Corrected AI shutdown boundary

- User confirmed AI is completely disabled; the attachment master blocker previously derived from Translations model update downloads is revoked, continuing the original master port per `134-services-todo.md`. Existing data is not actively deleted; other attachment consumers, Rust production fallback, in-flight operations, and actual runtime do not automatically PASS as a result.

### 2026-10-29 - 134 JS artifacts pending batch integration

- `134-utils.patch` and `134-services-fallback.patch` were rebuilt from temporary 153 scoped source diffs; combined `git apply --check` passed for both. `Utils.sys.mjs` and `Attachments.sys.mjs` were restored byte-for-byte to their pre-batch state; therefore, statements below saying "added to uncommitted source" reflect pre-restore history and do not mean current source has patches applied.
- Attachment master was rolled back due to Translations delete-old/reject-new risk, and Rust production fallback and other direct/in-flight paths remain unhandled; patch applicability must not be used to claim shared protection or product acceptance is complete. Keep `audit_pending`.

### 2026-10-29 - JS Utils artifact progress

- `134-utils.patch` was rebuilt from the current scoped source diff of 153 `Utils.sys.mjs` and is byte-identical to that diff; includes master server / JS shared skip and master/fallback `LOAD_DUMPS`. The old `SearchUtils.ENGINES_URLS` hunk has no corresponding table in 153; historical differences and the 153 search-config relationship are recorded in `134-utils-todo.md` and `142-toolkit-search-todo.md`.
- This is only a partial 134 JS Utils artifact; attachment master was rolled back due to Translations delete-old/reject-new data risk, and Rust RS production fallback, other direct fetches, in-flight operations, manual functions, and overall acceptance still await respective owners. Keep `audit_pending`; do not claim everything is blocked or product PASS.

### 2026-10-29 - JS shared skip gate source progress

- 153 `Utils.shouldSkipRemoteActivity` has been wired to the existing RS master in uncommitted source; `true`/missing causes read JS startup bundle/poll/direct sync paths to return early, while `false` preserves original native test/enterprise checks. Respective local data/caller/manual boundaries have already been recorded in Search, URLbar, Translations, New Tab, and security todo files.
- This does not cancel in-flight work, nor does it represent completion of Rust client-local sync, Content Relevancy, direct favicon fetch, attachment master, or other paths that do not read this getter. Full artifact/review/manual live/acceptance remain pending; keep `audit_pending`.

### 2026-10-29 - SERVER_URL source progress and Rust boundary

- The 140 master guard for `Utils.SERVER_URL` has been ported to 153 uncommitted source; `true`/missing returns the original invalid string, while `false` returns the native 153 selection. This is not evidence that all JS entrypoints are blocked; Rust RS constructor fallback on this invalid custom URL may still select production, and related callers/feature owners are to be handled per the notes below.
- `134-utils.patch` has not yet been rebuilt for full source/Search effects; do not use this source increment to claim all artifacts are migrated, runtime has zero traffic, or product acceptance is done.

### 2026-10-29 - LOAD_DUMPS related owner todos

- 153 `Utils.LOAD_DUMPS` has the original master/fallback guard ported in uncommitted source; when a caller uses the default `loadDumpIfNewer=true` and the packaged dump is newer than the local collection, native `RemoteSettingsClient.get()` can import the dump and replace the local RS collection. This is a source data contract and does not mean user files have been deleted.
- Exact caller relationships have been recorded in URLbar, Toolkit Search, New Tab, and Translations todos; Translations records caller explicitly passes `loadDumpIfNewer:false` and must be kept separate from other callers. `134-utils.patch` has not yet completed old-to-new mapping of other effects; product acceptance is not claimed.

### 2026-10-29 - Rust shared-service dependency and batched execution

- **Observed / Shared dependency:** 153 `toolkit/modules/RustSharedRemoteSettingsService.sys.mjs` converts `Utils.SERVER_URL` into Rust RS config; Rust `RemoteSettingsService::new` can fall back to production on an invalid custom base URL. This is conditional source behavior, not an observed request. `SuggestBackendRust.sys.mjs` checks `Utils.shouldSkipRemoteActivity` before acquiring the shared service; `toolkit/components/contentrelevancy/ContentRelevancyManager.sys.mjs` can populate `content-relevance` records/attachments via the shared service when Nimbus/ingest conditions hold, and its `ensureInterestDataPopulated()` call lacks the same JS gate.
- **URLbar relation:** `UrlbarProviderQuickSuggest.sys.mjs` interest ranking can call `ContentRelevancyManager.score()`; this specific relationship has been recorded back in `102-urlbar-todo.md`. Content Relevancy background data population and the ranking caller are separate paths; closing one caller cannot be used as proof that shared Rust RS is controlled.
- **Original owner / scope:** This todo owns shared RemoteSettings control and its JS/Rust coverage; this entry only records the shared dependency without reassigning all Content Relevancy product features to 134 or replacing its feature owner. Exact searches of existing `*-todo.md` and handbook found no named Content Relevancy owner; before modifying its source, the corresponding original todo must be confirmed and updated rather than self-assigning or claiming completion.
- **Batch order:** Handle 134 direct source/artifacts and this owner's records first, then process related todos according to actual dependencies and confirmed owners. Follow existing `patch.services.settings.enabled` true/false/missing semantics without inventing another global switch; do not use an invalid URL, JS local guard, fallback flags, or one caller's native gate to claim Rust shared clients are all controlled. Preserve normal web downloads and existing data.
- **Verification / status:** This section records pending dependencies as requested by the user, not completed implementation or acceptance. Keep `audit_pending`; verify JS/Rust clients, records/attachments, false/missing modes, error/return contracts, and in-flight boundaries separately, then run applicable acceptance on a fixed state.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / Original Goal preserved without narrowing:** Own JSON only has `services.settings.server=https://%.invalid`, matching the template; the template also has existing custom master/fallback `true`, but having values does not mean source readers are integrated. The original conclusion covers 134-utils `SERVER_URL`, `LOAD_DUMPS`, search-config effects, and 134-services-fallback cache/dump fallback; preserve all of them rather than verifying only the URL or choosing a new offline/security policy.
- **Specific incomplete items:** In 153 `services/settings/Utils.sys.mjs:53-77`, `allowServerURL` ignores invalid prefs under `RELEASE_OR_BETA` when not tests / `MOZ_REMOTE_SETTINGS_DEVTOOLS=1` / allowlisted URL, and lines 100-105 still use `AppConstants.REMOTE_SETTINGS_SERVER_URLS[0]`; lines 145-150 also lack the custom `LOAD_DUMPS` guard. `config/milestone.txt` is 153.4.0 with display `153.4.0esr`; `build/moz.configure/init.configure:1113-1116` and `1151` derive `RELEASE_OR_BETA` and `IS_ESR` respectively, not substituted by branding or update channel. Constants live in `toolkit/modules/AppConstants.sys.mjs:215-219`. Thus under normal Release/ESR, a single pref cannot prove the original source interception is active; status changed to `audit_pending`.
- **Full 134-utils / search scope:** Patch forward/reverse checks both return 1; source matches HEAD with no custom guards. Legacy `allowServerURLOverride`/singular `SERVER_URL` API differs from 153; the old `SearchUtils.ENGINES_URLS` table existed in fixed140 and is absent in 153, but `SearchEngineSelector.sys.mjs:45-47` still fetches `search-config-v2`/`overrides-v2`, and 330+ still has RS get/local retry. Preserve mapping of search protection effects for investigation rather than retiring them just because old names disappeared; keep the direction difference between authored `SearchUtils` (`blocked=!custom enabled`) and `Utils` (`true=block`) accurately without flipping values or choosing a new policy.
- **Fallback does not equal forcing no download:** `134-services-fallback.patch` returns forward 0 / reverse 1, and `Attachments.sys.mjs` still matches HEAD without that guard, so it is only applicable, not applied. `#fetchAttachment:345+` checks `LOAD_DUMPS` and matching dump/cache first; when no matching local exists, `!avoidDownload`, and `record.attachment` is present, it can still download first and then fall back to stale cache/dump. `fallbackToCache`/`fallbackToDump=true` alone does not equal `avoidDownload`, nor guarantee packaged data exists or succeeds; preserve `{buffer,record,_source}` and error contracts. Under normal production server, native `LOAD_DUMPS` can be true; under allowed invalid override it differs and cannot be conflated into an always-local result.
- **UNKNOWN / metadata:** Source capability is not observed traffic. Preserve full `f78d` body, existing values, and every patch effect without modifying source/prefs/patch/siblings, building, or running runtime tests; profile/full dump coverage and network acceptance remain UNKNOWN. Originally had no `patch_created`/`security_audit`, so do not import sibling dates from utils or fallback; only modified `status`/`last_updated` and appended this section.
