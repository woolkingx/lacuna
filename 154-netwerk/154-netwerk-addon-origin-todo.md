---
number: 154
directory: netwerk
module: addon-origin
status: patch_created
patch_file: 154-netwerk-addon-origin.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-12
---

# 154-netwerk-addon-origin

## Conclusion

- Patch: 154-netwerk-addon-origin.patch
- Prefs: 154-netwerk-addon-origin-prefs.json
- Extensions leak unique `moz-extension://<UUID>` in Origin headers, enabling cross-site tracking. Patch adds 4-mode behavior control in `nsHttpChannel::SetOriginHeader()`: mode 0 (null, default) = `Origin: null`; mode 1 (strip) = remove header; mode 2 (keep) = Firefox default; mode 3 (scramble) = random UUID per request. Pref: `network.http.addonOriginBehavior` (uint, default: 0). Covers both existing-header and new-header code paths.

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。

### 2026-12-02 - 決策確認並修復 prefs 格式與 ESR 153 patch

- **決策與 Prefs 修復：** 維持原 4 模式（0=null、1=strip、2=native keep、3=隨機 UUID）與 existing/new header 雙路徑設計。將 `154-netwerk/154-netwerk-addon-origin-prefs.json` 補齊標準 `preferences` 外層包裝（`network.http.addonOriginBehavior: 0`），避免被 `generate_prefs.py` 略過。
- **ESR 153 patch 重建與驗證：** 對齊 `firefox-esr-153.x`（`508788b6f83`）`netwerk/protocol/http/nsHttpChannel.cpp` `SetOriginHeader()`（L11709–11794）與 `(void)` 寫法（取代舊 `Unused <<`），由 scoped `git diff`（`diff --check` 無錯誤）重建 `154-netwerk-addon-origin.patch`，隨後以 `git apply -R` 還原 source（SHA256 `5bf464eeea160ac3c384b2e7485665fa0ab1039b6f92f158e12a76c69984ab79` 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/154-addon-origin-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚未實際套用與 build，4 種模式、redirect／CORS 與實際 HTTP header 行為待後續整合與驗收。

### 2026-03-12 - Initial creation

- Four-mode addon origin header control
- Refactored `shouldNullifyOriginHeader` -> `getPossiblyNullOriginURI` for scheme detection
- Konform reference design

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／四mode雙路徑未套：**153正反check均1，nsHttpChannel.cpp與HEAD一致，仍為shouldNullifyOriginHeader且無custom reader。全部mode0 null/default（含未知值）、1 strip、2 native keep、3 UUID scramble及existing/new header兩路徑完整保留，依exists-and-applied改audit_pending，不以native部分null行為替代其餘modes。
- **型別／projection：**artifact兩處直接Preferences::GetUint(network.http.addonOriginBehavior,0u)，不是依賴StaticPrefList新增定義；flat JSON scalar0被generate_prefs.py的preferences-wrapper讀法略過，template無key。若reader套用可fallback0，但153沒有reader，不能把fallback或pref parity當已實現。不自行新增StaticPref、改enum或只保留mode0。
- **Nullable／policy差異：**helper改為already_AddRefed<nsIURI>不只是rename：URI parse失敗由原false變nullptr，可能導致原先未改header變null；existing path在native-null後仍可能重解析original existingHeader，mode3可再寫隨機moz-extension origin，而mode2保留native已null的結果；new path在mode3後仍可能經later policy變null。這是既有artifact語義／未決契約，未藉review修補或聲稱與native全等。UUID為每次hook計算GenerateUUID並release-assert格式，未runtime證明per-request／redirect序列。
- **邊界／保全：**native SystemPrincipal／URI-null／sendOriginHeader／GET／CORS等exits仍在，不宣稱所有HTTP／headers皆受控，header能力不是實際traffic。固定三人及parent核對後audit_pending；保留f78完整原Goal／body／patch_created:2026-03-12，不發明security_audit，fixed140原snapshot與patched工作狀態分開。未改source／artifact／JSON／template／sibling，未apply／build／runtime tests；後續仍需全部四mode與雙路徑整合／驗收，不縮Goal或新增extension封鎖policy。
