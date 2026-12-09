---
number: 102
directory: browser
module: translations
status: patch_created
patch_file: 102-translations.patch
last_updated: 2026-12-08T22:20:00+08:00
patch_created: 2026-01-10
patch_updated: 2026-12-08
security_audit: 2026-01-09
---

# 102-browser-translations

## 2026-10-30 Correction: No AI / Translations downloads

- User confirmed AI is completely off; the legacy Translations pref is `browser.translations.enable=false`, and 140 Settings returns immediately when false. Previously treating continued model update downloads as a 134 blocker was an incorrect goal, and that blocker is revoked; do not implement model downloads, updates, or in-flight coordination, and do not proactively delete existing data.
- The 153 Settings path still needs to follow the existing AI shutdown handoff in this todo to prevent auto-initialization during shutdown/disabled state; this is not reopening AI work or allowing model downloads. Current deployment and runtime states are not yet verified.

## 2026-10-29 Attachment cache and in-flight data contract

- Same-family context-isolated static review and source verification: `Attachments.sys.mjs` defaults to using `record.id` as the attachment cache key; if old and new records share the same ID, `deleteDownloaded(old)` may also delete the new version's entry under the same key. Remote download's `cacheImpl.set(...)` returns without awaiting completion, so calling `download(new)` first does not prove the new attachment is persisted, nor that an older in-flight write will not overwrite the new entry.
- Skipping the entire replacement handler when master is true avoids deleting old files via that handler, but the RS record and retained attachment version may mismatch; whether this is safe to use remains UNKNOWN. Only blocking new sync entry points also does not cancel already in-flight syncs, downloads, or cache writes. Preserving native `false` behavior, data safety during toggles, and existing API contracts must be handled together rather than treating a simple call-order swap as complete.
- This item is a static conditional risk; no actual data loss was observed, and no live/runtime verification was performed. The 134 attachment master remains rolled back and status stayed `audit_pending`.

## 2026-10-29 Attachment update data protection blocker

- Confirmed that ESR 140.9 `toolkit/components/translations/actors/TranslationsParent.sys.mjs:1960-2004`, like 153, attempts `deleteDownloaded(recordBeforeUpdate)` on already-downloaded old records inside `#handleUpdatedRecords()` before calling `attachments.download(recordAfterUpdate)`; this is an inherited data-contract risk, not newly introduced in 153. If the 134 attachment master directly rejects the latter, deleting the old attachment successfully could leave only a failed download, which cannot be considered preserving local data.
- To avoid advancing with this unresolved contract, the 134 batch rolled back those master guards and kept fallback-only artifacts; temporary 153 source was subsequently restored to the exact pre-batch bytes. The master guard remains pending joint resolution between this todo and the 134 owner. This is a conditional source risk without claiming deletion occurred; the existing AI/ML pause state is unchanged.

## 2026-10-29 Shared RS attachment related todo

- `TranslationsParent.sys.mjs` model/WASM retrieval and updated-record sync listeners use RS attachments; when old attachments are already downloaded, sync can delete the old version and attempt to download the new version. The 134 attachment master guard was rolled back due to data-protection risks; if resumed in the future, this todo must verify compatibility boundaries for that failure mode, local data/cleanup, and the existing handoff.
- `getMaxSupportedVersionRecords()` explicitly passes `loadDumpIfNewer:false`; the newer-dump overwrite path of general `.get()` calls cannot be applied directly to this caller. Empty DB / dump import, sync-listener attachment delete-old-then-download, and their error contracts still need separate handling.
- 134 planned to wire master into `Utils.shouldSkipRemoteActivity`; `TranslationsParent` calls `sync()` on the WASM/model client when WASM records are empty, so that fallback sync would return early when master is true. The existing AI shutdown decision, local records/errors, in-flight syncs, and the delete-old-attachment-first data contract must be verified separately.
- This note does not restart paused AI work, change translation policy, or claim source completion; the original `audit_pending` and AI shutdown handoff remain.

## 2026-10-29 AI shutdown handoff

