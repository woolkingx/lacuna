---
number: 121
directory: media
module: gmp
status: patch_created
patch_file: 121-gmp.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-01-11
security_audit: 2026-01-03
---

# 121-media-gmp

## Conclusion

- Patch: 121-gmp.patch
- Prefs: none
- GMP (Gecko Media Plugins) auto-downloads Widevine/OpenH264 from Mozilla/Google servers at startup and on timer. Native prefs can disable entirely, but patch adds granular control: users can keep DRM enabled locally while blocking network updates. Three user modes: strict privacy (all off, default), local DRM (no updates), full DRM (updates enabled).

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。

### 2026-12-02 - 決策確認並依 ESR 153 重建 patch（待後續實測）

- **決策與 Prefs：** 維持原三模式（strict 預設全關／local DRM／full DRM）與 `GMPInstallManager.sys.mjs` `checkForAddons()` 的 `{ usedFallback: true, addons: [] }` 早退契約。實際 prefs owner 為 `121-media/121-media-prefs.json`（`patch.media.gmp.enabled = true`，native EME／GMP／update 預設 `false`），維持不變。
- **ESR 153 patch 重建與驗證：** 對 `firefox-esr-153.x`（`508788b6f83`）`toolkit/modules/GMPInstallManager.sys.mjs` 暫時套用並由 scoped `git diff`（`diff --check` 無錯誤）重建 `121-gmp.patch`（對齊 ESR 153 blob index 與行號），隨後以 `git apply -R` 還原 source（SHA256 `dfb5d8ef9c43d5f37ba825ca1aaf27366a2fb505b776410cde063cbbfb5869a6` 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/121-gmp-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚未實際套用與 build，三模式（strict／local DRM／full DRM）、實際 CDM 與網路行為待後續整合後實測驗收。

### 2026-01-11 - Patch created

- Audit: automatic background downloads violate user-click principle
- Strategy: pref-gated network control in GMPProvider/GMPInstallManager
- Priority: MEDIUM-LOW (native prefs provide basic protection)

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／實際artifact與data：**121-gmp.patch只有toolkit/modules/GMPInstallManager.sys.mjs的checkForAddons一hunk，沒有獨立GMPProvider hunk；原changelog提兩module的策略不等於兩檔皆已修改。actual data owner是121-media-prefs.json（不是不存在的gmp-prefs），custom patch.media.gmp.enabled=true／template342一致，native EME／GMP／update是原all-off配置；三mode是原設計目標，不是已交付／測過三套profile。
- **應用／return contract：**153 Manager source等於HEAD、283–295沒有custom guard；parent重證及main更正後的exact cached forward check=0、reverse=1，不把可套當已套。artifact在已有_deferred busy-call validation後、建立deferred／取URL／metadata及374的Chromium adjustment之前早退，保持原validation。async回{usedFallback:true, addons:[]}與緊接native update-disabled branch同shape，GMPProvider.sys.mjs:430的res.addons.find、Manager:592的destructure/filter均可消費；不是已讀fallback dump或有可用CDM的證據。Manager約593仍會updateLastCheck，不承諾此mock為零本機副作用／立即切換mode，也不承諾取消已在flight的舊請求。
- **native與三mode保留：**正確native key是media.gmp-manager.updateEnabled（GMPUtils.sys.mjs:188），不是extensions.update.enabled。其false已在Manager:290先return，不能宣稱開DRM必然繞過它去Chromium；但custom獨立block在native updates被允許時仍有原作用，不能以strict預設全關替代／retire它或其餘兩mode。Provider:570的EME/timer flow仍經central check。local DRM需實際有效installed CDM及native啟用條件；full DRM需custom=false、native updates允許及plugin啟用。保留全停用／本機不更新／完整更新三目標與所有既有值，不另造preset、下載CDM或聲稱license／所有OS network皆被封鎖。
- **狀態／日期／UNKNOWN：**fixed140的checkForAddons亦未加custom、working patched140另有，不稱upstream153移除。依schema exists且applied改audit_pending，保留f78d完整原本文／changelog、patch_created:2026-01-11與security_audit:2026-01-03，後者不冒充153新audit。只改status／last_updated並追加本段；JS-only無103 StaticPrefs依賴。未改source／patch／pref／policy、未apply/build/runtime test，三mode實際部署、local CDM可用性與傳輸仍未驗收。
