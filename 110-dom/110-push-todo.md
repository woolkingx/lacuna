---
number: 110
directory: dom
module: push
status: no_patch_needed
last_updated: 2026-10-15T15:09:22+08:00
security_audit: 2026-01-03
---

# 110-dom-push

## Conclusion

- Patch: none
- Prefs: none
- Web Push API maintains persistent WebSocket to Mozilla push server. Critical network exposure when enabled, but native controls (`dom.push.enabled = false`) provide complete protection. No patch needed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／現有兩gate：**shared `110-dom/110-dom-prefs.json`及template214–215同時有dom.push.enabled=false與dom.push.connection.enabled=false；不是新增本row prefs檔。`dom/push/PushComponents.sys.mjs:19–28` 在正常service import／init前檢查master，false拋NOT_AVAILABLE；`browser/components/BrowserGlue.sys.mjs:1085–1095` 處理該disabled startup情形。`dom/push/PushManager.cpp:420` 亦檢查master及ServiceWorkersEnabled。
- **Transport／版本資格：**`dom/push/PushService.sys.mjs:30,242–260,305` 從dom.push. branch處理connection flag／state，false時可disconnect running service；`dom/push/PushServiceWebSocket.sys.mjs:52,470–476` 在socket建立前檢查relative connection.enabled。固定140有相同bounded gates，未找到153新增繞過。原complete-protection結論須以實際兩個已配置native controls與本次檢查路徑為限，不當成單一master hot-toggle對所有cached／privileged直接import均不可能執行的證據。
- **結論／UNKNOWN：**保持no_patch_needed，保留原f78d本文及security_audit:2026-01-03，只追加本段及last_updated；shared DOM audit_pending僅因另一MediaSession effect，不能反推這兩個live Push控制失效。未改source／pref／policy、未build或runtime test；有效profile／package／既有connection時序尚未實測，也不作OS notifications／所有網路零流量的結論，不以泛runtime未知要求新增patch。
