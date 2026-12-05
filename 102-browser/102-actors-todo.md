---
number: 102
directory: browser
module: actors
status: no_patch_needed
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-03
---

# 102-browser-actors

## Conclusion

- Research report: [`2026-10-29-esr-153-102-actors-research-report.md`](../docs/report/2026-10-29-esr-153-102-actors-research-report.md)
- Patch: none
- Prefs: none
- Browser actors have no autonomous network activity. No patch needed.

### 2026-10-29 - Fixed-team research integration

- Parent integrated the history/solution, ESR 140→153 difference, and DAG/security evidence into [`2026-10-29-esr-153-102-actors-research-report.md`](../docs/report/2026-10-29-esr-153-102-actors-research-report.md).
- Retained `no_patch_needed`: no autonomous startup/timer network trigger was established for the bounded actors scope.
- Preserved the distinction between message-driven ContentSearch/AboutProtections network capability, privileged HTTPS cache mediation, and PageInfoPreview local image resizing.
- Kept runtime caller reachability, restored-page behavior, AI network, child-side validation, and cache-port failure behavior as UNKNOWN; no product PASS is claimed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**核對固定 140→153 的 `browser/actors` 與 `DesktopActorRegistry.sys.mjs` 變動，現有 56 actor files、49 變動 paths；Pocket actors 移除、新 PageInfoPreview actor 只依 Page Info 訊息調整既已選取載入圖片的尺寸。未在本輪檢查切面建立新的 actor 自主 startup request／timer patch 需求。
- **Observed：**AboutProtections／ContentSearch 既有 fetch 位於 page／message 路徑，不能把原結論讀成 actors 完全不可能帶出網路。新增 MozCachedOHTTP parent 的 try/read/write 為 cache／stream copy；`NetUtil.asyncCopy` 本身不是 request。SmartWindow／notes／PageAssist actors 的 registry guards 與預設 false、CustomKeys 的 privileged about:keyboard context 亦已納入核對。
- **UNKNOWN：**還原頁面等 entrypoint 是否在無新使用者操作時到達既有服務、runtime／profile 行為及 AI 內部網路未全量驗收。本輪不是整個 AI／browser network audit，也不以找不到 literal fetch 作無網路證明；未 build／runtime test。
- **狀態結論：**固定三人與 parent 有界遷移核對後保留 `no_patch_needed`，未建立新增 source patch 的證據；原 goal／rules／本文與 security_audit 日期不變，只更新 last_updated 及追加本段。後續引出的實際新 caller／自主行為仍須記錄，不把 UNKNOWN 當 PASS。
