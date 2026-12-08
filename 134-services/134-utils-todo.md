---
number: 134
directory: services
module: utils
status: patch_created
patch_file: 134-utils.patch
last_updated: 2026-12-08T15:00:00+08:00
patch_created: 2026-01-18
patch_updated: 2026-12-08
---

# 134-services-utils

## Conclusion

- Patch: 134-utils.patch
- Prefs: via `patch.services.settings.enabled` in 134-services-prefs.json
- Core RemoteSettings interception across `Utils.sys.mjs`, `RemoteSettingsClient.sys.mjs`, and `RustSharedRemoteSettingsService.sys.mjs`: rejects external `Utils.fetch()` requests cleanly (`TypeError`) when `Utils.shouldSkipRemoteActivity` (`patch.services.settings.enabled`) is active, short-circuits `maybeSync()`, leaves upstream `SERVER_URL` intact on Default branch (removing `"https://%.invalid"`), keeps `LOAD_DUMPS = true`, and observes `patch.services.settings.enabled` for seamless `true -> false` runtime opt-out without wiping cache on `false -> true`.

## Changelog

### 2026-12-08 - Removed https://%.invalid crutch and standardized JS Transform gates

- Retired `"https://%.invalid"` override from `Utils.SERVER_URL` and `RustSharedRemoteSettingsService.#makeServer()` (paired with Rust Transform gates in `141-third_party/141-remote-settings.patch`).
- Added external URL rejection inside `Utils.fetch()` (normalizing string, `URL`, and `Request` inputs before checking `resource:`/`chrome:`) and early-return in `RemoteSettingsClient.prototype.maybeSync()` under `Utils.shouldSkipRemoteActivity`.
- Added `"patch.services.settings.enabled"` pref observer in `RustSharedRemoteSettingsService` calling `updateServer()` only on `true -> false` transitions when `#config.server === null`.
- Pre-edit `134-utils.patch` backed up in `.trash/three-point-rs-20261208/`.

### 2026-12-03 - Added RustSharedRemoteSettingsService guards and closed as patch_created

- Completed `134-utils.patch` per owner decision: in addition to `services/settings/Utils.sys.mjs` (`SERVER_URL` -> `"https://%.invalid"`, `shouldSkipRemoteActivity` -> `true`, `LOAD_DUMPS` -> `true`), added two guards in `toolkit/modules/RustSharedRemoteSettingsService.sys.mjs`:
  1. `sync()` returns immediately when `Utils.shouldSkipRemoteActivity` is `true`, preventing JS from triggering Rust shared `sync()`.
  2. `#makeServer(url)` passes `RemoteSettingsServer.Custom({ url })` (i.e., `"https://%.invalid"`) directly when `patch.services.settings.enabled` is `true` and not a test dummy URL, preventing returning `null` which would cause Rust `RemoteSettingsService::new` to fall back to the production URL.
- Closed synchronously with `134-services-fallback-todo.md`, `134-services-todo.md`, and `134-remotesettings-todo.md`; original files backed up in `.trash/134-rs-esr153-20261203/`.
- Verified `sha256` restore consistency and combined `git apply --check` passed; actual zero RS traffic and local dump operation remain pending post-build live test verification.

### 2026-03-12 - Konform integration + SearchUtils coverage

- SERVER_URL changed from `""` to `"https://%.invalid"` (Konform pattern)
- Added SearchUtils.sys.mjs ENGINES_URLS pref guard

### 2026-01-18 - Initial creation

- SERVER_URL + LOAD_DUMPS interception in Utils.sys.mjs

### 2026-10-29 - 153 JS Utils source restored / artifact pending integration

- Per this batch's integration order, `services/settings/Utils.sys.mjs` was restored from the temporary source diff to its pre-batch bytes; verified consistent via `cmp` and scoped `git status`. `134-utils.patch` retains the three hunks generated from that source diff and passed `git apply --check` together with the fallback patch; this is static applicability, not actual apply or product acceptance.
- Running `git diff --check -- 134-services/134-utils.patch` on the patch repository flags added blank context lines in the unified diff as trailing whitespace; preserve this valid patch format without altering source-equivalent content. Earlier source scoped `git diff --check` and current combined `git apply --check` passed; do not describe the patch-container diff check as PASS.
- Descriptions below of the guard residing in uncommitted source are pre-restore diagnostic history; current source does not contain that guard. Rust production fallback, legacy `SearchUtils` effect, manual/in-flight, attachment master, and safety data contracts remain unclosed; keep `audit_pending`. Pre-restore source/artifact snapshot is in `.trash/rs134-pre-source-restore-20261029-2y5rC8Tk/`.

