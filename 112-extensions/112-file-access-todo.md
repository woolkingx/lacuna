---
number: 112
directory: extensions
module: file-access
status: prefs_only
patch_file: none
last_updated: 2026-12-03T00:06:21+08:00
---

# 112-extensions-file-access

## Conclusion

- **議題**：Firefox ESR 153 對 WebExtension 存取 `file:` URL 的使用者同意與權限 gate 變更。
- **功能分類**：這是 extension 本機檔案權限行為，不是新增背景服務，也不是一般 extension update／blocklist 功能。
- **目前狀態**：`audit_pending`；只建立未來深入行為分析的工作項目，尚未修改權限或 source。
- **初步原則**：保留使用者明確授權的本機檔案存取；不允許 extension 僅憑一般 host permission 默認取得 `file:` 存取。
- **source 邊界**：先保留 upstream `requireOptIn`／`WebExtensionPolicy` 行為；若後續發現 Lacuna 需要更嚴格控制，另行提出自身 gate。

## Analysis scope

- 比較 ESR 140／153 的 `WebExtensionPolicy.cpp`：`FileSchemeAllowed`、`CanAccessURI` 與相關 permission flow。
- **140→153 pref migration note:** verify the new `extensions.webextensions.fileSchemeAccess.requireOptIn` gate separately from ordinary host permission, policy, and `file:` path restrictions.
- 讀取 extension schema、manifest host permission、`file:` opt-in／management UI 與 lock／policy precedence。
- 盤點 extension types、private browsing、temporary／system／builtin extension 的差異。
- 確認使用者同意何時建立、如何撤銷、profile／portable profile 是否持久化，以及 extension reload／restart 行為。
- 區分讀取本機檔案、注入 content script、下載／upload、clipboard 與網路 request，不把它們合併成單一「file access」。
- 調查其他參考專案的 default、lock、policy 或 source patch；未命中不等於全專案不存在。
- 建立 source permission gate、effective user state 與 runtime behavior 的對照，保留 `Observed / Inferred / UNKNOWN`。

## Decision boundary

- 不因存在 `file:` API 就移除 extension 功能。
- 不把一般 host permission 等同於 `file:` permission。
- 不在行為分析完成前新增 pref、lock 或 source patch。
- 若 upstream 的明確 opt-in 已符合 Lacuna product goal，優先保留；若存在 bypass，再針對 bypass 建立自己的 source gate。

## Acceptance

- 能說明 ESR 140→153 的實際權限差異與所有主要 caller／policy path。
- 能區分 default、user grant、locked policy、temporary extension 與 runtime result。
- 能回答 portable profile 中 permission state 的保存、撤銷與重啟行為。
- 完成前不宣稱 extension 已可或不可存取本機檔案，也不修改實作。

## Changelog

### 2026-12-03 - 決策確認沿用原生 opt-in 與同源保護（結案為 prefs_only）

- **Owner 決策：** ESR 153 原生 `extensions.webextensions.fileSchemeAccess.requireOptIn = true`（`WebExtensionPolicy::FileSchemeAllowed`／`MozDocumentMatcher`）已要求明確使用者同意，無須額外 source patch（`Patch: none`）。新建 `112-extensions/112-file-access-prefs.json` 顯式鎖定 `extensions.webextensions.fileSchemeAccess.requireOptIn: true` 與 `security.fileuri.strict_origin_policy: true`（對照實查 ESR 153 不存在 Tor 專屬 `network.file.disable_unc_paths`／`path_blacklist`，故不寫入無效鍵）。原檔備份於 `.trash/112-file-access-esr153-20261203/`。
- **狀態與待驗：** 結案轉為 `prefs_only`；尚待批次生成 `prefs-template.js`、build 與 portable profile 下 `file:` opt-in toggle 及授權持久化實測。

### 2026-10-14 - Added file access behavior audit

- Added a dedicated todo for deeper analysis of WebExtension `file:` access permission behavior.
- Recorded the principle of preserving explicit user consent while rejecting implicit access through ordinary host permission.
- Deferred any implementation until the permission and runtime behavior audit is complete.
