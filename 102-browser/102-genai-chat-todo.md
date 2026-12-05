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

> 本 todo 的 Chat-only scope 已併入 [`102-genai-hardening-todo.md`](./102-genai-hardening-todo.md) 的逐項 audit；Chat 是否關閉仍待完成驗證，不得單獨實作本 todo。

- **原目標**：關閉 Lacuna ESR 140 baseline 的 GenAI Chat 使用者入口。
- **流程階段**：隸屬 AI／ML hardening 的逐項 audit；Chat 是否關閉仍待完成驗證。
- **schema 狀態**：`audit_pending`；尚未寫入 prefs 或 source patch。
- **候選實作**：優先使用 native pref override：
  `browser.ml.chat.enabled = false`。
  目前沒有證據需要刪除 `browser/components/genai/` source，也沒有授權做 source patch。
- **已確認的入口條件**：`browser/components/genai/GenAI.sys.mjs:265–271` 的
  `canShowChatEntrypoint` 要求 `browser.ml.chat.enabled` 且
  `browser.ml.chat.provider != ""`；patched ESR 140 的 provider default 為空字串。
- **Lacuna 目標**：即使 provider、Nimbus 或其他 runtime 條件日後變更，Chat entrypoints 仍由明確的 false pref 關閉。
- **不在本 todo 範圍**：Link Preview（已有獨立 pref）、Smart Window／AI Window、其他 `browser.ml.enable` URL-bar ML consumers、模型下載與整體 GenAI 架構刪除。

## Evidence

- Patched baseline：`firefox-esr` branch `esr140`，HEAD message `baseline: Firefox ESR 140 with Lacuna patches applied`。
- `browser/app/profile/firefox.js:2096`：`browser.ml.chat.enabled=true`。
- `browser/app/profile/firefox.js:2104`：`browser.ml.chat.provider=""`。
- `browser/components/genai/GenAI.sys.mjs:265–271`：entrypoint gate。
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

### 2026-12-03 - 配對結案為 no_patch_needed（併入 102-genai-hardening 與 AIControls policy）

- 與 `102-genai-hardening-todo.md` 同步結案；Chat 與 Page Chat 已由 `102-genai-hardening.patch`（`GenAI.sys.mjs`、`AIWindow`）與 `200-ui/distribution/policies.json`（`AIControls.Default=blocked/locked`）完整覆蓋，不需獨立 Chat patch。
- 原檔備份於 `.trash/102-genai-esr153-20261203/`；Chat 入口移除留待 build 後 live test 驗證。

### 2026-10-14 - Initial evaluation todo

- Recorded the decision scope to disable GenAI Chat through a native pref override.
- Kept the item `audit_pending` until the owner approves the pref-only implementation.
