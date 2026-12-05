---
number: 102
directory: browser
module: urlbar-formfill
status: patch_created
patch_file: 102-browser-urlbar-formfill.patch
last_updated: 2026-10-29T00:00:00+08:00
patch_created: 2026-03-12
---

# 102-browser-urlbar-formfill

## Conclusion

- Patch: 102-browser-urlbar-formfill.patch
- Prefs: none (uses existing `browser.formfill.enable`)
- URL bar's `addToFormHistory()` ignores `browser.formfill.enable`, saving search history even when user disables form fill. Patch adds `!lazy.FormHistory.enabled` guard to the existing early-return condition. One-line fix for a Firefox consistency bug.

## Patch Details

Research report: [`2026-10-29-esr-153-102-browser-urlbar-formfill-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-urlbar-formfill-research-report.md)

- File: `browser/components/urlbar/UrlbarUtils.sys.mjs`
- Method: `addToFormHistory()` (~line 1157)
- Change: add `!lazy.FormHistory.enabled ||` to existing condition block
- `FormHistory` already imported as lazy module (line 21)

## Changelog

### 2026-03-12 - Initial patch creation

- One-line addition, applies cleanly
- No custom pref needed; respects existing `browser.formfill.enable`

### 2026-10-29 - Parent research integration

- Parent integrated three read-only reviews into [`2026-10-29-esr-153-102-browser-urlbar-formfill-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-urlbar-formfill-research-report.md).
- Retained `patch_created` and the one-line `!lazy.FormHistory.enabled` guard.
- Bounded the claim: it avoids a disabled-mode rejected `bump` attempt; source evidence does not prove prior durable persistence.
- Preserved private, empty, maximum-length, enabled, removal, Promise, and manual URLbar contracts.
- Build, profile, runtime, and database outcome remain UNKNOWN; no additional pref or source change was made.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed:** Restored the final 140 original text (`f78d2371f0c`); both the original patch and the 153 patch add `!lazy.FormHistory.enabled` in `UrlbarUtils.addToFormHistory()`. The current code diff is a single-line guard; source and patch are byte-identical, and forward scoped HEAD index apply-check, edited source reverse check, and diff check pass; the patch is applied.
- **Factual supplement:** In both 140 and 153, `FormHistory.enabled` reads the existing `browser.formfill.enable`; `FormHistory.update` already rejects non-`remove` operations when disabled. Thus, the original "saving search history" phrasing is not proven persistence; this guard avoids issuing a `bump` that would be rejected rather than proving prior disk writes in this round. Original historical wording is retained without rewriting the goal.
- **Contract:** `addToFormHistory` is non-async, but the early return directly returns `Promise.resolve()`, and the enabled path returns the update Promise; `private`/`empty`/`maxlength` guards and paths allowing `remove` are preserved. Switching `fieldname` to `DEFAULT_FORM_HISTORY_PARAM` in 153 is an upstream change, not an additional reduction introduced by this patch.
- **Status conclusion / UNKNOWN:** Retained `patch_created` after proper verification by the fixed team and parent; an earlier main delivery to the wrong todo was rejected and corrected, and is not used as evidence here. Actual caller/profile/runtime outcomes are unverified; no build or runtime tests were run in this round, and no pref or source changes are added. Original goal, rules, body text, and `patch_created` date are retained; only `last_updated` was updated and this section appended.