### 2026-10-29 - 153 JS Utils artifact under diagnostics

- Rebuilt `134-utils.patch` from the current actual scoped diff of 153 `services/settings/Utils.sys.mjs`, containing three hunks: existing master `SERVER_URL`, 153 native `shouldSkipRemoteActivity`, and master/fallback `LOAD_DUMPS`; patch is byte-identical to the source diff, and source syntax/whitespace diagnostics passed. Source remains an uncommitted change without live diagnostics, full apply, build, or product acceptance yet.
- The legacy artifact's `SearchUtils.ENGINES_URLS` hunk does not appear in the new source diff because that table does not exist in 153; its production/stage URLs and inverted polarity are not byte-equivalent. The 153 `search-config-v2`/overrides shared JS RS sync mapping and 142 owner's DDG/metadata/callback todos have been recorded in `142-toolkit-search-todo.md`; do not claim all legacy search goals are complete. Legacy artifact is preserved in `.trash/rs134-batch-20261029-ZP2B41bj/artifacts/134-utils.patch` and Git history.
- Rust service production fallback, other direct fetches, in-flight work, manual UI, local collection replacement, and attachment master / Translations data protection remain unclosed; keep `audit_pending`, and do not claim overall network-free status from JS artifacts or syntax diagnostics.

### 2026-10-29 - 153 JS shared skip gate under diagnostics

- 153 `Utils.shouldSkipRemoteActivity` has been wired to existing `patch.services.settings.enabled` in uncommitted source: `true`/missing returns `true`, while `false` preserves native test/enterprise checks. Startup bundle, `pollChanges()`, and `RemoteSettingsClient.sync()` in read source read this gate; Rust Suggest initialization also reads it. This change does not cancel in-flight work, nor does it control Rust client-local sync or direct fetches that do not read this gate.
- 140 `SearchUtils.ENGINES_URLS` no longer exists in 153; `search-config-v2`/overrides goes through the 153 RS client, and this mapping has been recorded in `142-toolkit-search-todo.md`. Do not claim the legacy production/stage URL table and its inverted polarity are byte-equivalent; original DDG/metadata/callbacks effects continue to be handled by the original 142 todo.
- Source syntax/whitespace diagnostics passed; `134-utils.patch` still needs to be generated from complete scoped source, and JS shared gate review, manual live, Rust/in-flight, and product acceptance are incomplete. Keep `audit_pending`.

### 2026-10-29 - SERVER_URL source under diagnostics

- Ported the existing `patch.services.settings.enabled` server guard to 153 `services/settings/Utils.sys.mjs` per the 140 artifact: `true`/missing returns `https://%.invalid`, while `false` continues 153 native allowlist/server selection. Source scoped syntax/whitespace diagnostics passed, and the pre-edit `LOAD_DUMPS` checkpoint was backed up in `.trash/rs134-server-guard-20261029-p4f3w28J/`.
- This is getter source behavior and does not prove JS has stopped all network activity; 153 Rust RS constructor can fall back to production on an invalid custom URL. Master coverage of `Utils.shouldSkipRemoteActivity`, historical `SearchUtils` effect mapping, and complete canonical artifacts remain incomplete; Rust-related todos are in `134-remotesettings-todo.md`. This item remains `audit_pending`; do not claim overall protection or product acceptance.

### 2026-10-29 - LOAD_DUMPS source under diagnostics

- Ported the `LOAD_DUMPS` guard to 153 `services/settings/Utils.sys.mjs` against the 140 artifact: returns `true` when master or fallback pref is `true`/missing, and preserves native allowlist/test checks when both are `false`. Source has uncommitted diff; `node --check` and scoped whitespace diagnostics passed, while live and product acceptance remain incomplete.
- **Data contract:** The getter itself does not delete data, but enabling dumps affects `RemoteSettingsClient.get()`; when the local collection timestamp is older, native import can replace existing RS collection data with the packaged dump. Do not claim all local data contents remain completely unchanged; distinguish this native data migration from user files and verify recovery and safety data impact per shared owners.
- `SERVER_URL`/shared skip guard, Rust production fallback, original `SearchUtils` effect mapping, and complete 153 `134-utils.patch` remain incomplete; to avoid treating a partial diff as the complete artifact, this batch has not overwritten that patch yet. Pre-edit source state is backed up in `.trash/rs134-batch-20261029-ZP2B41bj/source/Utils.sys.mjs`; independent review requested, keep `audit_pending`.

