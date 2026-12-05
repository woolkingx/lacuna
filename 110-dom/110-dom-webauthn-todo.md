---
number: 110
directory: dom
module: dom-webauthn
status: prefs_only
patch_file: none
last_updated: 2026-12-03T20:22:00+08:00
---

# 110-dom-webauthn

## Conclusion

- Patch: none
- Prefs: `110-dom-prefs.json`（`security.webauthn.related_origin_requests_mode = 2`，`MODE_PROMPT`）
- 依 owner 決策保留 `MODE_PROMPT`（`2`）：跨子網域／關聯網域 WebAuthn 請求先顯示同意提示窗再發起 `.well-known/webauthn` 驗證，避免靜默失敗，同時納入 `110-dom-prefs.json` 顯式納管。

## Audit

### Observed in ESR 153.8.0
- `dom/webauthn/nsIWebAuthnRelatedOriginFetcher.idl:20-23`:
  - `MODE_DISABLED = 0`
  - `MODE_NO_PROMPT = 1`
  - `MODE_PROMPT = 2`（預設值）
- `dom/webauthn/WebAuthnRelatedOriginFetcher.sys.mjs:64,89`:
  - `xhr.open("GET", \`https://${aRpId}/.well-known/webauthn\`);`
- `dom/webauthn/WebAuthnTransactionParent.cpp:535`: 讀取 `StaticPrefs::security_webauthn_related_origin_requests_mode()`。

### Pending decisions
1. 評估 `security.webauthn.related_origin_requests_mode` 是否應預設設為 `0`（`MODE_DISABLED`，避免網站觸發額外 `.well-known/webauthn` 外連），或保留 `2`（使用者互動後才發起提示）並納入 `200-ui` 考量。
2. 評估相容性影響（部分跨子網域／關聯網域 passkey 登入可能依賴 ROR）。
