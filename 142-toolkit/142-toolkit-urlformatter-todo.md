---
number: 142
directory: toolkit
module: urlformatter
status: patch_created
patch_file: 142-toolkit-urlformatter.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-12
---

# 124-toolkit-urlformatter

## Conclusion

- Patch: 124-toolkit-urlformatter.patch
- Prefs: 124-toolkit-urlformatter-prefs.json
- Firefox embeds system fingerprinting data (OS version, CPU, RAM, channel, region, build ID) into URL template variables (`%OS_VERSION%`, `%SYSTEM_CAPABILITIES%`, etc.) for all outgoing service requests. Patch neutralizes 15 template variables across URLFormatter.sys.mjs (8 guards) and UpdateUtils.sys.mjs (7 guards) to return generic values. Pref: `patch.privacy.urlformatter.enabled` (default: false).

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。

### 2026-12-02 - 決策確認並補強 APPBUILDID / BUILD_ID（選項 B）

- **Owner 決策：** 維持不改 `LOCALE`（已固定 `en-US`）與 `VERSION`（保留支援連結相容性）；新增 `APPBUILDID`（`URLFormatter.sys.mjs`）與 `BUILD_ID`（`UpdateUtils.sys.mjs`）在 `patch.privacy.urlformatter.enabled = true`（預設／缺省）時回傳 `""`，與 `PLATFORMBUILDID` 對齊，避免個人編譯時間戳外洩。總計 17 個插入點（URLFormatter 9、UpdateUtils 8）。
- **Prefs：** `142-toolkit-urlformatter-prefs.json` 維持 `patch.privacy.urlformatter.enabled = true` 不變。
- **ESR 153 patch 重建與驗證：** 對 `firefox-esr-153.x`（`508788b6f83`）兩支 source 由 scoped `git diff`（`diff --check` 無錯誤）重建 `142-toolkit-urlformatter.patch`，隨後以 `git apply -R` 還原兩支 source（SHA256 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/142-urlformatter-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚未實際套用，build 與 runtime 行為待後續整合與驗收。

### 2026-03-12 - Initial creation

- 15 pref guard insertion points across 2 files
- Neutralized variables: OS_VERSION, OS, CHANNEL, DISTRIBUTION, DISTRIBUTION_VERSION, PLATFORMBUILDID, REGION, SYSTEM_CAPABILITIES

### 2026-05-24 - Migrated from 124-toolkit/ to 142-toolkit/

- Directory collision cleanup (handbook topology debt). Patch file renamed `124-toolkit-urlformatter.patch` → `142-toolkit-urlformatter.patch`; YAML number 124 → 142.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／未套：**15個guard insertion points（不是15個unique變數）完整實讀：URLFormatter 8、UpdateUtils 7。153兩targets與HEAD一致且無hooks，forward check0／reverse1，exists-and-applied未滿，改audit_pending。JSON／template:58的pref實為true，artifact true時保護、false走native；原body default:false文字保留但不能反向套用其語義／翻值。
- **全效果／原值：**URLFormatter的OSVersion=encoded default、distribution={id/version:default}、REGION=ZZ、PLATFORMBUILDID空、OS=Linux、CHANNEL=esr、兩distribution tokens=default；UpdateUtils的channel=esr、distribution兩tokens及helper=default、memory／instruction=unknown、OSVersion=encoded Linux 6.12.1-1。全8+7保留，不只檢一個getter。SYSTEM_CAPABILITIES仍組ISET:unknown,MEM:unknown，不是空字串。
- **未閉合的描述／lifecycle：**JSON提LOCALE／VERSION，但artifact未guard它們；APPBUILDID／ABI等仍native，不能將15points等同所有fingerprint／all service requests已去識別。原廣目標及描述保留，coverage落差維持未決，不自行新增變數、generic值或縮減Goal。多處lazy getter只在first evaluation讀flag，不保證hot-toggle即時收回既有cached value；屬既有設計界線，未冒稱全部動態模式PASS。
- **能力／ownership：**formatURL與UpdateUtils.formatUpdateURL為字串代換，不自行證明實際HTTP／traffic。Update compile-off並不移除URLFormatter其他service／manual consumers；不能以updater停用代替整份兩檔Goal，也不擴為封鎖所有URI／SDK的政策。fixed140同型helpers與working140 patched狀態分開，未把既有scope限制說成153新漏。
- **保全／狀態：**固定三人及parent核對後audit_pending；保留f78舊124完整body及cd420 May24 migration、patch_created:2026-03-12，不發明security_audit。只改status／last_updated並追加註解；未改source／artifact／JSON／template／sibling，未apply／build／runtime tests。後續仍需全15points／兩模式整合與廣描述coverage澄清，不因機械可套宣告完成。
