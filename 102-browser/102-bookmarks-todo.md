---
number: 102
directory: browser
module: bookmarks
status: no_patch_needed
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-03
---

# 102-browser-bookmarks

## Conclusion

- Research report: [`2026-10-29-esr-153-102-bookmarks-research-report.md`](../docs/report/2026-10-29-esr-153-102-bookmarks-research-report.md)
- Patch: none
- Prefs: none
- Bookmarks/policies have no autonomous network activity. No patch needed.

### 2026-10-29 - Parent research integration

- Parent integrated three read-only passes into [`2026-10-29-esr-153-102-bookmarks-research-report.md`](../docs/report/2026-10-29-esr-153-102-bookmarks-research-report.md).
- Retained `no_patch_needed`: bookmark-owned startup/default import, explicit JSON/HTML import, policy insertion, and favicon metadata paths did not establish an autonomous remote-network trigger.
- Preserved the boundary that user navigation, downstream favicon loading, Sync, BrowserGlue services, enterprise-policy ingestion, and other Places callers are not globally covered by this conclusion.
- Build, profile, runtime, and network evidence remain UNKNOWN; no product acceptance is claimed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**固定 140→153 書籤／Places startup／bookmark policy helper 與直接匯入路徑核對，未建立新增自主背景 request 的 patch 需求。startup 使用 packaged `chrome://` default bookmarks 或 profile `file://`；`BookmarkJSONUtils.importFromURL` 明確拒絕其他協定。
- **Observed：**`BookmarksPolicies` 與 HTML 匯入 favicon insertion 僅接受 data URI，不會因書籤 metadata 的 remote icon URL 自行下載；153 helper 的變動主要是回傳 promise／回報失敗。HTML 匯入 API 的 caller-supplied URL I/O 與開啟書籤後的頁面／favicon 行為不可混成全域無網路保證。
- **繼承邊界／UNKNOWN：**使用者或 policy 匯入、後續頁面開啟及 restore context 的實際執行仍需 runtime 證據；未全面 audit enterprise policies、未 build／runtime test，也不宣稱所有 Places service 無網路。
- **狀態結論：**固定三人與 parent 有界檢查後保留 `no_patch_needed`；本項未發現需改狀態的新增遷移缺口。原 goal／rules／本文與 security_audit 日期保留，只更新 last_updated 及追加本段。
