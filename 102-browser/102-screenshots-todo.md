---
number: 102
directory: browser
module: screenshots
status: no_patch_needed
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-03
---

# 102-browser-screenshots

## Conclusion

Research report: [`2026-10-29-esr-153-102-browser-screenshots-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-screenshots-research-report.md)

- Patch: none
- Prefs: none
- Screenshots operate locally (canvas capture). No network activity. No patch needed.

### 2026-10-29 - Parent research integration

- Parent integrated three read-only reviews into [`2026-10-29-esr-153-102-browser-screenshots-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-screenshots-research-report.md).
- Retained `no_patch_needed`; no screenshot source or pref change is indicated.
- Bounded the conclusion to local, user-triggered canvas/blob capture, clipboard copy, preview, and local download behavior.
- Preserved UNKNOWNs for actor/package/runtime reachability, native clipboard/download behavior, Glean transport, page traffic, and global browser networking.
- No build, runtime, or network acceptance is claimed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**固定 team 與 parent 比較140／153 `browser/components/screenshots/` 的17個目前 production 檔與11項非test delta。user command／observe → start／overlay actor → ScreenshotsUtils.createCanvas 使用 OffscreenCanvas／drawSnapshot → convertToBlob／createObjectURL；preview 是本地 chrome 頁面的 blob 圖像。copy 的 fetch(blobURL) 是取回本地影像，再交 clipboard；save 經 fileHelpers 選定本地 target，Downloads.createDownload 的 source 也是 blobURL。這些 sinks 在140已存在，未找到新自主 remote upload／service path。
- **狀態結論：**保留 `no_patch_needed`，本有界元件檢查沒有實際未完 source 工作。原 goal／rules／本文及 `security_audit: 2026-01-03` 保留；只追加今天註解並更新 last_updated，未改 source／pref。
- **UNKNOWN／限制：**Glean recording 是既有記錄呼叫，不是此處觀測到傳送；未執行 UI／Downloads／clipboard／profile／network runtime 測試。原 No network activity 不能當整個browser、page活動或global telemetry無網路證明，不另立新policy。
