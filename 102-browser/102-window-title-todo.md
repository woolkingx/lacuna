---
number: 102
directory: browser
module: window-title
status: patch_created
patch_file: 102-window-title.patch
last_updated: 2026-12-03T20:22:00+08:00
patch_created: 2026-12-03
---

# 102-browser-window-title

## Conclusion

- Patch: `102-window-title.patch`（於 `browser/components/tabbrowser/content/tabbrowser.js` `getWindowTitleForBrowser` 依 `patch.browser.window_title.generic` 遮罩 `contentTitle`）
- Prefs: `102-window-title-prefs.json`（`patch.browser.window_title.generic = true`）
- 參考 Mullvad Browser 16.0 / Tor Browser 16.0（基於 ESR 153）新增的 **Generic Window Titles** opt-in 隱私功能：將視窗標題列固定為通用字串，避免本機其他應用程式或作業系統 API 透過視窗標題窺探目前瀏覽網頁。

## Audit

### Observed & External Reference
- Mullvad Browser 16.0 / Tor Browser 16.0（ESR 153 基底）於 *Settings → Privacy and security → Protections from third-party applications* 提供 opt-in 選項，啟用後以通用字串取代動態網頁標題（保留預設關閉以避免影響螢幕報讀器與多視窗辨識）。
- Lacuna 目前尚無對應 patch 或 pref 控制。

### Pending decisions
1. 確認 Lacuna 是否需要實作類似 opt-in `patch.*` pref 與 `200-ui` 開關（預設 `false` 或 `true`），或列為不在本輪範圍的未來增強項（`no_patch_needed` / `wontfix`）。
