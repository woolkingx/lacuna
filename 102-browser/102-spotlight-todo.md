---
number: 102
directory: browser
module: spotlight
status: no_patch_needed
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-03
---

# 102-browser-spotlight

## Conclusion

Research report: [`2026-10-29-esr-153-102-browser-spotlight-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-spotlight-research-report.md)

- Patch: none
- Prefs: none
- Spotlight messaging is UI-only, controlled by ASRouter. No independent network activity. No patch needed.

### 2026-10-29 - Parent research integration

- Parent integrated three completed bounded reviews into [`2026-10-29-esr-153-102-browser-spotlight-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-spotlight-research-report.md).
- Retained `no_patch_needed` for Spotlight itself; no independent fetch/upload path was established.
- Bounded the conclusion to the shared UI/dialog controller and preserved ASRouter/provider acquisition, direct callers, CSP-permitted images, telemetry transport, and backup/AI ownership as separate boundaries.
- Preserved UNKNOWNs for caller reachability, content provenance, effective profile/package state, runtime resource loads, telemetry delivery, and build/runtime/network acceptance.
- No build, runtime, or network acceptance is claimed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**固定 team 與 parent 比較 `browser/components/asrouter/modules/Spotlight.sys.mjs` 及實際 `browser/base/content/spotlight.html`／spotlight.js。153 module 變動為 dialog lifecycle／close／metrics context與blocking，未新增request操作。shell為本地chrome資源，但140已有可載指定remote hosts影像的CSP；資料來源／實際render不能由本地shell推成無網路。
- **Caller核對：**Spotlight是共享UI，非所有caller都經ASRouter。migration／messagepreview在140已有；153 BrowserGlue default prompt經DefaultBrowserCheck的willPrompt決策，實際 `browser/components/shell/ShellService.sys.mjs` reader對既有browser.shell.checkDefaultBrowser=false回傳false，抑制此startup顯示路徑，不代表完全不做startup prefs／telemetry bookkeeping。FeedbackModal.open為user trigger／ASRouter message；source新的feedback payload可在primary-button操作時隨telemetry context傳遞，不在此選擇AI資料policy。
- **依賴限制：**HTML新增backup widget import；`turn-on-scheduled-backups.mjs` 定義元件本身不等於執行connectedCallback，render後InitWidget與Backup既有source gate缺口仍須由既有backup audit處理。AWTelemetry dispatch在140已存在；ASRouter兩個loader guard不證明所有dialog caller／content／actions都受控。
- **狀態結論／UNKNOWN：**保留 `no_patch_needed`，已核對delta／caller沒有證實需要Spotlight新增patch的新自主request；原f78d goal／rules／本文及security_audit日期保留，只追加本段與更新last_updated。content-dependent資源、caller實際執行／profile／package／runtime network未驗證，未build／runtime test，不宣稱全域無網路或其他audit已完成。
