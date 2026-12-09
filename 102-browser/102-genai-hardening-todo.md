---
number: 102
directory: browser
module: genai-hardening
status: patch_created
patch_file: 102-genai-hardening.patch
last_updated: 2026-12-08T22:40:00+08:00
patch_created: 2026-10-29
patch_updated: 2026-12-08
---

# 102-browser-genai-hardening

## 2026-10-29 Shared RS attachment follow-up

- `toolkit/components/ml/actors/MLEngineParent.sys.mjs` can fetch runtime records via RS `attachments.download()`; the 134 attachment master guard was rolled back; if re-enabled in the future, it will affect this shared acquisition path. Local/error handling and the hardening handoff above must be verified under this AI/ML owner's existing work item; this does not mean the entire AI/ML stack is disabled or accepted.
- Independent AI/ML work remains paused as before; this note does not alter policy, AI source/artifacts, or status.

## 2026-10-29 Act handoff

- Owner goal: disable AI/ML entrypoints, autonomous initialization, model/metadata acquisition and inference; ordinary browser functions remain outside the AI shutdown.
- **2026-12-08 (Batch 5 `OPT-15`):** Added `"browser.ml.chat.enabled": false` to `102-browser/102-browser-prefs.json` and moved `toolkit/components/ml/content/ModelHub.sys.mjs` (`patch.toolkit.ml.enabled`) into dedicated `142-toolkit/142-toolkit-ml.{patch,prefs.json,todo.md}` so `102-genai-hardening.patch` owns strictly the 8 `browser/components/{aiwindow,genai}/*` files under `102-browser/`.
- Plan: [AI/ML hardening Act Plan](../docs/plan/2026-10-29-esr-153-ai-ml-hardening-act-plan.md). `102-browser-prefs.json` and `200-ui/distribution/policies.json` have scoped AI controls; policy `AIControls.Default=blocked/locked` includes translations. Effective delivery and runtime are not yet verified.
- `102-genai-hardening.patch` targets the 8 `browser/components/{aiwindow,genai}/*` files (with `ModelHub.sys.mjs` split to `142-toolkit/142-toolkit-ml.patch`). Patch controls: `patch.browser.genai-hardening.enabled` (in `102-browser-prefs.json`) and `patch.toolkit.ml.enabled` (in `142-toolkit-ml-prefs.json`), true/missing enables protection.
- Shared owners: [translations](102-translations-todo.md), [PDF AI](../142-toolkit/142-pdfjs-todo.md), [RemoteSettings](../134-services/134-remotesettings-todo.md), [model management](../112-extensions/112-aboutaddons-todo.md). Handoffs do not claim their patches are integrated. Existing profile and in-flight behavior, generated template, build and network acceptance remain open.

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-genai-hardening-research-report.md`](../docs/report/2026-10-26-esr-153-102-genai-hardening-research-report.md)

- **Decision goal**: Adopt Mullvad/Tor-style AI/ML hardening; disable and, where necessary, lock high-privilege AI/ML entrypoints and autonomous behavior.
- **Source boundary**: Retain upstream AI/ML source for now without source removal; achieve the goal first through minimal control surfaces such as prefs, locks, and Remote Settings / model gates.
- **Verification approach**: Do not assume all AI features are a single feature; Chat, Link Preview, Smart Window, AI controls, model / Remote Settings, and other ML surfaces must be verified one by one before deciding their respective prefs, locks, or source actions.
- **Process stage**: Preparing for audit / surface-by-surface verification; surface audits are not yet complete, and implementation is not yet authorized.
- **Schema status**: `audit_pending`, indicating the audit is incomplete and details/implementation decisions are not yet finalized; not `superseded` and not complete.
- **Current state**: Strategic direction is set; surface-by-surface evidence and implementation decisions are pending.
- **Product principle**: AI carries a large content, model, remote-service, and privilege surface; "source exists" does not mean "feature should be kept", and "pref disabled" does not prove zero background runtime behavior.

## Next steps

1. **Build surface inventory**: List each AI/ML surface's source path, pref owner, entrypoint, and provider/model/Remote Settings dependencies from the patched ESR 140 baseline.
2. **Audit AI Chat first**: Confirm all entrypoint conditions, provider gates, related controls, and potential background/model paths; output `Observed / Inferred / UNKNOWN` without modifying files.
3. **Audit Link Preview, Smart Window / AI Window, AI controls, model / Remote Settings, and other ML surfaces in order**: Handle one item at a time using the same evidence format.
4. **Compare against reference projects surface by surface**: Only compare profile prefs, locks, source gates, and model/remote handling for that surface; do not treat reference project policies as Lacuna decisions directly.
5. **Form a per-surface decision table**: Propose `false`, `locked`, allowlist gate, source patch, or exclusion for each item, recording side effects and verification methods.
6. **After all surface audits are complete**, propose the implementation scope; do not modify prefs, patches, or source without owner confirmation.

**Current next work item:** `AI Chat` audit. The deliverable is a single feature evaluation containing patched ESR 140 evidence, reference project comparison, `UNKNOWN` items, and candidate actions—not direct coding.

## Scope to verify one by one

| Surface | Current question | Status |
| --- | --- | --- |
| AI Chat | Whether entrypoints, provider paths, and related controls are disabled | pending verification |
| Link Preview | Whether preview, AI key points, opt-in, and model paths are disabled | pending verification |
| Smart Window / AI Window | Whether entrypoints, prefs, locks, or rollout paths exist | pending verification |
| AI controls | Whether `browser.ai.control.*` needs blocked/locked and how it relates to consumers | pending verification |
| Model / Remote Settings | Whether model downloads, AI collection sync, and background refreshes are blocked | pending verification |
| Other ML surfaces | Whether Smart Tab Groups, PDF ML, QuickSuggest, Semantic History, ML extension API, etc. are in scope | pending scope/evidence |

## Reference direction

- Mullvad / Tor: profile-level false/blocked/locked covering multiple ML surfaces.
- LibreWolf: layered pref/lock/source gates, removing the OpenAI backend while retaining selected local model paths.
- Konform: disables Chat/Link Preview while retaining some local ML/model management.
- arkenfox / Camoufox: lack sufficient AI-specific policy evidence and are not used as primary strategy references.

Reference projects serve as comparative evidence, not automatic authorization for Lacuna; each surface must still be grounded in the Lacuna handbook, patched ESR 140 source, and actual pref/caller evidence.

## Evidence and decision gates

1. List source paths, prefs, entrypoint conditions, and background triggers from patched ESR 140 for each surface.
2. Record source, effective pref, runtime, rollout, and remote status separately using `Observed / Inferred / UNKNOWN`.
3. Decide whether each surface uses `false`, `locked`, an allowlist gate, a source patch, or explicit exclusion.
4. Do not mark a surface disabled or modify implementation until its evidence is complete.
5. All implementations require separate owner approval, readback, and authorized verification.

## Acceptance

- Every in-scope AI/ML surface has an independent evidence entry and decision status.
- Upstream AI/ML source is not deleted unless separately authorized by a subsequent independent decision.
- No single pref (`browser.ml.enable`, `browser.ml.chat.enabled`, or `browser.ai.control.default`) is claimed as a global AI kill switch unless source evidence proves its scope.
- Final disablement results verify both that pref/lock/source actions were applied and that runtime entrypoints/background behavior meet requirements.

## Changelog

### 2026-12-03 - Closed as patch_created (confirmed 9-file ESR 153 patch, prefs, and AIControls policy in place)

- Confirmed `102-genai-hardening.patch` (9 files including AIWindow, GenAI, LinkPreview, and `ModelHub.sys.mjs`) passes `git apply --check`, paired with `102-browser-prefs.json` (`patch.browser.genai-hardening.enabled: true`, `patch.toolkit.ml.enabled: true`) and `200-ui/distribution/policies.json` (`AIControls.Default=blocked/locked` and full ML locked-false prefs), thoroughly covering deep ESR 153 AI/ML bindings and closing synchronously with `102-genai-chat-todo.md`.
- Shared RS attachment path in `MLEngineParent.sys.mjs` remains to be checked in the `134-remotesettings` audit; PDF AI details are tracked in `142-pdfjs-todo.md`; actual zero model downloads and UI blocking remain to be verified by post-build live tests.
- Original files backed up in `.trash/102-genai-esr153-20261203/`.

### 2026-12-03 - ESR 153.8 Prefs Gap Todo (AI Controls & Chat UI)

- **Observed gap:** `browser.ai.control.default` (default `"available"`) and its 6 sub-items (`translations`, `pdfjsAltText`, `smartTabGroups`, `linkPreviewKeyPoints`, `sidebarChatbot`, `smartWindow`, default `"default"`) at `modules/libpref/init/all.js:3635-3641` were not yet written to `prefs-template.js` (previously controlled only via `AIControls.Default=blocked/locked` in `policies.json`).
- **Observed extra ML UI prefs:** `browser.ml.chat.{menu,page,page.footerBadge,page.menuBadge,shortcuts.smartwindow}` and `browser.tabs.groups.smart.searchTopicEnabled` (default `true`) were also not written to `prefs-template.js`.
- **Resolved:** Added `browser.ai.control.{default,linkPreviewKeyPoints,pdfjsAltText,sidebarChatbot,smartTabGroups,smartWindow,translations} = "blocked"`, `browser.ml.chat.{menu,page,page.footerBadge,page.menuBadge,shortcuts.smartwindow} = false`, and `browser.tabs.groups.smart.searchTopicEnabled = false` to `102-browser-prefs.json`.

### 2026-10-14 - Established Mullvad-style hardening goal

- Superseded the Chat-only evaluation as the active scope.
- Recorded the goal to close and, where necessary, lock high-privilege AI/ML surfaces while retaining upstream source.
- Deferred all per-surface implementation until evidence is checked one by one.
