---
number: 110
directory: dom
module: sendbeacon
status: patch_created
patch_file: 110-dom-sendbeacon.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-12
---

# 144-dom-sendbeacon

## Conclusion

- Patch: 144-dom-sendbeacon.patch
- Prefs: 144-dom-sendbeacon-prefs.json
- `Navigator.sendBeacon()` sends analytics/telemetry data automatically (no user action). Patch inserts StaticPrefs guard in `SendBeaconInternal()` (Navigator.cpp) that returns `true` without opening any network connection. JS caller sees success; no data leaves the browser. Pref: `patch.dom.sendbeacon.enabled` (default: false). Also adds pref definition to StaticPrefList.yaml.

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。

### 2026-12-02 - ESR 153 patch 已依 source diff 重建（待批次套用與 103 整合）

- **舊 patch 與參考專案對照：** 沿用原 `110-dom-sendbeacon.patch`（參考 Konform `bug1961408-mock-sendbeacon.patch`）在 `SendBeaconInternal()` 返回 mock `true` 的防護邏輯；`110-dom-sendbeacon-prefs.json` 維持 `patch.dom.sendbeacon.enabled = true`（`110-beacon-prefs.json` 的原生 `beacon.enabled = false` 另層維持）。
- **ESR 153 patch 重建與驗證：** 對照 `firefox-esr-153.x`（`508788b6f83`）`dom/base/Navigator.cpp` 的實際 include 順序（`BatteryManager.h` 前移、新增 `StaticPtr.h`）與 `SendBeaconInternal()`（L1354–1359，位於 `nsIClassOfService::Background` 之後、`NS_LOADGROUP_CONTRACTID` 之前），從 scoped `git diff`（`diff --check` 無錯誤）重建 `110-dom/110-dom-sendbeacon.patch`。隨後以 `git apply -R` 還原 `Navigator.cpp`（SHA256 `ce1d0a47c93fe027bafba7caa47f79426374eb9b99b33b898e00c1374bfef16a` 一致）並通過 `git apply --check`（exit 0）。原檔案備份於 `.trash/sendbeacon-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 本項維持 `audit_pending`；尚未實際套用至 source（待批次整合），編譯期依賴 `103-staticpreflist`／`103-moz-build` 提供 `StaticPrefs_patch.h`，且 build、effective prefs 與 runtime/JS 行為仍未驗收。

### 2026-03-12 - Initial creation (Konform integration)

- Reference: Konform `bug1961408-mock-sendbeacon.patch`
- Insertion point: after class-of-service setup in `SendBeaconInternal()`

### 2026-05-24 - Migrated from 144-dom/ to 110-dom/

- Directory collision cleanup (handbook topology debt). Patch file renamed `144-dom-sendbeacon.patch` → `110-dom-sendbeacon.patch`; YAML number 144 → 110.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／機械結果：**153 `dom/base/Navigator.cpp` 等於HEAD，沒有StaticPrefs_patch.h include／custom guard。forward及reverse scoped cached apply-check皆=1；verbose定位舊include hunk36的順序不同（BatteryManager已前移，StaticPtr插於privacy與StorageAccess間），不是API消失。不能沿用其它項forward PASS，也未使用reject／fuzz猜套。fixed140 base亦無此custom效果，不將patched working140當作baseline或稱153新移除。
- **保留原效果與限制：**artifact在class-of-service設定後、loadgroup／AsyncOpen前，以custom true回覆mock success；153約1354／1366仍見正常anchor。URL／body／channel驗證在前，無效呼叫仍可有原生錯誤，不改成所有呼叫無條件成功。此API可由網站script無gesture呼叫，不表示Gecko自己會自動發送所有分析／telemetry，更不證明其它API或網站fallback流量為零。
- **實際values／依賴：**JSON／template custom patch.dom.sendbeacon.enabled=true；legacy beacon.enabled=false仍經Navigator.webidl289控制binding exposure。隱藏API不能當作保留JS caller且回覆成功的證據，不自行翻flag。103-staticpreflist兩宣告及moz.build group亦未整合、已各自audit_pending；本Navigator artifact並未同時新增YAML，原本文的default:false／144名稱／also-adds宣告是歷史敘述，今日資格以實際110 artifacts、true值與103 owning scope為準，不恢復重複hunk。
- **狀態／UNKNOWN：**依schema的exists且applied及上述具體未完成整合，改audit_pending；保留最新cd420ffebba原本文／Changelog與patch_created:2026-03-12，原無security_audit不新增。只追加本段及status／last_updated，未修source／patch／pref／policy、未build或runtime test；實際153package／new realm／JS response／channel行為未驗收，不以nativeAPI關閉縮減mock-success原目標。
