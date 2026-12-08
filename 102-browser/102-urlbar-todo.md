---
number: 102
directory: browser
module: urlbar
status: prefs_only
last_updated: 2026-12-08T12:20:00+08:00
security_audit: 2026-01-03
---

# 102-browser-urlbar

Research provenance: [`2026-10-26-esr-153-102-urlbar-research-report.md`](../docs/report/2026-10-26-esr-153-102-urlbar-research-report.md)

## Conclusion

- Patch: none. Following the 140 decision, no URLbar source patch is added; the early-return and isolated `syncIfEmpty` modification candidates from this round are withdrawn.
- Prefs: existing artifacts provide controls for search suggestions, QuickSuggest, Merino general endpoint, Weather/Geo feature paths, and speculative connections.
- Static Explore: complete route map disproves the old claim that all URLbar traffic exits through Merino.
- Independent route: idle `UrlbarSearchTermsPersistence.init()` creates `RemoteSettings("urlbar-persisted-search-terms")` and calls `.get()` without a `showSearchTerms.enabled` gate.
- Weather report has an explicit endpoint override; hourly forecast has a separate direct-fetch capability, although no production URLbar caller was found in the bounded inventory.
- Decision: `no_patch_needed`. The 153 research/disposition decision for this todo is closed; no dedicated prefs are added. Effective profile, build, runtime, and wire checks belong to downstream product acceptance and do not block this research decision.
- Cross-todo check found no completed precedent: `134-services/134-remotesettings` and `134-services/134-utils` both document that their RemoteSettings patch artifacts are not integrated into ESR-153 source; `102-translations` likewise retains `syncIfEmpty`/runtime UNKNOWN.
- Owner routing: RemoteSettings continues under the existing `134-services` ownership split; ESR-153 migration and `get`/`timer`/`push` coverage for the URLbar collection are recorded in [`134-services/134-remotesettings-todo.md`](../134-services/134-remotesettings-todo.md). Controls are not duplicated in URLbar; 134 migration progress and this todo's decision closure remain separate.

## Note

Initial audit (2026-01-03) incorrectly assumed native prefs sufficient while missing UrlbarSearchTermsPersistence RemoteSettings dependency. The later “Merino single network exit” rationale is withdrawn by the 2026-10-29 bounded Explore evidence. Disposition continues the 140 decision: no new URLbar patch or dedicated prefs, and shared RS is owned by `134-services`.

### 2026-10-29 - 134 shared gate related todo

- `SuggestBackendRust.sys.mjs` checks `Utils.shouldSkipRemoteActivity` before creating the shared Rust RS service; if 134 wires the existing RS master into this native gate, it will affect this URLbar Rust Suggest initialization path. True/false/missing return contracts must be verified jointly in `134-remotesettings-todo.md` against this item's original behavior; JS-layer guards cannot be extrapolated as controlling all Rust clients.
- `UrlbarProviderQuickSuggest.sys.mjs` interest ranking calls `ContentRelevancyManager.score()` when a suggestion has categories; background interest-data population for that shared toolkit service can occur via Rust RemoteSettings sync/attachment. This relation is tracked alongside `134-remotesettings-todo.md`, without treating the entire toolkit service's functionality as URLbar-specific or revoking this item's `no_patch_needed` decision.
- `UrlbarSearchTermsPersistence`'s `.get()` does not pass `loadDumpIfNewer`; 134's `LOAD_DUMPS` guard can prevent the native getter from importing and replacing that local RS collection when a packaged dump is newer. This is a conditional data contract to verify alongside local records and manual search, not evidence that general user data has been cleared.
- Maintain the current `no_patch_needed` research decision without adding a URLbar patch or claiming acceptance complete. Manual search/navigation and general web downloads keep existing boundaries; related shared implementations remain pending dependencies until completed.

### 2026-10-29 - Decision closure

The Conclusion above is the current decision. The `audit_pending` descriptions below are preserved as historical observations and no longer represent this todo's current status; the two mistakenly created URLbar plans have been withdrawn and will not be executed.

### 2026-10-15 - ESR 153 non-audit inspection note (historical)

