---
number: 102
directory: browser
module: asrouter
status: patch_created
patch_file: 102-asrouter.patch
last_updated: 2026-10-29T00:00:00+08:00
patch_created: 2026-01-03
---

# 102-browser-asrouter

## Conclusion

- Research report: [`2026-10-29-esr-153-102-asrouter-research-report.md`](../docs/report/2026-10-29-esr-153-102-asrouter-research-report.md)
- Patch: 102-asrouter.patch
- Prefs: none
- ASRouter fetches remote messaging configs (What's New, CFR, onboarding) from Mozilla servers automatically. Patch disables centralized collection at source.

## Changelog

### 2026-01-03 - Initial audit and patch

- Audit result: patch needed (automatic background fetch of remote messages)
- Strategy: disable centralized collection

### 2026-10-29 - Parent research integration

- Parent integrated the history/solution, ESR 140→153 difference, and DAG/security evidence into [`2026-10-29-esr-153-102-asrouter-research-report.md`](../docs/report/2026-10-29-esr-153-102-asrouter-research-report.md).
- Retained `patch_created`: the two existing guards still cover the direct remote HTTP and Remote Settings/attachment loaders in ESR 153.
- Preserved the boundary that local providers, Nimbus `remote-experiments`, targeting-side service activity, Spotlight telemetry, global Remote Settings sync, cached state, and already in-flight work are not proven covered by this patch.
- Runtime pref delivery, caller reachability, build/package, and network transport remain UNKNOWN; no product acceptance is claimed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**以 `f78d2371f0c` 原 todo／patch 與固定 ESR 140、153 source 比較；目前 patch 保留 `_remoteLoader()`、`_remoteSettingsLoader()` 兩個原有攔截點，`patch.browser.asrouter.enabled` 為 true（預設 true）時在 cache／fetch／Remote Settings message 與 attachment 處理前回傳 `[]`，false 保留原路徑。provider dispatch 與 message-groups 的 Remote Settings 路由維持原行為。
- **Observed：**parent 核對 source diff 與 patch byte-identical，`git diff --check`、對 scoped HEAD index 的 forward apply-check 與 edited source 的 reverse check 均通過；三位固定 team 成員依序提供唯讀覆核，未發現此切面的 153 新增退化。未修改 source／patch。
- **文件差異：**原文 `Prefs: none` 保留；實際既有 pref 登錄在 `102-browser-prefs.json`，並由 `100-custom/prefs-template.js` 設為 true。本段只記錄差異，不重寫原決策。
- **Inferred／繼承邊界：**local provider 未被這兩個 gate 停用；Nimbus／remote-experiments、全域 Remote Settings sync、telemetry 及其他網路 caller 不因本 patch 全面關閉；早期回傳不會清除既有 cache／attachments。以上不能冒充原 goal 的新定義或完整網路驗收。
- **UNKNOWN：**實際 profile pref delivery、runtime caller reachability、build／package 及網路行為，本輪未執行 configure／build／runtime test。
- **狀態結論：**依 `docs/handbook/schema.md#^todo-yaml` 的 patch 存在且已套用語義，保留 `patch_created`；本輪遷移檢查完成，不代表產品 runtime 驗收完成。原 goal／rules／結構保留，只更新日期及追加本段。
