---
number: 110
directory: dom
module: dom
status: patch_created
patch_file: 110-dom.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-12-02
---

# 110-dom

## Conclusion

- Patch: 110-dom.patch
- Prefs: 110-dom-prefs.json
- DOM-level prefs (Web Push, notifications, misc API restrictions) plus `MediaMetadata::FetchArtwork()` guard (`patch.dom.mediasession.enabled = true`) to prevent unprompted MediaSession artwork fetches without breaking playback JS APIs.

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。

### 2026-12-02 - 移除無效 MediaSession key 並補上 FetchArtwork patch

- **決策與 Prefs 更新：** 查證 Git 歷史與 ESR 153 原始碼後，確認 `dom.media.mediasession.enabled` 在 ESR 140/153 皆已無 reader（為早期遺留 dead key），但 `MediaMetadata::FetchArtwork()` 仍會透過 `NS_NewChannel` + `FetchDecodedImage` 抓取網頁設定的封面圖片 URL。依決策於 `110-dom/110-dom-prefs.json` 移除無效的 `dom.media.mediasession.enabled`，改增 `patch.dom.mediasession.enabled: true`（其餘 6 個有效原生 DOM keys 保留）。
- **ESR 153 patch 建立與驗證：** 於 `firefox-esr-153.x`（`508788b6f83`）`dom/media/mediasession/MediaMetadata.cpp` 的 `FetchArtwork()` 開頭加入 `Preferences::GetBool("patch.dom.mediasession.enabled", true)` guard（不依賴 `103-staticpreflist`），於啟用時直接回傳 `MediaMetadataBasePromise::CreateAndResolve(aMetadata, __func__)`，維持 always-resolve 契約且不破壞 `navigator.mediaSession` JS API。由 scoped `git diff`（`diff --check` 無錯誤）產出 `110-dom.patch`，隨後以 `git apply -R` 還原 `MediaMetadata.cpp`（SHA256 `4069bea4b7bc9465a81210d839fa39c55b45354dc13a5eb196a319c27937c30b` 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/110-dom-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚未實際套用、生成 `prefs-template.js` 與 build，實際 MediaSession 播放／OS 媒體列與網路行為待後續整合與驗收。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／七項parity：**JSON七個false與template逐項單一同值一致。六項仍有native reader：dom.push.enabled（PushComponents.sys.mjs:20／PushManager.cpp:420）、dom.battery.enabled（Navigator.webidl:137且ChromeOnly）、dom.gamepad.enabled（GamepadManager.cpp:56）、dom.serviceWorkers.enabled（ServiceWorkerUtils.cpp:46–50 master false早退）、dom.webnotifications.enabled（Notification.cpp:232），以及下一段的Push connection。這些是各自層級的控制，不擴成全部OS能力或內部網路零流量。
- **Push別誤判dead：**`dom/push/PushService.sys.mjs:30,305–308,423` 與 `dom/push/PushServiceWebSocket.sys.mjs:52,470–476` 透過dom.push. branch讀connection.enabled，false在socket建立前return null。只grep完整pref名會漏掉間接reader，file最初無reader說法已更正；不因master false就丟掉這個獨立connection gate。
- **具體未閉合項：**dom.media.mediasession.enabled在153相關source／definitions無reader；`dom/webidl/Navigator.webidl:355` 無pref gate，`dom/base/Navigator.cpp:2284` 直接建立MediaSession，`dom/media/mediasession/MediaSession.cpp:72–80` constructor亦無此gate。fixed140亦查無該key且WebIDL約350同樣無gate，是繼承缺口，不是153新移除。不能只由JSON有false就宣稱限制生效；也不自選media.hardware*等不同效果當replacement。
- **狀態／UNKNOWN：**單一todo改audit_pending，只標MediaSession意圖／效果需owner釐清及驗收；其餘六個有效false與原f78d本文全部保留，不另拆todo、不退役key或新增全域API禁用決策。只追加本段及status／last_updated，原無patch_created／security_audit日期故不新增；未改source／pref／policy、未build／runtime test。實際profile／package／既有realm／background生命週期未知，source gate驗證不是全系統功能驗收。