The user-approved AI/ML shutdown includes the independent TranslationsEngine, including manual inference; the older lazy-load-for-future-use intent below remains historical rather than an exception to this goal. Existing `102-translations-prefs.json` declares `browser.translations.enable=false`; the new AIControls policy also declares it blocked/locked. The ESR-153 Settings model-list RemoteSettings path recorded below and the original patch's integration remain this todo's responsibility. Neither the old artifact nor the new policy has been proven deployed or wire-free; status stays `audit_pending`.

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-translations-research-report.md`](../docs/report/2026-10-26-esr-153-102-translations-research-report.md)

- Patch: `102-translations.patch` (rebuilt for ESR 153 targeting `browser/components/preferences/main.js` `initTranslations()` and `browser/components/preferences/translations.js` SRD `init()`)
- Prefs: 102-translations-prefs.json (`"browser.translations.enable": false`)
- **Decision:** `patch_created`. ESR 153 removed the legacy `browser.translations.enable=false` early return in `initTranslations()`, unconditionally calling `TranslationsState.create()` when opening Settings and triggering RemoteSettings `translations-models` sync; additionally the Settings Redesign subpane (`translations.js` `init()`) calls `TranslationsParent.getSupportedLanguages()` without checking `browser.translations.enable`. The patch returns early on both entry points when `browser.translations.enable == false`, while preserving legacy button-click lazy loading when enabled.
- **2026-12-08 (Batch 2 `OPT-04`):** Extended `102-translations.patch` to guard `browser/components/preferences/translations.js` `init()` before `TranslationsParent.getSupportedLanguages()` / `loadLanguageSizes()` / `refreshDownloadedLanguages()` when `!Services.prefs.getBoolPref("browser.translations.enable", true)`.

## Changelog

### 2026-12-03 - Rebuilt 102-translations.patch for ESR 153 and restored disable gate (closed as patch_created)

- Per owner decision, rebuilt `102-translations.patch` for ESR 153 `browser/components/preferences/main.js` (at `L1366`): returns immediately when `browser.translations.enable == false`, blocking `TranslationsState.create()` and RemoteSettings `translations-models` sync; if manually enabled, retains button-click lazy loading.
- Because AI/Translations are completely off and models are not downloaded (see 2026-10-30 correction), `TranslationsParent.sys.mjs` was not modified; original files backed up in `.trash/102-translations-esr153-20261203/`.
- Verified `sha256` restoration match and passing `git apply --check`; Settings page opening and zero-RemoteSettings behavior remain to be verified by post-build live testing.

### 2026-01-17 - Module disabled via pref

- Set `browser.translations.enable = false` as default

### 2026-01-10 - Patch created

- Target: `browser/components/preferences/main.js` initTranslations()
- Strategy: lazy-load language list on user click instead of page load

### 2026-05-24 - YAML schema convergence

- Rename non-canonical field `audit_completed` → `security_audit` (canonical name per schemas/todo-frontmatter.schema.json)

### 2026-10-15 - ESR 153 non-audit inspection note

- **Observed:** Kept the latest `9c9bc63a0c4` todo body/date as the baseline record without reverting to generic `f78d`. The JSON's single `browser.translations.enable=false` matches the generated template's single identical value; this pref remains active in `TranslationsFeature` / actor registration and is neither a dead pref nor a compile-out. Preserved the original lazy-load-for-future-use decision without adding new AI control prefs on our own.
- **153 actual gap:** Fixed 140 `main.js` `initTranslations` returned early when `pref=false`; 153 removed that outer `return` and only updates `hidden`/`setting-hidden` on `legacyTranslationsVisible`. Parent read lines 951-1376 in full: General init around 806 still calls it, and 1366 unconditionally calls `TranslationsState.create`. Hiding UI does not stop this automatic data entry point; the initial file confusion was corrected and is not treated as completion evidence.
- **Data chain:** Actual `toolkit/components/translations/actors/TranslationsParent.sys.mjs` `getSupportedLanguages` (~2150) → `getNonPivotLanguagePairs` (2107) → `#getTranslationModelRecords` (2643) → `getMaxSupportedVersionRecords` (2556) → `RemoteSettings client.get(syncIfEmpty:true)`, with no master-feature gate in the chain. This represents unclosed cold-cache sync capability / the original Settings auto-list goal, not an observed HTTP or model binary download. The explicit new-pane navigation path does not eliminate the General auto-entry.
- **Status conclusion / UNKNOWN:** Fixed team and parent changed `module_disabled` → `audit_pending`; the original patch passed forward scoped HEAD index `apply-check` but was not applied, so applicability or the pref still working cannot justify claiming the auto-list path is stopped. Original goal/rules/body, `patch_created`, and `security_audit` dates were preserved, only appending this section and `last_updated`. No source/patch edits, policy/pref changes, builds, or runtime tests were run; actual profile/package/cache/network outcomes are unknown, and follow-up only addresses the original gate/lazy-load goal without expanding into full translation removal.
