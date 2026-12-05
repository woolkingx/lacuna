---
number: 134
directory: services
module: identity
status: prefs_only
last_updated: 2026-12-03T02:42:59+08:00
---

# 134-services-identity

## Conclusion

- Patch: none
- Prefs: 134-identity-prefs.json
- Identity service prefs (FxAccounts disable, auth endpoint config). See 134-fxaccounts for audit rationale.

- **決策結果**：`prefs_only`（`Patch: none`；`134-identity-prefs.json` 除 `identity.fxaccounts.enabled: false` 外，補齊關閉 `identity.fxaccounts.pairing.enabled: false` 並清空 `auth.uri`、`remote.root`、`remote.profile.uri`、`remote.oauth.uri`、`remote.pairing.uri`、`identity.sync.tokenserver.uri`、`autoconfig.uri` 作為縱深防禦）。

## Changelog

### 2026-12-03 - 補齊 FxA/Sync 端點清空並與 fxaccounts/sync 同步結案為 prefs_only

- 依 owner「做徹底一點」決策，在 `134-identity-prefs.json` 保留 `identity.fxaccounts.enabled: false` 並新增關閉 `identity.fxaccounts.pairing.enabled: false` 與清空 7 項 FxA／OAuth／Pairing／TokenServer URL prefs（對照 ESR 153 `firefox.js` 與 `all.js` 確認鍵名）。
- 與 `134-fxaccounts-todo.md`、`134-sync-todo.md` 同步結案；原檔備份於 `.trash/134-identity-esr153-20261203/`，實際無帳號連線與 UI 隱藏留待 build 後 live test 驗證。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／一個既有控制：**JSON只有identity.fxaccounts.enabled=false，與template單一false／bool一致，沒有auth endpoint overrides；保留原Goal與值，不替原auth endpoint文字假造配置。referenced134-fxaccounts仍保有既有single-gate關閉決策與dependency recheck，本輪不修改它，也不重新要求是否停用FxA的product decision。
- **有效部分不是UI bypass：**153 `services/fxaccounts/FxAccounts.sys.mjs:601` 的getSignedInUser在disabled時await signOut並return null，1039的setSignedInUser才是拒絕signin；`services/sync/Weave.sys.mjs:142–146` enabled檢查master。`browser/base/content/browser-sync.js:603–615` 在FXA_ENABLED=false時return，早於670的EnsureFxAccountsWebChannel；不能說UI初始化獨立繞過。相關core／UI sources已核對HEAD一致，fixed140亦有相同主要gate形狀，不宣稱153新移除。
- **尚未閉合的backend effect：**FxAccounts.sys.mjs:816/827/843的current／verified／session-token wrappers直接讀retained accountState，沒有同等master check；1253/1269的OAuth flow可經withSessionToken使用cache或啟動fetch。1147–1171的signOut未指定localOnly時排background _signOutServer（1186+），有credential條件下可revoke session／OAuth及unsubscribe；不是false必然完全network-free。這些是conditional capability與cleanup流，不是已觀測startup request或已證明所有caller會自動啟動；current original disable goal的全lifecycle/dependency gate coverage仍不足，故改audit_pending，而非只因sibling pending就降級。
- **endpoint／權限邊界：**auth default在modules/libpref/init/all.js:3840，profile／OAuth／tokenserver defaults在browser/app/profile/firefox.js:2320/2323/2332；autoconfig預設empty，FxAccountsConfig.sys.mjs約268在無URL時return，不稱必然會fetch config。保留existing單一控制與所有原Goal，未選擇新增endpoint禁令／改為多開關／retire功能或改remote-cleanup安全策略；仍待沿既有gate補齊驗收依據。
- **UNKNOWN／metadata：**只改status／last_updated並追加本段，保留f78d原本文；原無patch_created／security_audit，不匯入sibling Jan03。未改source／JSON／template／policy、未build或runtime test；實際profile、warm credentials、pending operations、SendTab／Monitor及network結果尚未驗收，不冒充完整FxAccounts／Sync shutdown PASS。
