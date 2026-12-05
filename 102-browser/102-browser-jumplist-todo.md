---
number: 102
directory: browser
module: jumplist
status: prefs_only
patch_file: none
last_updated: 2026-10-29T00:00:00+08:00
patch_created: 2026-04-14
---

# 102-browser-jumplist

## Summary

`browser/modules/WindowsJumpLists.sys.mjs` — Windows taskbar right-click menu (JumpList).

Disabled `frequent` and `recent` sub-features because they read browsing history in a
background timer and expose it to the Windows `ICustomDestinationList` API without user
interaction. Retained `tasks` (static shortcuts only, no history access).

## How It Works

```
startup()
  → _updateTimer()  repeating timer (default: refreshInSeconds interval)
  → notify() on each tick
    → update()
      → Builder.buildList()
          → checkForRemovals()      # URLs removed by user in JumpList → deleted from Places history
          → [frequent] SELECT from moz_places ORDER BY visit_count DESC
              → obtainAndCacheFaviconAsync(uri)  # local favicon DB lookup only, no network
          → populateJumpList()      # writes to Windows ICustomDestinationList API
```

## Sub-features

| Pref | Behavior | Privacy Risk |
|------|----------|--------------|
| `frequent.enabled` | Background timer reads moz_places history by visit_count, queries favicon DB | High: background history read |
| `recent.enabled` | Recently visited sites list | High: background history read |
| `tasks.enabled` | Static shortcuts: New Tab, New Window, Private Window | None: no history access |

**Master switch**: `browser.taskbar.lists.enabled = false` stops the timer entirely.

## Side Effect: Bidirectional History Access

User right-clicks a JumpList item and removes it → `_clearHistory()` → **deletes the URL
from Places browser history**. JumpList is a two-way entry point into Places history.

## Favicon Warn Spam (upstream bug)

When `frequent` is enabled and favicon DB has no match for a URL, `CacheFavicon` returns
`NS_ERROR_FAILURE` without writing a disk sentinel. Every timer tick retries the same URLs:

```
WindowsJumpLists: Failed to fetch favicon for https://github.com/ NS_ERROR_FAILURE
```

Root cause: `FetchIconPerSpec` does exact `page_url` match against `moz_pages_w_icons`.
If the page-to-icon association is missing (e.g. redirect URL mismatch, or icon stored
under a different host), both the page-URL UNION and the `/favicon.ico` host UNION miss.
No sentinel is written on miss, so every refresh retries indefinitely.

Disabling `frequent.enabled` eliminates the spam entirely.

## Security Audit

**Problem**: `frequent` / `recent` run on a repeating timer, no user trigger required.
- Reads `moz_places` history
- Writes history subset to Windows `ICustomDestinationList` API (accessible to Windows OS)
- Violates Lacuna core principle: **background automatic = opaque = disable**

**Decision**:
- `frequent.enabled = false` — disabled, background history read
- `recent.enabled = false` — disabled, background history read
- `tasks.enabled = true` — retained, static list, no history access

Master switch kept `enabled = true` to preserve static task shortcuts.

## Patch Implementation

No patch required. Native prefs are sufficient.

Research report: [`2026-10-29-esr-153-102-browser-jumplist-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-jumplist-research-report.md)

## Changelog

### 2026-04-14 - Initial audit and prefs

**Issue**: `WindowsJumpLists: Failed to fetch favicon NS_ERROR_FAILURE` appearing repeatedly.
Investigation revealed background timer reads history and exposes it to Windows API.

**Findings**:
- Favicon warn is an upstream bug (DB miss with no sentinel), not a network request
- Core issue: `frequent` reads history in background and writes to Windows API
- Windows OS gains access to a subset of browsing history

**Decision**: Disable `frequent` + `recent`. Retain `tasks` (static, no privacy concern).

**Added**: `102-browser-jumplist-prefs.json`

### 2026-10-29 - Parent research integration

- Parent integrated three read-only reviews into [`2026-10-29-esr-153-102-browser-jumplist-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-jumplist-research-report.md).
- Retained `prefs_only`: frequent/recent remain disabled and tasks remain enabled; no source patch is indicated.
- Preserved boundaries: the master timer remains active, `checkForRemovals()` can delete history in response to Windows list removals, and native favicon-helper/runtime/package behavior remains UNKNOWN.
- No build, runtime, or network acceptance is claimed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**以最後 140 決策 `404ba7fbdaa` 及固定 140／153 source 比較，JSON／generated 保留 frequent=false、recent=false、tasks=true；master 沿用上游 true，沒有擅自停用靜態 shortcuts。
- **Observed：**153 `_refreshPrefs()` 仍讀取三項設定，frequent=false 跳過 history SQL／favicon-cache branch；recent=false 新增 `clearRecentsList()`，避免殘留 OS recent list。tasks 仍保留，參數由 string 改為 array 不等於功能移除。固定三人與 parent 未發現此設定切面的新增退化。
- **繼承邊界：**master=true 仍保留 timer；`checkForRemovals()` 在 feature guard 前執行，依使用者在 Windows 移除的 URL 清理 Places history，這是原文已記錄的雙向副作用。不能把 tasks-only 說成 timer 停止、完全無 history access 或整個 taskbar 無網路。
- **UNKNOWN：**實際 package／profile pref delivery、Windows list／timer／history 與 OS integration；本輪未 build／runtime test。
- **狀態結論：**保留 `prefs_only`，原關閉背景 frequent／recent 曝露並保留 tasks 的設定與 source guards 對應仍成立。原 goal／rules／結構與 patch_created 日期保留，只更新 last_updated 及追加本段；不改 master／JSON／source。
