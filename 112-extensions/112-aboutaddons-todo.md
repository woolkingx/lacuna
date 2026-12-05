---
number: 112
directory: extensions
module: aboutaddons
status: patch_created
patch_file: 112-aboutaddons.patch
last_updated: 2026-12-03T04:06:42+08:00
---

# 112-extensions-aboutaddons

## 2026-10-29 AI model-management handoff

`extensions.htmlaboutaddons.local_model_management=false` is declared and locked in the new hardening settings. `ModelHubProvider.refreshAddonCache()` can otherwise call `ModelHub.getOwnerIcon()` for cached models; the shared icon/network guard is in the not-yet-applied [AI hardening patch](../102-browser/102-genai-hardening.patch). This handoff does not change this todo's existing recommendation-fetch goal or claim either patch is integrated; ordinary add-ons remain in scope for preservation.

## Conclusion

- Patch: 112-aboutaddons.patch
- Prefs: 112-aboutaddons-prefs.json
- about:addons Discovery API fetches extension recommendations from Mozilla servers. Patch blocks the Discovery API endpoint to prevent background requests.

### 2026-12-02 - Decision Confirmed, Migrated to recommended-addon-list.mjs, and Added showPane

- **Owner Decision and Prefs Hardening:** After comparing with the reference project, retained `patch.extensions.htmlaboutaddons.recommendations.enabled = true` in `112-extensions/112-aboutaddons-prefs.json` and added `extensions.getAddons.showPane = false` (hiding the Recommendations tab on the left side of `about:addons`).
- **ESR 153 Patch Migration and Verification:** Upstream split the legacy `toolkit/mozapps/extensions/content/aboutaddons.js` into ES modules; searching across `toolkit/mozapps/extensions/` confirmed `toolkit/mozapps/extensions/content/components/recommended-addon-list.mjs` (L111 `_loadCards()`) is the sole caller of `DiscoveryAPI.getResults()`. Added the original async early-return guard there, rebuilt `112-aboutaddons.patch` from scoped `git diff` (`diff --check` clean), reverted the source via `git apply -R` (SHA256 `59645726f9cb81bf211ad38cb019eed46aff601a6b9e39dd1bcc5274f171ca37` matched), and passed `git apply --check` (exit 0). Original file backed up in `.trash/112-aboutaddons-esr153-20261202/`.
- **Remaining Dependencies / UNKNOWN:** Remains `audit_pending` at this checkpoint; not yet applied and `prefs-template.js` not yet generated—UI/Promise behavior, manual AMO search/install, and network behavior await subsequent integration and verification.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / Moved Target:** The artifact's sole effect is adding a custom guard before `DiscoveryAPI.getResults` in `RecommendedAddonList`'s `async _loadCards()`; it does not modify endpoints or globally disable extensions. Legacy `toolkit/mozapps/extensions/content/aboutaddons.js` no longer exists in the ESR 153 index or on disk, so both forward and reverse scoped cached `apply-check` exited with 1. `git diff = 0` on a missing file is not evidence of a clean source; read the new target file `toolkit/mozapps/extensions/content/components/recommended-addon-list.mjs:111–125` and confirmed it matches HEAD and still calls Discovery directly. Fixed 140 had the old class with this entry point but no custom guard, whereas patched working 140 had a separate guard—do not conflate them into the baseline.
- **Contract / Native Control Qualification:** Custom JSON / template line 246 is `true`; ESR 153 UI source has no reader for it. `toolkit/mozapps/extensions/content/aboutaddons-utils.mjs:840–897` shows `browser.discovery.enabled=false` only affects the client-ID preference and still permits anonymous fetches; the `extensions.htmlaboutaddons.recommendations.enabled=false` UI insertion gate in `aboutaddons.mjs` does not mean a hard guard exists in the new component. Preserve the original `async void` early-return position; `loadCardsIfNeeded`'s `cardsReady` and `recommended-section` `finally` still receive a Promise—do not change the helper to return `[]` or alter the `DiscoveryAPI` data shape.
- **Status / UNKNOWN:** Changed to `audit_pending` pending source-first migration/verification of the existing guard; do not claim the patch is applied or all HTTP traffic is observed/blocked merely because native UI is hidden. Preserved the original `f78d` body and `b807` marker-only history, and did not add `patch_created`/`security_audit` dates since none existed originally; only this section and `status`/`last_updated` were updated, with no source/patch/pref/policy edits and no build/runtime tests. Actual profile/cache/UI activation/network outcomes remain unknown; explicit user search/install and other extension network requests are outside this guard's scope.

## Changelog

### 2026-12-03 - Status Converged to patch_created (ESR 153 Porting and apply-check Confirmed)

- Confirmed that the ESR 153 patch/prefs for this module completed migration in this round and passed `git apply --check`; formally converged status from `audit_pending` to `patch_created`. Original files are backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via live tests after build.
