---
number: 142
directory: toolkit
module: pingsender
status: patch_created
patch_file: 142-toolkit-pingsender.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-12
---

# 124-toolkit-pingsender

## Conclusion

- Patch: 124-toolkit-pingsender.patch
- Prefs: 124-toolkit-pingsender-prefs.json
- Pingsender is a standalone executable spawned after browser shutdown to POST telemetry to Mozilla. No UI, no user action, pure background behavior. Three-layer defense: (1) runtime pref guard on `runPingSender()`, (2) build system removal from `DIRS`, (3) packaging removal from 4 installer manifests. Pref: `patch.telemetry.pingsender.enabled` (default: false). 6 files modified.

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。

### 2026-12-02 - 決策確認並修復 prefs 格式與 ESR 153 patch

- **決策與 Prefs 修復：** 維持原三層防禦（runtime `runPingSender()` + `moz.build` DIRS + 四個 packaging/artifact 清單）。將 `142-toolkit/142-toolkit-pingsender-prefs.json` 由 flat root 補齊標準 `preferences` 外層包裝（`description`、`category`、`directory`、`preferences`），確保 `generate_prefs.py` 不再略過 `patch.telemetry.pingsender.enabled = true`。
- **ESR 153 patch 重建與驗證：** 其餘 5 檔對 `firefox-esr-153.x`（`508788b6f83`）可直接套用；僅 `toolkit/components/telemetry/moz.build` 對齊 ESR 153 新上下文（`DEFINES["MOZ_APP_VERSION"]`）移除 `DIRS = ["pingsender"]`。由 6 檔 scoped `git diff`（`diff --check` 無錯誤）重建 `142-toolkit-pingsender.patch`，隨後以 `git apply -R` 還原全部 6 支 source（SHA256 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/142-pingsender-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚未實際套用與生成 `prefs-template.js`，build、package 與 runtime/backgroundtask 行為仍待後續整合與驗收。

### 2026-03-12 - Initial creation

- Three-layer defense: runtime guard + build removal + packaging removal

### 2026-05-24 - Migrated from 124-toolkit/ to 142-toolkit/

- Directory collision cleanup (handbook topology debt). Patch file renamed `124-toolkit-pingsender.patch` → `142-toolkit-pingsender.patch`; YAML number 124 → 142.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／完整六檔未套：**實體142-toolkit-pingsender.patch保留runtime guard、build DIRS removal及四個packaging／artifact target的全部效果。153 aggregate forward=1／reverse=1；分檔forward五檔0，唯toolkit/components/telemetry/moz.build為1（COMPILE_ENVIRONMENT context已變），reverse六檔全部1。六targets與HEAD一致，DIRS:9–11仍含pingsender。依schema exists-and-applied，改audit_pending；不將五檔可套當整體完成，不把build內容仍在誤說上游已移除。
- **真實值／pipeline／polarity：**JSON為flat root的patch.telemetry.pingsender.enabled.value=true，與原body的default:false文字不一致；generate_prefs.py:53–55只讀preferences wrapper，現JSON被略過，template也無此key。authored guard為getBoolPref(key,true)，true throw阻斷、false放行；缺key時fallback亦true，但153根本未套reader。保留原text及實體true，不自行翻值／重寫預設政策，也不只以加pref替代三層Goal。
- **四個target的真實角色：**MacOS-files.in／package-manifest.in仍有standalone entry；shared.nsh:1398–1418為PushFilesToCheck的file-in-use清單，不是單獨shipping保證；artifacts.py的Linux／Mac兩筆是CI artifact extraction patterns。共四target／五entries全部保留，不把移除任一清單當整體無binary／無network證明。
- **Runtime契約／歷史界線：**TelemetrySend.sys.mjs:1694+仍可spawn standalone pingsender或Nimbus選browser --backgroundtask pingsender；後者在fixed140亦有，非153新bypass。C++main:193–223接受URL/path pairs並Send；BackgroundTask_pingsender以allowlisted endpoint讀檔sendStandalonePing。這是能力／caller證據，沒有觀察實際traffic。entry guard若套用且true會先阻斷兩分支，僅移除standalone packaging不能代替它；native sending／shutdown／testing flags只是額外gates，不閉合未套的custom／build／packaging效果。
- **狀態／保全：**固定三人及parent核對後改audit_pending，保留f78d舊124完整body／Goal及cd420 May24 migration、patch_created:2026-03-12，不發明security_audit。fixed140 unpatched與working140 reverse可套分開。未改source／artifact／JSON／template／sibling，未apply／build／runtime tests；後續需完整三層整合／pipeline與受授權驗收，不能縮成pref-only或自行新增封鎖政策。
