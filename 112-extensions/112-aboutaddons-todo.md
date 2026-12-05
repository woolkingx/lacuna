---
number: 112
directory: extensions
module: aboutaddons
status: patch_created
patch_file: 112-aboutaddons.patch
last_updated: 2026-12-03T04:06:42+08:00
---

# 112-extensions-aboutaddons

## 2026-10-29 AI model-management handoff

`extensions.htmlaboutaddons.local_model_management=false` is declared and locked in the new hardening settings. `ModelHubProvider.refreshAddonCache()` can otherwise call `ModelHub.getOwnerIcon()` for cached models; the shared icon/network guard is in the not-yet-applied [AI hardening patch](../102-browser/102-genai-hardening.patch). This handoff does not change this todo's existing recommendation-fetch goal or claim either patch is integrated; ordinary add-ons remain in scope for preservation.

## Conclusion

- Patch: 112-aboutaddons.patch
- Prefs: 112-aboutaddons-prefs.json
- about:addons Discovery API fetches extension recommendations from Mozilla servers. Patch blocks the Discovery API endpoint to prevent background requests.

### 2026-12-02 - 決策確認並遷移至 recommended-addon-list.mjs、補齊 showPane

- **Owner 決策與 Prefs 補強：** 對照參考專案後，在 `112-extensions/112-aboutaddons-prefs.json` 保留 `patch.extensions.htmlaboutaddons.recommendations.enabled = true`，並補上 `extensions.getAddons.showPane = false`（隱藏 `about:addons` 左側 Recommendations 分頁）。
- **ESR 153 patch 遷移與驗證：** 舊 `toolkit/mozapps/extensions/content/aboutaddons.js` 已由上游拆分為 ES modules，實查整個 `toolkit/mozapps/extensions/` 確認 `toolkit/mozapps/extensions/content/components/recommended-addon-list.mjs`（L111 `_loadCards()`）為 `DiscoveryAPI.getResults()` 唯一 caller。於該處加入原 async 早退 guard，由 scoped `git diff`（`diff --check` 無錯誤）重建 `112-aboutaddons.patch`，隨後以 `git apply -R` 還原 source（SHA256 `59645726f9cb81bf211ad38cb019eed46aff601a6b9e39dd1bcc5274f171ca37` 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/112-aboutaddons-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚未實際套用與生成 `prefs-template.js`，UI/Promise、手動 AMO 搜尋安裝與網路行為仍待後續整合與驗收。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／moved target：**artifact唯一效果是在RecommendedAddonList的async _loadCards()於DiscoveryAPI.getResults前加custom guard；不是改endpoint或全面停用extensions。舊 `toolkit/mozapps/extensions/content/aboutaddons.js` 已不在153 index／實檔，forward及reverse scoped cached apply-check皆=1。缺檔時gitdiff=0不是source clean證據；已讀正確新檔 `toolkit/mozapps/extensions/content/components/recommended-addon-list.mjs:111–125` 並確認等HEAD、仍直接呼叫Discovery。fixed140舊class有此入口但無customguard，patched working140另有guard，不混成baseline。
- **契約／native控制資格：**custom JSON／template246為true，153相關UI source無此reader。`toolkit/mozapps/extensions/content/aboutaddons-utils.mjs:840–897` 顯示browser.discovery.enabled=false只影響client-ID偏好，仍可匿名fetch；extensions.htmlaboutaddons.recommendations.enabled=false的aboutaddons.mjs UI insertion gate，不等於新component的hard guard已存在。保留原async void早退位置；loadCardsIfNeeded的cardsReady及recommended-section finally仍收Promise，不自行換helper return[]或改DiscoveryAPI資料形狀。
- **狀態／UNKNOWN：**改audit_pending，待既有guard的source-first遷移／驗收；不以native UI隱藏宣稱patch已套或觀測到／阻擋全部HTTP。保留f78d原本文及b807僅改marker的歷史，原無patch_created／security_audit日期故不新增；只追加本段及status／last_updated，未改source／patch／pref／policy、未build或runtime test。實際profile／cache／UI activation／network outcome未知，明確使用者搜尋／安裝及其它extension聯網不在本guard結論內。

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。
