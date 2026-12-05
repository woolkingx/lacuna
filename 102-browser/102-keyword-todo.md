---
number: 102
directory: browser
module: keyword
status: prefs_only
patch_file: 102-keyword.patch.disabled
last_updated: 2026-10-29T00:00:00+08:00
---

# 102-browser-keyword

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-keyword-research-report.md`](../docs/report/2026-10-26-esr-153-102-keyword-research-report.md)

- Patch: inactive archive [`102-keyword.patch.disabled`](102-keyword.patch.disabled); unconditional force withdrawn by owner approval.
- Prefs: no keyword-specific additions. Existing browser-owned `browser.search.suggest.enabled=false` and private false control the SearchSuggestionController remote-fetch gate.
- ESR-153 native heuristic fallback restored; D1/D2 are removed with the force hunk, not repaired to preserve force behavior.
- **Required outcome:** no suggestion requests or connections during startup/idle, ordinary typing, alias/restriction/search modes, or private mode. Hiding suggestions is insufficient. Preserve explicit Enter/click search and URL/bookmark navigation.
- **Todo decision:** `prefs_only`; no active keyword source patch is required. The existing native suggestion prefs are the control for the SearchSuggestionController remote-fetch path.
- **Separate product acceptance:** effective-pref, build, manual-flow and network evidence remain pending. Merino/QuickSuggest, speculative connections, and the independent SearchTermsPersistence startup path remain owned by `102-urlbar`/shared-service scope; their acceptance is not silently claimed by this keyword todo.
- Execution plan: [[docs/plan/2026-10-29-esr-153-102-keyword-suggestions-control-plan.md]].

### 2026-10-29 - Historical intent and migration disposition

- Git history confirms the old artifact was introduced intentionally as **Direct search without suggestions** and replaced separate Merino/Persistence patches (`61fdffe0f1e`), then carried into the ESR-140 Lacuna release.
- Preserve that policy intent; do not treat the historical patch as accidental.
- ESR-153 migration disposition is to preserve the intent through the native suggestion gates and restore native heuristic fallback, not to repair the old force hunk's API calls.

### 2026-10-29 - Approved force withdrawal

- Archived the exact patch bytes under `.patch.disabled`, outside active patch collection.
- Removed only the matching unconditional force hunk from ESR-153 working source; the file now matches the fixed ESR-153 version.
- Required absence of suggestion connections/requests, not merely absence of displayed suggestions; runtime/network acceptance remains pending.
- Historical entries below describe pre-withdrawal artifacts and are retained as provenance.

### 2026-10-29 - Todo decision closeout

- Closed the keyword decision as `prefs_only`: retain the native heuristic fallback and existing native suggestion gates; keep the historical force artifact inactive.
- Static code evidence covers the SearchSuggestionController route: `browser.search.suggest.enabled=false` and `.private=false` are checked before remote XHR creation/sending.
- The keyword scope does not own Merino, QuickSuggest/Weather, speculative-connect, or SearchTermsPersistence startup behavior; those remain separately bounded and are not used to reopen the obsolete keyword force patch.
- Product/build/runtime/network acceptance remains a separate downstream gate and is explicitly not claimed here.

### 2026-10-29 - Parent research readback

- Completed bounded static Explore for the existing ESR-153 patch/report: D1 positional caller mismatch and D2 getter-only `heuristic` write are source-contract defects.
- Confirmed upstream ESR-153 unit expectations preserve ordinary `keyword.enabled=false` URLbar visit/no-result behavior and limit forced search to searchbar, search-mode, and restriction-token paths.
- Confirmed bookmark-keyword and engine-alias heuristic providers share the fallback priority/async result surface; muxer winner and navigation remain runtime UNKNOWN.
- Research conclusion is now bounded and evidence-complete for static Explore. Owner clarified the governing goal: block background/remote suggestions while preserving ordinary manual URLbar search semantics.
- The unconditional force hunk is therefore rejected as out of scope: it does not control suggestions and changes native keyword-disabled behavior. Keyword retains the native fallback contract; suggestions control remains a shared URLbar/RemoteSettings dependency.
- `audit_pending` remains until the shared URLbar control proof, source/patch disposition, build, runtime, and product acceptance are complete.
- No source, patch, pref, or implementation change was made.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed:** Restored the final 140 todo body (`f78d2371f0c`). Both the original and current patches force-call `_engineSearchResult`, preserving the `instance` check, `heuristic` flag, and callback early return before bypassing the original `keyword.enabled` branch. The current patch exists and is applied; source/patch byte equality, forward scoped HEAD index apply-check, edited source reverse check, and diff check pass, though this only proves artifact mechanics.
- **Confirmed incomplete API migration:** The 153 helper in `browser/components/urlbar/UrlbarProviderHeuristicFallback.sys.mjs` (~line 305) changed to accept `{ queryContext, keyword = null, heuristic = false }` and reads `queryContext.searchMode` (~line 311); the patch (~line 112) still calls `_engineSearchResult(queryContext)` with a positional object. The 140 helper's positional signature accepted this call; in 153 this caller/callee mismatch is a concrete defect rather than inherited behavior or mere runtime UNKNOWN.
- **Inferred:** Entering this force block with a plain context lacking a nested `queryContext` property causes destructuring in the callee to yield `undefined`, and reading `searchMode` will throw a `TypeError`. Existing valid-URL / search-mode / restriction early returns sit above the block, so failure cannot be inferred for all inputs. Existing calls in 153 normal fallback and mode helpers pass a wrapper object; the current patch was not migrated with the API.
- **Status conclusion:** After confirmation by the fixed team and parent, `patch_created` -> `audit_pending`. Remaining work is fixing the caller/callee parameter contract and boundedly verifying existing search behavior; this round only records the gap without modifying source/patch or choosing a search policy on the owner's behalf. Original goal, rules, and body text are retained without deriving product decisions from patch comments.
- **UNKNOWN:** Bookmark keyword vs. heuristic provider callback contention, actual result winner, and profile/package/runtime/network outcomes; this force block does not prove submission is offline, nor does it prove all other providers/suggestions are suppressed. Not configured, built, or runtime tested.
