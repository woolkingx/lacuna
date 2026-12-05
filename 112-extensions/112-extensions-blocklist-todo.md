---
number: 112
directory: extensions
module: blocklist
status: patch_created
patch_file: 112-extensions-blocklist.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-13
---

# 112-extensions-blocklist

## 2026-10-29 Shared RS attachment 關聯待辦

- `Blocklist.sys.mjs` 的 MLBF 資料路徑使用 RS `attachments.download()` 與 local fallback；134 attachment master guard 已回退；若將來重啟，可能令取得走既有 local/stale fallback 或錯誤。需由本 blocklist owner 核對現有 filter／stashes、fallback 與安全資料更新中斷的影響。
- 不把本 note 當作已保有最新 blocklist，也不改原 blocklist 決策、清除資料或宣驗收；維持 `audit_pending`。

## Conclusion

- Patch: 112-extensions-blocklist.patch
- Prefs: 112-extensions-blocklist-prefs.json
- MLBF (Multi-Level Bloom Filter) lets Mozilla silently block extensions via RemoteSettings background sync. Dual-layer patch: Layer 1 disables entire blocklist mechanism in `_init()`, Layer 2 blocks MLBF remote downloads in `_fetchMLBF()`. Local bundled dump still provides basic protection. Single pref `patch.extensions.blocklist.enabled` controls both layers.

## Patch Details

- File: `toolkit/mozapps/extensions/Blocklist.sys.mjs`
- Hunk 1: `_fetchMLBF()` -- return cached data instead of fetching remote MLBF
- Hunk 2: `_init()` -- force `extensions.blocklist.enabled = false`

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。

### 2026-12-02 - 決策確認維持雙層停用並依 ESR 153 重建 patch

- **Owner 決策：** 確認原始目標為停用 blocklist 的聯網與檢查機制（包含 `_init()` 寫入 `extensions.blocklist.enabled = false` 與 `_fetchMLBF()` 早退），同時不限制使用者自行安裝擴充套件；原歷史文字所提之 local bundled dump 保護隨整體 blocklist 停用一併不啟用（釐清歷史矛盾）。
- **Prefs：** `112-extensions/112-extensions-blocklist-prefs.json` 維持 `patch.extensions.blocklist.enabled = true` 不變。
- **ESR 153 patch 重建與驗證：** 對 `firefox-esr-153.x`（`508788b6f83`）`toolkit/mozapps/extensions/Blocklist.sys.mjs` 由 scoped `git diff`（`diff --check` 無錯誤）重建 `112-extensions-blocklist.patch`（對齊 ESR 153 blob index 與行號），隨後以 `git apply -R` 還原 source（SHA256 `57c0ff8de01e28367f41d347dda2f414f38bb7a9bfa7de944c638fc426feeb92` 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/112-blocklist-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚未實際套用與 build，runtime 與手動擴充套件安裝／管理行為仍待後續整合與驗收。

### 2026-03-13 (2) - Dual-layer master switch

- Renamed pref: `patch.extensions.blocklist.remote.enabled` -> `patch.extensions.blocklist.enabled`
- Added Layer 1 in `_init()` for full blocklist disable
- Kept Layer 2 in `_fetchMLBF()` as defense-in-depth

### 2026-03-13 (1) - Initial single-layer implementation

- MLBF fetch guard in `_fetchMLBF()`

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／兩效果均保留：**原165c0b57545雙layer決策仍是_fetchMLBF回cached hard／soft結構，以及_init在custom true時寫native extensions.blocklist.enabled=false，不能刪任一layer來宣稱完成。JSON／template252 custom true一致。153 `toolkit/mozapps/extensions/Blocklist.sys.mjs` 等於HEAD，兩guard皆無；forward scoped cached apply-check=0、reverse=1。fixed140 base亦無custom效果，patched working140另有，不稱153新移除。
- **契約／local dump宣稱缺口：**目前_fetchMLBF約1015–1044仍回{mlbf,mlbfSoftBlocks}，artifact wrapper形狀相容；cache/null不等於從disk讀過dump。_getMLBFData約976–1000的attachment fallbackToDump:true會被earlyreturn跳過；且master=false時_updateMLBF約1055–1060先清除MLBF／soft／stashes，再直接return，MLBF getState/getEntry約1255+無entry時為not-blocked。故原local bundled basic protection不能當作已成立，更不能用其它簽章／安全機制冒充此MLBF保護。
- **狀態與owner邊界：**改audit_pending，具體未完成是153兩guard整合及原雙layer／local保護宣稱需owner釐清。_init的setBoolPref是單向寫native user pref，custom false不自動恢復native true；不自行補restore／翻值／選擇安全posture。此artifact是JS Services.prefs讀寫，不需103 StaticPrefs group或C++ YAML宣告，domain誤帶的依賴已撤回；亦不擴成全部RemoteSettings audit。
- **保留／UNKNOWN：**保留f78d原本文／Changelog及patch_created:2026-03-13，原無security_audit不新增，只追加本段及status／last_updated。未改source／patch／pref／policy、未build或runtime test；profile native值／cache／dump／實際同步及保護outcome未知，不以可套用、null wrapper或關閉整個機制當成功保留本機保護的證據。
