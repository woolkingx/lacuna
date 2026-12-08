---
number: 102
directory: browser
module: actors
status: patch_created
patch_file: 102-actors.patch
last_updated: 2026-12-07T20:45:00+08:00
patch_created: 2026-12-07
security_audit: 2026-01-03
---

# 102-browser-actors

## Conclusion

- Research report: [`2026-10-29-esr-153-102-actors-research-report.md`](../docs/report/2026-10-29-esr-153-102-actors-research-report.md)
- Patch: 102-actors.patch
- Prefs: patch.browser.actors.favicon_scheme_guard.enabled (default true)
- Browser actors retain no autonomous network activity; `102-actors.patch` adds a Places favicon scheme guard in `LinkHandlerParent.sys.mjs` so non-`http`/`https`/`file`/`about` pages keep tab icons without `NS_ERROR_ILLEGAL_VALUE`.

## Changelog

### 2026-12-07 - Added LinkHandlerParent favicon Places-scheme guard (102-actors.patch)

- Added `102-actors.patch` (`browser/actors/LinkHandlerParent.sys.mjs`) and `102-actors-prefs.json` (`patch.browser.actors.favicon_scheme_guard.enabled = true`).
- Matches `nsFaviconService::canStoreIconForPage` (`http`, `https`, `file`, `about`) inside `setIconFromLink` before calling `setFaviconForPage`, suppressing `NS_ERROR_ILLEGAL_VALUE` on `moz-extension://`/`data:`/`view-source:`/`blob:` pages while preserving `gBrowser.setIcon()`.

### 2026-10-29 - Fixed-team research integration

- Parent integrated the history/solution, ESR 140→153 difference, and DAG/security evidence into [`2026-10-29-esr-153-102-actors-research-report.md`](../docs/report/2026-10-29-esr-153-102-actors-research-report.md).
- Retained `no_patch_needed`: no autonomous startup/timer network trigger was established for the bounded actors scope.
- Preserved the distinction between message-driven ContentSearch/AboutProtections network capability, privileged HTTPS cache mediation, and PageInfoPreview local image resizing.
- Kept runtime caller reachability, restored-page behavior, AI network, child-side validation, and cache-port failure behavior as UNKNOWN; no product PASS is claimed.

### 2026-10-15 - ESR 153 Non-Audit Check Notes

- **Observed:** Checked `browser/actors` and `DesktopActorRegistry.sys.mjs` changes from pinned 140→153: 56 actor files and 49 changed paths currently exist; Pocket actors were removed, and the new PageInfoPreview actor only resizes an already-selected loaded image upon Page Info messages. No new actor autonomous startup request/timer patch requirement was established in this review slice.
- **Observed:** Existing AboutProtections/ContentSearch fetches reside on page/message paths; the original conclusion must not be read as actors being completely incapable of triggering network activity. The new MozCachedOHTTP parent try/read/write handles cache/stream copying; `NetUtil.asyncCopy` itself is not a request. Registry guards and false defaults for SmartWindow/notes/PageAssist actors, plus the privileged `about:keyboard` context for CustomKeys, were also verified.
- **UNKNOWN:** Whether entrypoints such as restored pages reach existing services without new user interaction, runtime/profile behavior, and AI internal networking were not exhaustively accepted. This round is not a full AI/browser network audit, nor does failing to find literal fetches prove zero network activity; no build/runtime test was run.
- **Status conclusion:** After bounded migration review by the fixed three-member team and parent, `no_patch_needed` is retained, with no evidence established for adding a new source patch; original goal/rules/body and `security_audit` date remain unchanged, with only `last_updated` updated and this section appended. Any actual new callers or autonomous behavior surfaced later must still be recorded, without treating UNKNOWN as PASS.