### 2026-10-29 - 153 shared RS batch pending

- Preserve 140 master `SERVER_URL`/`LOAD_DUMPS` effects and `true=protection`, remapping to 153's server allowlist and array API; do not claim search-config goals disappeared due to legacy `SearchUtils` `ENGINES_URLS` removal, and handle separately with `142-toolkit-search`'s original todo.
- 153 JS `pollChanges()`, `pullStartupBundle()`, and `RemoteSettingsClient.sync()` already share `Utils.shouldSkipRemoteActivity`; this batch needs to verify blocking these entrypoints with the existing master while preserving the native path and existing local dump/error contracts when `false`. Rust shared service can fall back to production on invalid custom URLs, so JS guards here cannot be used to claim Rust completion; see `134-remotesettings-todo.md` for related dependencies.
- This section records user-authorized todos and does not mean source/patches have been modified or verified; keep `audit_pending`.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / Full three effects without trimming:** Current artifact actually covers two files (`Utils`, `SearchUtils`) and three effects; original "Three files" wording, full Goal, and Changelog are preserved. `SERVER_URL` returns the invalid string when custom master=`true`; `LOAD_DUMPS` returns `true` when master or fallback=`true`, with native fallthrough otherwise, rather than unconditional across all modes as in current artifact text. Preserve original unconditional effect intent and toggleable modes, disclose this difference accurately, and do not substitute native production default `true` for full Goal acceptance.
- **Source not integrated:** Both 153 `Utils.sys.mjs` and `SearchUtils.sys.mjs` match HEAD with none of the three authored hooks; full patch forward/reverse checks both return 1, so `patch_created` (meaning exists-and-applied) cannot be maintained—changed to `audit_pending`. Legacy `allowServerURLOverride`/singular `REMOTE_SETTINGS_SERVER_URL` API changed to `allowServerURL`/array; normal `RELEASE_OR_BETA` also ignores non-allowlisted invalid native overrides, so setting only the server pref cannot substitute for custom interception. fixed140 upstream still has the old API and no custom hook—do not conflate with patched working140 or claim 153 newly removed it.
- **Exact facts on Search effect / modes:** Authored `ENGINES_URLS` logic is `blocked=!master`, so `master=false` blocks prod-main/prod-preview while `master=true` still returns production URLs; the two stage URLs remain unchanged. `7eb` history's established `true=protection-on` is misaligned with this legacy implementation, which is an existing project implementation rather than a new product choice; this round neither flips the pref, fixes the code, nor permanently endorses the inconsistency as correct. In 153 the old table is gone, yet `SearchEngineSelector:45-47` still reads `search-config-v2`/`overrides-v2` via RS, 330+ does config get/local retry, and 411+ override failure can return empty. The search-config protection Goal is retained pending complete mapping and cannot be retired or augmented with a new stage-blocking policy just because the name disappeared.
- **Return / failure and scope:** `SERVER_URL` getter only returns a string without performing DNS inside the getter; original "immediate DNS failure" cannot be treated as an observed result, and consumer failure stages are unverified at runtime. `LOAD_DUMPS=true` does not guarantee every collection/attachment has packaged data or zero network; it still requires verification alongside fallback/caller contracts. All authored effects and modes are preserved; do not invent `StaticPrefList`/103 dependencies for JS-only prefs, and no new offline/security exception policy selected.
- **UNKNOWN / metadata:** Preserved full `f78d` body, `true` values, `patch_file`, `patch_created: 2026-01-18`, and original history; originally had no `security_audit`, so did not borrow sibling dates. Only changed `status`/`last_updated` and appended this section without modifying source/patch/prefs/template/siblings, building, or running runtime tests; actual profile/traffic/search usability/local dump coverage remain UNKNOWN—do not claim completely network-free status.
