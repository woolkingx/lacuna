---
number: 127
directory: netwerk
module: lna
status: prefs_only
patch_file: none
last_updated: 2026-12-02T23:15:31+08:00
---

# 127-netwerk-lna

## Conclusion

- **功能定義**：Local Network Access（LNA）控制 public／private／local address-space 之間的網站 request，不是建立網路路由，也不是專門服務內網網站。
- **產品原則**：外部 public origin 不得自主連接 private LAN、localhost 或 local network service。內網使用必須依明確、受控的 permission／origin context 運作。
- **重要語義**：不可把 `network.lna.enabled=false` 直接當成安全關閉；source evidence 顯示它可能繞過 LNA check。Lacuna 應保留 LNA engine，收緊其阻擋 gate。
- **候選方向**：確認 `network.lna.enabled=true`、pending request blocking、tracker blocking、WebSocket checks、top-level navigation 與 private-to-localhost checks 的有效組合；細節待 source audit。
- **目前狀態**：`audit_pending`。本 todo 先記錄 product principle，不代表 prefs 或 source patch 已決定。

## Scope to verify later

- `netwerk/protocol/http/nsHttpTransaction.cpp` 的 address-space transition、permission pending、deny／bypass 分支。
- `netwerk/protocol/http/nsHttpChannel.cpp` 的 same-origin、top-level navigation、tracker、captive portal 與 permission path。
- `netwerk/base/LNAPermissionRequest.cpp` 的 `network.localhost`／`network.localnetwork` permission 建立、保存、撤銷與 delegation。
- `network.lna.enabled`、`blocking`、`block_trackers`、`websocket.enabled`、`allow_top_level_navigation`、`local-network-to-localhost.skip-checks` 的 default、channel、policy 與 precedence。
- **140→153 pref migration note:** add the new permission layer `permissions.default.local-network`, `permissions.default.loopback-network`, and `permissions.expireUnused.*`; LNA coverage is not complete if only `network.lna.*` is checked.
- fetch／XHR、Worker、SharedWorker、WebSocket、iframe、service worker、navigation 等 caller 是否可繞過同一 gate。
- public→private、public/private→local、same-origin、private browsing、captive portal、enterprise policy 與 extension context 的差異。
- 其他參考專案的 LNA settings 只作 evidence，不自動移植。

## Decision boundary

- 不用 `network.lna.enabled=false` 代替封鎖策略，除非新 source evidence 證明其語義不是 bypass。
- 不把「允許內網網站」擴張成「允許所有外部網站連 LAN」。
- 不在實作細節完成前新增 prefs、lock 或 source patch。
- 若 native LNA gates 足夠，採 prefs-only；若存在獨立 caller bypass，必須在該 caller／source gate 加 Lacuna patch。

## Acceptance

- 明確區分 address-space classification、permission、blocking、actual network result。
- 確認 external public origin 不能在無明確授權下觸發 private／local network request。
- 確認 WebSocket、Worker、iframe、navigation 與 captive portal 沒有未覆蓋 bypass。
- 所有結論標記 `Observed / Inferred / UNKNOWN`；未完成 runtime／platform 驗證前不宣稱實際封包結果。

## Changelog

### 2026-12-02 - 決策確認並建立 127-lna-prefs.json（結案為 prefs_only）

- **Owner 決策：** 外部網站不應連線內網或本機 `localhost`，但使用者透過瀏覽器本身（位址列／書籤，即 `SystemPrincipal`）開啟內網網站與 `localhost` 應正常可用。
- **Prefs 收緊（`127-netwerk/127-lna-prefs.json`）：** 保留 LNA 引擎並全面收緊原生鬆散預設：
  - `network.lna.enabled: true`、`network.lna.blocking: true`、`network.lna.block_trackers: true`
  - `network.lna.websocket.enabled: true`（堵掉 WebSocket 繞過 LNA）
  - `network.lna.local-network-to-localhost.skip-checks: false`（禁止內網跳過檢查打 `localhost`）
  - `network.lna.defer_https_check: false`（私網 HTTPS 在 TLS handshake 前即檢查）
  - `network.lna.allow_top_level_navigation: false`（禁止外部網站透過頂層導航／跳轉自動取得內網權限；瀏覽器直接開啟仍可運作）
  - `permissions.default.local-network: 0`、`permissions.default.loopback-network: 0`（固定預設為詢問）
  - 原檔備份於 `.trash/127-lna-esr153-20261202/`。
- **狀態與待驗：** 結案轉為 `prefs_only`（無需 source patch）；尚待批次生成 `prefs-template.js`、build 與 runtime（含外部跳轉、WebSocket、Worker、內網／`localhost` 手動開啟）實測驗收。

### 2026-10-15 - Established strict LNA boundary

- Added the product principle that public origins must not autonomously reach private or local network services.
- Recorded that LNA should remain enabled as a protection layer; implementation details require later audit.
- Deferred prefs and source changes until all request and permission paths are verified.
