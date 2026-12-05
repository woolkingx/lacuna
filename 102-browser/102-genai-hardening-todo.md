---
number: 102
directory: browser
module: genai-hardening
status: patch_created
patch_file: 102-genai-hardening.patch
last_updated: 2026-12-03T20:22:00+08:00
patch_created: 2026-10-29
---

# 102-browser-genai-hardening

## 2026-10-29 Shared RS attachment 關聯待辦

- `toolkit/components/ml/actors/MLEngineParent.sys.mjs` 可透過 RS `attachments.download()` 取得 runtime record；134 attachment master guard 已回退；若將來重啟會影響此 shared acquisition。需在本 AI/ML owner 的既有 work item 核對 local／error 與前述 hardening handoff；不得因此認定整個 AI/ML 已停用或已驗收。
- AI/ML 獨立工作仍按既有暫停狀態處理；本 note 不改 policy、AI source／artifact 或狀態。

## 2026-10-29 Act handoff

- Owner goal: disable AI/ML entrypoints, autonomous initialization, model/metadata acquisition and inference; ordinary browser functions remain outside the AI shutdown.
- Plan: [AI/ML hardening Act Plan](../docs/plan/2026-10-29-esr-153-ai-ml-hardening-act-plan.md). `102-browser-prefs.json` and `200-ui/distribution/policies.json` have scoped AI controls; policy `AIControls.Default=blocked/locked` includes translations. Effective delivery and runtime are not yet verified.
- `102-genai-hardening.patch` was generated from the actual nine-file ESR-153 source diff; source was then restored byte-for-byte to pre-edit backups and the artifact passed forward applicability. It is **not applied**; `audit_pending` remains until review/integration. Patch controls: `patch.browser.genai-hardening.enabled` and `patch.toolkit.ml.enabled`, true/missing enables protection.
- Shared owners: [translations](102-translations-todo.md), [PDF AI](../142-toolkit/142-pdfjs-todo.md), [RemoteSettings](../134-services/134-remotesettings-todo.md), [model management](../112-extensions/112-aboutaddons-todo.md). Handoffs do not claim their patches are integrated. Existing profile and in-flight behavior, generated template, build and network acceptance remain open.

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-genai-hardening-research-report.md`](../docs/report/2026-10-26-esr-153-102-genai-hardening-research-report.md)

- **決策目標**：採用 Mullvad／Tor 類型的 AI／ML hardening；關閉並視需要鎖定高權限 AI／ML 入口與自動行為。
- **source 邊界**：先保留 upstream AI／ML source，不做 source removal；先以 pref、lock、Remote Settings／model gate 等最小控制面達成目標。
- **驗證方式**：不一次假設整體 AI 等同一個功能；Chat、Link Preview、Smart Window、AI controls、model／Remote Settings、其他 ML surface 必須逐項確認後，才決定各自的 pref、lock 或 source action。
- **流程階段**：Audit／逐項驗證準備中；尚未完成各 surface audit，也尚未授權 implementation。
- **schema 狀態**：`audit_pending`，表示 audit 尚未完成、細節與 implementation decision 尚未落定；不是 `superseded`，也不是已完成。
- **目前狀態**：策略方向已定，逐項 evidence 與 implementation decision 待完成。
- **產品原則**：AI 具有較大的內容、模型、遠端服務與權限面；「source 存在」不等於「功能應保留」，「pref 關閉」也不等於已證明 runtime 無背景行為。

## Next steps

1. **建立 surface inventory**：從 patched ESR 140 baseline 列出每個 AI／ML surface 的 source path、pref owner、entrypoint、provider／model／Remote Settings 依賴。
2. **先 audit AI Chat**：確認所有入口條件、provider gate、相關 controls 與可能的 background/model path；輸出 `Observed / Inferred / UNKNOWN`，不修改檔案。
3. **依序 audit Link Preview、Smart Window／AI Window、AI controls、model／Remote Settings、其他 ML surface**：每次只處理一項，沿用同一 evidence 格式。
4. **逐項對照參考專案**：只比較該 surface 的 profile pref、lock、source gate 與模型／遠端處理方式，不把參考專案策略直接當成 Lacuna 決策。
5. **形成 per-surface decision table**：對每項提出 `false`、`locked`、allowlist gate、source patch 或排除，並記錄副作用與驗證方式。
6. **全部 surface audit 完成後**，再提出 implementation scope；未經 owner 確認，不修改 prefs、patch 或 source。

**目前下一個工作項目：** `AI Chat` audit。交付物是單一 feature evaluation，內容包括 patched ESR 140 evidence、參考專案對照、UNKNOWN 與候選 action；不是直接 coding。

## Scope to verify one by one

| Surface | Current question | Status |
| --- | --- | --- |
| AI Chat | 是否關閉 entrypoints、provider path 與相關 controls | pending verification |
| Link Preview | 是否關閉 preview、AI key points、opt-in 與 model path | pending verification |
| Smart Window／AI Window | 是否存在入口、pref、lock 或 rollout path | pending verification |
| AI controls | `browser.ai.control.*` 是否需 blocked／locked，與各 consumer 的關係 | pending verification |
| Model／Remote Settings | 是否阻止 model download、AI collection sync、background refresh | pending verification |
| Other ML surfaces | Smart Tab Groups、PDF ML、QuickSuggest、Semantic History、ML extension API 等是否納入 | pending scope/evidence |

## Reference direction

- Mullvad／Tor：profile-level false／blocked／locked，並涵蓋多個 ML surface。
- LibreWolf：pref／lock／source gate 分層，移除 OpenAI backend 並保留選定 local model path。
- Konform：關閉 Chat／Link Preview，但保留部分 local ML/model management。
- arkenfox／Camoufox：未提供足夠 AI-specific policy evidence，不作主要策略依據。

參考專案是比較 evidence，不是 Lacuna 的自動授權；每個 surface 仍需回到 Lacuna handbook、patched ESR 140 source 與實際 pref／caller evidence。

## Evidence and decision gates

1. 對每個 surface 列出 patched ESR 140 的 source path、pref、入口條件與 background trigger。
2. 以 `Observed / Inferred / UNKNOWN` 分開記錄 source、effective pref、runtime、rollout 與遠端狀態。
3. 決定該 surface 是 `false`、`locked`、allowlist gate、source patch，或明確排除。
4. 未完成該 surface 的 evidence 前，不把它標成已關閉，也不修改 implementation。
5. 所有 implementation 需另經 owner approval、readback 與授權 verification。

## Acceptance

- 每個納入範圍的 AI／ML surface 都有獨立 evidence entry 與決策狀態。
- 不刪除 upstream AI／ML source，除非後續另有明確授權與獨立決策。
- 不把 `browser.ml.enable`、`browser.ml.chat.enabled` 或 `browser.ai.control.default` 任一單一 pref 宣稱為全域 AI kill switch，除非 source evidence 證明其作用範圍。
- 最終關閉結果需分別驗證 pref／lock／source action 是否執行，以及 runtime 入口／背景行為是否達標。

## Changelog

### 2026-12-03 - 結案為 patch_created（確認 9 檔 ESR 153 patch、prefs 與 AIControls policy 就位）

- 確認 `102-genai-hardening.patch`（9 檔含 AIWindow、GenAI、LinkPreview 與 `ModelHub.sys.mjs`）通過 `git apply --check`，搭配 `102-browser-prefs.json`（`patch.browser.genai-hardening.enabled: true`、`patch.toolkit.ml.enabled: true`）與 `200-ui/distribution/policies.json`（`AIControls.Default=blocked/locked` 與全套 ML locked false prefs），全面覆蓋 ESR 153 深層 AI／ML 綁定並與 `102-genai-chat-todo.md` 同步結案。
- `MLEngineParent.sys.mjs` 共用 RS attachment 路徑留待 `134-remotesettings` 審計核對；PDF AI 細節由 `142-pdfjs-todo.md` 追蹤；實際零模型下載與 UI 封鎖留待 build 後 live test 驗證。
- 原檔備份於 `.trash/102-genai-esr153-20261203/`。

### 2026-12-03 - ESR 153.8 Prefs 缺口待辦（AI Controls & Chat UI）

- **Observed 缺口：**`modules/libpref/init/all.js:3635-3641` 的 `browser.ai.control.default`（預設 `"available"`）及 6 個子項（`translations`、`pdfjsAltText`、`smartTabGroups`、`linkPreviewKeyPoints`、`sidebarChatbot`、`smartWindow`，預設 `"default"`）尚未寫入 `prefs-template.js`（目前僅透過 `policies.json` 的 `AIControls.Default=blocked/locked` 控管）。
- **Observed 額外 ML UI prefs：**`browser.ml.chat.{menu,page,page.footerBadge,page.menuBadge,shortcuts.smartwindow}` 及 `browser.tabs.groups.smart.searchTopicEnabled`（預設 `true`）亦未寫入 `prefs-template.js`。
- **Resolved：**已於 `102-browser-prefs.json` 補齊 `browser.ai.control.{default,linkPreviewKeyPoints,pdfjsAltText,sidebarChatbot,smartTabGroups,smartWindow,translations} = "blocked"`、`browser.ml.chat.{menu,page,page.footerBadge,page.menuBadge,shortcuts.smartwindow} = false` 及 `browser.tabs.groups.smart.searchTopicEnabled = false`。

### 2026-10-14 - Established Mullvad-style hardening goal

- Superseded the Chat-only evaluation as the active scope.
- Recorded the goal to close and, where necessary, lock high-privilege AI／ML surfaces while retaining upstream source.
- Deferred all per-surface implementation until evidence is checked one by one.
