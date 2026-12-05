---
number: 104
directory: caps
module: permissions
status: prefs_only
last_updated: 2026-10-15T14:49:36+08:00
---

# 104-caps-permissions

## Conclusion

- Patch: none
- Prefs: 104-permissions-prefs.json
- Permission defaults (camera, microphone, geolocation, notifications). Prefs restrict default permission grants. No source patch needed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／實際scope：**JSON只有permissions.manager.defaultsUrl空字串，與template193單一同值一致，不是四個permissions.default.* deny keys。153 `extensions/permissions/PermissionManager.cpp:4043–4050` 讀該pref，空值在建立URI／channel前return nullptr，確實不讀built-in origin permission list；未發現需新source patch的153遷移缺口。
- **原文資格：**四類native default在firefox.js:976–982仍為0；`browser/modules/SitePermissions.sys.mjs:159,402–413` 另讀per-type defaults，`netwerk/base/nsIPermissionManager.idl:40–62` 的0是UNKNOWN／prompt，不是1 allow或2 deny。原camera／microphone／geo／notifications概括語不能當成已設全域deny的證據，也不授權新增四個deny值。builtin `browser/app/permissions` 實際是UITour／install／remote-troubleshooting／autoplay origin entries，其HTTPS資料項不是已發送request的證據。
- **結論／UNKNOWN：**保持prefs_only及原本文，實際pref-only限制default list的效果仍成立；既有explicit DB grants、user／OS prompts及各API路徑並未被此pref撤銷或全面停用。不因缺少未獲授權的全域deny而改audit_pending。只追加本段及last_updated，原無patch_created／security_audit日期故不新增；未改source／pref／policy，實際profile／package／OS與runtime結果未測，不把source reader驗證當成全權限／全網路證明。
