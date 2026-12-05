---
number: 102
directory: browser
module: genai-chat
status: no_patch_needed
patch_file: none
last_updated: 2026-12-03T01:49:38+08:00
---

# 102-browser-genai-chat

## 2026-10-29 Act handoff

The approved AI/ML shutdown includes normal Chat and page-chat. `200-ui/distribution/policies.json` now declares `AIControls.Default` blocked and locked, whose ESR-153 policy maps both `browser.ml.chat.enabled` and `browser.ml.chat.page` to false. AI-owned source guards are carried by [102-genai-hardening](102-genai-hardening-todo.md), not a duplicate Chat patch. The artifact exists but is not applied; effective policy, provider/Nimbus behavior and runtime/network verification remain pending. The earlier Chat-only candidate below is historical, not a limitation of the shutdown goal.

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-genai-chat-research-report.md`](../docs/report/2026-10-26-esr-153-102-genai-chat-research-report.md)

> The Chat-only scope of this todo has been merged into the surface-by-surface audit in [`102-genai-hardening-todo.md`](./102-genai-hardening-todo.md); whether Chat is disabled still awaits verification, and this todo must not be implemented independently.

- **Original goal**: Disable GenAI Chat user entrypoints in the Lacuna ESR 140 baseline.
- **Process stage**: Part of the surface-by-surface AI/ML hardening audit; whether Chat is disabled still awaits verification.
- **Schema status**: `audit_pending`; no prefs or source patch written yet.
- **Candidate implementation**: Prefer native pref override:
  `browser.ml.chat.enabled = false`.
  There is currently no evidence requiring removal of `browser/components/genai/` source, nor authorization for a source patch.
- **Confirmed entrypoint condition**: `canShowChatEntrypoint` in `browser/components/genai/GenAI.sys.mjs:265–271` requires `browser.ml.chat.enabled` and
  `browser.ml.chat.provider != ""`; the patched ESR 140 provider default is the empty string.
- **Lacuna goal**: Keep Chat entrypoints disabled via an explicit `false` pref even if provider, Nimbus, or other runtime conditions change later.
- **Out of scope for this todo**: Link Preview (already has its own pref), Smart Window / AI Window, other `browser.ml.enable` URL-bar ML consumers, model downloads, and full removal of the GenAI architecture.

## Evidence

- Patched baseline: `firefox-esr` branch `esr140`, HEAD message `baseline: Firefox ESR 140 with Lacuna patches applied`.
- `browser/app/profile/firefox.js:2096`: `browser.ml.chat.enabled=true`.
- `browser/app/profile/firefox.js:2104`: `browser.ml.chat.provider=""`.
- `browser/components/genai/GenAI.sys.mjs:265–271`: entrypoint gate.
- Existing policy: `102-browser/102-browser-prefs.json` already disables Link Preview, but does not disable `browser.ml.chat.enabled`.

## Patch / Pref Plan

1. Owner confirms that GenAI Chat should remain unavailable, not merely provider-less.
2. Add `browser.ml.chat.enabled: false` to the owning browser preference artifact.
3. Regenerate the canonical preference template only through the project workflow.
4. Do not change upstream GenAI files or other AI feature prefs.

## Acceptance

- Readback proves the generated Lacuna preference contains `browser.ml.chat.enabled=false`.
- Patched ESR 140 source remains unchanged under `browser/components/genai/`.
- Link Preview and unrelated ML consumers remain outside this change.
- An authorized verification can show the Chat entrypoint remains unavailable; source/default evidence alone is not runtime proof.

## Changelog

### 2026-12-03 - Closed alongside 102-genai-hardening as no_patch_needed (merged into 102-genai-hardening and AIControls policy)

- Closed synchronously with `102-genai-hardening-todo.md`; Chat and Page Chat are fully covered by `102-genai-hardening.patch` (`GenAI.sys.mjs`, `AIWindow`) and `200-ui/distribution/policies.json` (`AIControls.Default=blocked/locked`), so no separate Chat patch is needed.
- Original files backed up in `.trash/102-genai-esr153-20261203/`; Chat entrypoint removal remains to be verified by post-build live tests.

### 2026-10-14 - Initial evaluation todo

- Recorded the decision scope to disable GenAI Chat through a native pref override.
- Kept the item `audit_pending` until the owner approves the pref-only implementation.