- **Observed / Historical qualification:** Preserved `f78d` original text and `security_audit` date; the old "all exits via Merino" claim is not a currently supportable full-exit conclusion. 153 BrowserGlue (~1076) dispatches `browser-idle-startup`, and `BrowserComponents.manifest:133` registers `UrlbarSearchTermsPersistence.init`; fixed 140 has the same registration. Actual `browser/components/urlbar/UrlbarSearchTermsPersistence.sys.mjs:68-100` creates an independent RemoteSettings client at line 78 and calls `get` at line 83 without a `showSearchTerms.enabled` initialization gate. `services/settings/RemoteSettingsClient.sys.mjs:445-454` `get` defaults to `syncIfEmpty=true`; dumps/caches may avoid actual HTTP, so cold-cache transmission is not claimed as inevitable. This is an inherited gap, not a new RS introduction in 153.
- **Existing prefs remain effective:** The generic Merino empty-string endpoint in JSON/template blocks default Merino calls; `showSearchTerms=false` still controls feature/UI, though it does not prevent the `init` above, and is not a dead key. QuickSuggest masters/`all`/`sponsored`/`dataCollection` and search suggestions are set to `false`. `GeolocationUtils` still uses Merino; this does not expand to explicit user-submitted searches or reworking all providers.
- **Weather correction:** 153 has independent `report`/`hourly` endpoint capabilities, but the existence of an endpoint does not prove activation. Desktop `firefox.js:469` sets `weather.featureGate=false`; `UrlbarPrefs`'s `true` factory fallback is not the desktop default. `SuggestFeature.update` still requires the QuickSuggest master and other Weather enablement, while project `all`/`sponsored` etc. are `false`; no Weather bypass was proven. Original default-off qualification is preserved, without claiming every Merino call is constrained by the generic endpoint.
- **Shared RS controls checked:** `134-services/134-remotesettings-prefs.json` and template already set `services.settings.server=https://%.invalid` and must not be overlooked when changing status. However, 153 `services/settings/Utils.sys.mjs:52-90` ignores non-allowlisted overrides for `RELEASE_OR_BETA`, barring testing/devtools exceptions. Observed `milestone=153.4.0` and `init.configure` macro derivation indicate normal release paths are inferred not to adopt this invalid override (not judged solely by branding/official or update-channel). `Utils`/`Attachments` currently match HEAD; `Utils` lacks the `patch.services.settings.enabled` guard, and related dependencies from the original `134-services/134-utils.patch` are unimplemented; distribution policy also lacks `DisableRemoteSettingsAndAcceptSecurityConsequences`. No new global disable decision is made on behalf of the owner.
- **Conclusion / UNKNOWN:** Fixed team and parent changed `no_patch_needed` → `audit_pending` after checking shared controls: original all-network completion evidence is not closed and requires integration/acceptance by the existing RS control owner rather than inventing new URLbar patch scope. Only that day's note and `status`/`last_updated` were appended, preserving the original body and `security_audit`; no source/patch/pref/policy edits, builds, or runtime tests were performed. Actual package macros, environment exceptions, profiles, caches/dumps, and network traffic remain unknown, and conditional source capabilities are not written as already downloaded or transmitted.

### 2026-12-08 - Disabled `quicksuggest.rustEnabled` cleanly via native pref

- Added `"browser.urlbar.quicksuggest.rustEnabled": false` to `102-urlbar-merino-prefs.json` (previously left `true` by upstream `firefox.js:569`).
- Preserved `no_patch_needed` scope for URLbar: `SuggestBackendRust` already honors native `quicksuggest.rustEnabled` and `Utils.shouldSkipRemoteActivity` (`patch.services.settings.enabled`).

### 2026-12-03 - ESR 153.8 new Urlbar Suggestions prefs todo

- **Observed gap:** `140.9 → 153.8.0esr` comparison found the following URLbar suggestion prefs default to `true` and were not yet included in `prefs-template.js`:
  - `browser.urlbar.suggest.importantDates`
  - `browser.urlbar.suggest.wikipedia`
  - `browser.urlbar.suggest.yelpRealtime`
  - `browser.urlbar.allowSearchSuggestionsForSimpleOrigins`
- **Resolved:** Set the 4 new suggestion prefs above to `false` in `102-urlbar-merino-prefs.json`, converging to `prefs_only`.
