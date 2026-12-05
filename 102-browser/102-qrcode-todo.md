---
number: 102
directory: browser
module: qrcode
status: prefs_only
patch_file: none
last_updated: 2026-12-03T00:48:42+08:00
---

# 102-browser-qrcode

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-qrcode-research-report.md`](../docs/report/2026-10-26-esr-153-102-qrcode-research-report.md)

- **決策結果**：`prefs_only`（不使用 source patch；新增 [`102-qrcode-prefs.json`](./102-qrcode-prefs.json) 關閉桌面 QR Code 與分享入口）。
- **關閉項目**：
  - `"browser.shareqrcode.enabled": false`：移除所有分享選單（File menu、Tab 右鍵、macOS 網址列、Toolbar 分享按鈕）的 QR Code 項目。
  - `"browser.toolbars.share-button.enabled": false`：關閉工具列與自訂面板的分享按鈕（因該路徑不經 `browser.menu.share_url.allow` 檢查）。
  - `"browser.menu.share_url.allow": false`：關閉 File menu／Tab 右鍵分享子選單，對齊 Tor / Mullvad 立場。
- **依據**：雖 `QRCodeWorker` 為本機運算產生 PNG（無遠端 QR API），但桌面隨身瀏覽器不需要手機掃碼分享功能，且可同時避免保留額外分享入口與 `qrcode.opened` 互動計數路徑；`142-toolkit` 已全域停用遙測／Glean 上傳。

## Initial Reference-Project Research

- **Observed ESR 153:** `browser.shareqrcode.enabled=true` and `browser.shareqrcode.embed_logo=true`; `QRCodeGenerator`, worker, dialog, share-menu tests, PNG output/save tests, and URL-sharing entrypoints are present in the source tree.
- **Observed local-generation path:** the QR generator/worker produces QR data locally. This does not by itself prove that URL contents are safe to expose, that all entrypoints are user-initiated, or that runtime telemetry／clipboard／OS-share paths are absent.
- **Observed references:** LibreWolf, Mullvad, and Konform pinned artifacts do not show the newer desktop page-URL QR-sharing implementation or a QR-specific disable pref. Their pinned trees retain other QR uses such as FxA pairing, mobile-download promotion, or generic QR infrastructure.
- **Observed Mullvad/Camoufox/Konform policy:** ordinary URL sharing is separately gated or disabled in relevant profiles (`browser.menu.share_url.allow`); this is not evidence of a QR-specific gate.
- **Observed telemetry evidence:** the inspected QR generator／worker／dialog paths showed no QR-specific telemetry or clipboard handler. Reference projects commonly disable telemetry globally, but that does not prove every runtime path is non-recording.
- **Observed arkenfox:** no permitted pinned artifact was available; policy is `UNKNOWN`.
- **Inferred:** reference projects provide no direct QR policy to import. The relevant decision remains whether Lacuna should retain a user-triggered local encoder while controlling sensitive URL exposure and share/copy/save paths.
- **UNKNOWN:** complete ESR 153 entrypoint coverage, query／fragment／token handling, URL redaction or warning behavior, preload／hover/background generation, platform share implementation, private browsing behavior, error logging, and final binary/runtime telemetry.
- **Initial direction (not final decision):** retain upstream source while completing the bounded source-flow audit; do not add a pref or source patch based only on local QR generation or reference-project absence.

## Questions to verify

1. **完整入口**：context menu、page action、分享 menu、keyboard／平台專用入口是否全部盤點？
2. **URL 內容**：會編碼完整 URL、fragment、query、tracking parameters、帳戶／token／內部主機名嗎？是否有 redaction 或 warning？
3. **資料流**：URL 從 caller 到 `QRCodeGenerator`、worker、dialog、data URI 的完整路徑；是否有任何 HTTP、fetch、remote image、service 或外部 library request？
4. **使用者動作**：生成、顯示、copy、save、share 各步驟是否都由明確 user action 觸發？是否存在 preload／startup／hover／background generation？
5. **外洩面**：QR dialog、螢幕、clipboard、saved PNG、telemetry／Glean 是否會留下 URL 或可重建 URL 的資料？
6. **權限與平台**：copy/save、file picker、OS share、Windows/macOS/Linux/Android 行為是否不同？
7. **錯誤與生命週期**：worker timeout、dialog close、URL change、private browsing、敏感頁面與 error logging 是否會暴露 URL？
8. **參考專案**：逐專案查 arkenfox、LibreWolf、Konform、Camoufox、Mullvad、Tor 是否保留、關閉、移除或未配置 QR；未命中不等於全專案不存在。
9. **Lacuna coverage**：確認是否有既有 generic sharing、telemetry、clipboard、URL privacy patch 會影響 QR。

## Evidence format

每個問題都要記錄：

`Layer | Claim | Exact path/symbol or URL | Evidence type | Status | Limitation`

使用 `Observed`、`Inferred`、`UNKNOWN`；source presence、local generation、runtime behavior、network absence、telemetry absence 必須分開判斷。

## Decision options

- `no_patch_needed`：確認全路徑為 user-initiated local generation，沒有不允許的資料流或背景行為。
- `prefs_only`：存在明確且足夠的 native gate，可關閉 QR 而不需 source patch。
- `patch_created`：存在獨立入口或資料暴露路徑，需在自身 source gate 加 Lacuna patch。
- `defer`：證據不足，保留 `audit_pending`，不猜測。

## Acceptance

- 完成 QR source、入口、資料流、telemetry、copy/save、平台與 reference-project bounded audit。
- 明確回答 QR generation 是否本機、QR 內容是否可能含敏感 URL、以及掃描後網路行為是否屬 Firefox scope。
- 沒有完成分析前，不新增 prefs、不修改 patch、不刪除 upstream source。

## Changelog

### 2026-12-03 - 決策採 prefs_only 關閉 QR Code 與桌面分享入口

- 依 owner 決策採 `prefs_only`，建立 `102-qrcode-prefs.json`（`browser.shareqrcode.enabled: false`、`browser.toolbars.share-button.enabled: false`、`browser.menu.share_url.allow: false`），不新增 source patch（`patch_file: none`）。
- 結合 `2026-10-26-esr-153-102-qrcode-research-report.md` 與 ESR 153 `SharingUtils.sys.mjs`／`firefox.js` 實證，確認單靠 `browser.menu.share_url.allow=false` 無法關閉工具列按鈕入口，故三項一併關閉。
- 原檔備份於 `.trash/102-qrcode-esr153-20261203/`；UI 入口消失與按鈕隱藏留待 build 後 live test 驗證。

### 2026-10-14 - QR Code feature requires detailed audit

- Added a dedicated todo because QR URL sharing may expose sensitive URL contents even when generation is local.
- Deferred any keep/disable/patch decision until the bounded source and reference-project audit is complete.

### 2026-10-15 - Added initial reference-project research

- Confirmed the ESR 153 QR source and local generator are distinct from older reference-project pins.
- Recorded that no inspected reference project provides a direct QR URL-sharing policy to import.
- Kept `audit_pending`; detailed entrypoint, sensitive-URL, telemetry, clipboard, save/share, platform, and runtime analysis remains outstanding.
