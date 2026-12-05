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

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**已恢復最後 140 todo 本文（f78d2371f0c）。原／現 patch 都強制呼叫 _engineSearchResult，保留 instance 檢查、heuristic 標記及 callback early return，再繞過原 keyword.enabled 分支。現 patch 存在且已套用；source／patch byte equality、forward scoped HEAD index apply-check、edited source reverse check 與 diff check 通過，但只證明 artifact mechanics。
- **確定未完成的 API migration：**`browser/components/urlbar/UrlbarProviderHeuristicFallback.sys.mjs` 的 153 helper 在約305行改收 `{ queryContext, keyword = null, heuristic = false }`，約311行讀取 queryContext.searchMode；patch 約112行仍以 _engineSearchResult(queryContext) 傳 positional object。140 helper 的 positional signature 原可接受該呼叫；153 這個 call／callee 不符，不是 inherited 行為或單純 runtime UNKNOWN。
- **Inferred：**進入該 force block 且傳入一般沒有 nested queryContext 欄位的 context 時，callee 中解構得到 undefined，讀取 searchMode 將造成 TypeError。現存 valid-URL／search-mode／restriction early return 在 block 上方，不能推論所有輸入都失敗。153 normal fallback 與 mode helper 的既有 call 使用包裝物件；目前 patch 沒有隨 API 遷移。
- **狀態結論：**固定 team 與 parent 確認後 `patch_created` → `audit_pending`。剩餘工作是修復 caller／callee 參數契約並有界核對既有搜尋行為；本輪只記錄缺口，不修改 source／patch、不替 owner 選擇搜尋策略。原 goal／rules／本文保留，不從 patch 註解另立產品決策。
- **UNKNOWN：**bookmark keyword 與 heuristic provider callback 競合、實際結果 winner、profile／package／runtime／network outcome；此 force block 不證明 submission 離線，也不證明其他 providers／suggestions 全部被抑制。未 configure／build／runtime test。
