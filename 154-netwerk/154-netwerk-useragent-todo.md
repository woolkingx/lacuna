---
number: 154
directory: netwerk
module: useragent
status: patch_created
patch_file: 154-netwerk-useragent.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-12
---

# 154-netwerk-useragent

## Conclusion

- Patch: 154-netwerk-useragent.patch
- Prefs: none (compile-time only)
- Prevents rebranded app name from leaking in User-Agent string. Two changes in `nsHttpHandler.cpp`: (1) define `UA_SPARE_PLATFORM` unconditionally (not just Windows), (2) force `isFirefox = true` to always emit "Firefox/x.y" and suppress custom app name. No runtime pref; UA string built once at startup.

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。

### 2026-12-02 - 決策確認維持原設計並依 ESR 153 重建 patch

- **決策：** 維持原純編譯期修改（`Prefs: none`）：在 `netwerk/protocol/http/nsHttpHandler.cpp` 全平台定義 `UA_SPARE_PLATFORM` 並強制 `bool isFirefox = true;`（對照參考專案確認比單純改 `MOZ_APP_UA_NAME` 更完整，且不需啟用全域 RFP）。
- **ESR 153 patch 重建與驗證：** 對 `firefox-esr-153.x`（`508788b6f83`）`netwerk/protocol/http/nsHttpHandler.cpp` 由 scoped `git diff`（`diff --check` 無錯誤）重建 `154-netwerk-useragent.patch`（對齊 ESR 153 blob index 與行號），隨後以 `git apply -R` 還原 source（SHA256 `7868ed79073ebb741ffce174d6962d8f431a40779ce8e839b52ad13db530070e` 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/154-useragent-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚未實際套用與 build，實際 HTTP/JS UA 輸出仍待後續整合與驗收。

### 2026-03-12 - Initial creation

- Two compile-time changes in nsHttpHandler.cpp

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／兩效果未套：**forward check0／reverse1、nsHttpHandler.cpp與HEAD一致。119–122仍只在XP_WIN定義UA_SPARE_PLATFORM；1069仍依mAppName.EqualsLiteral(Firefox)，1075+非Firefox追加custom app token。原要求所有平台unconditional macro及isFirefox=true兩效果都保留，依exists-and-applied改audit_pending；目前app名字碰巧Firefox不代替all-rebrand Goal。
- **效果／precedence：**macro只略過optional platform token，不等於移除mOscpu／device／所有OS資訊；isFirefox=true於default builder可保留既有mCompatFirefox版本token並避custom app段，不另換字串／pref／policy。實體getter:999+先RFP spoof（符合條件），再global override，再dirty BuildUserAgent；不是override比RFP優先，也不能把RFP視為兩compile效果已套。
- **Lifecycle／scope：**dirty setters:1224/1316/1322/1340可觸發重建，所以原once-at-startup文字不能當不可變性證據；原body保留並註明。這是UA構建／caller能力，不證明所有HTTP／JS／manual override等contexts均無rebrand洩漏或實際traffic。完整原防洩漏目標保留，未自行縮成僅當前命名或擴為全指紋policy。
- **保全／狀態：**固定三人及parent核對後audit_pending；保留f78完整body／Goal／patch_created:2026-03-12，compile-only無新runtime knob，不發明security_audit。fixed140 git snapshot nativeconditional與patched工作狀態分開；未改source／artifact／prefs／sibling，未apply／build／runtime tests。仍待兩效果all-platform／rebrand整合與授權驗收。
