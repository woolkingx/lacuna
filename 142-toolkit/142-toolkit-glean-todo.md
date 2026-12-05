---
number: 142
directory: toolkit
module: glean
status: patch_created
patch_file: 142-toolkit-glean.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-12
---

# 124-toolkit-glean

## Conclusion

- Patch: 124-toolkit-glean.patch
- Prefs: none (compile-time only)
- Glean telemetry upload enabled by default in official Firefox builds. Patch unconditionally enables `glean_disable_upload` Rust feature flag in `gkrust-features.mozbuild`, disabling upload at compile time regardless of `MOZILLA_OFFICIAL`. Requires full rebuild.

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。

### 2026-12-02 - 決策確認並堵死 viaduct_uploader.rs 例外（選項 B）

- **Owner 決策：** 維持 `Prefs: none`（與 `142-datareporting-prefs.json` 分層），除了在 `toolkit/library/rust/gkrust-features.mozbuild` 無條件啟用 `glean_disable_upload` 外，一併在 `toolkit/components/glean/src/init/viaduct_uploader.rs` 加入早退 guard：只要編譯啟用 `cfg!(feature = "disable_upload")`，一律回傳 `UploadResult::http_status(200)`，堵掉原 `X-Debug-ID`（`debug_tagged`）與 `localhost_port > 0` 繞過條件。
- **ESR 153 patch 重建與驗證：** 對 `firefox-esr-153.x`（`508788b6f83`）兩支 source 由 scoped `git diff`（`diff --check` 無錯誤）重建 `142-toolkit-glean.patch`，隨後以 `git apply -R` 還原兩支 source（SHA256 一致）並通過 `git apply --check`（exit 0）。原檔備份於 `.trash/142-glean-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；尚未實際套用與 full rebuild，Cargo feature resolution 與實際 runtime/wire 行為待後續整合與驗收。

### 2026-03-12 - Initial creation

- Comment out `MOZILLA_OFFICIAL` conditional, make `glean_disable_upload` unconditional

### 2026-05-24 - Migrated from 124-toolkit/ to 142-toolkit/

- Directory collision cleanup (handbook topology debt). Patch file renamed `124-toolkit-glean.patch` → `142-toolkit-glean.patch`; YAML number 124 → 142.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／可套未套：**實體artifact為142-toolkit-glean.patch，完整保留unconditional glean_disable_upload效果。153正向check=0／反向=1，gkrust-features.mozbuild:60–61與HEAD一致，仍受if not MOZILLA_OFFICIAL限制。schema.html:141的patch_created要求exists **and applied**，所以改audit_pending；機械可用不等於整合完成。
- **完整Goal／build graph：**不能以native unofficial分支已有feature、pref false或未build為由代替regardless-MOZILLA_OFFICIAL的原全部目標。toolkit/library/rust/moz.build:5–7讀feature list並建立gkrust；list末端加gkrust-shared/ prefix，root Cargo依賴shared，shared/Cargo.toml:161轉至fog_control/disable_upload，toolkit/components/glean/Cargo.toml:26–30定義該feature且明載保留collection。此鏈支持原artifact機制，但尚未使official／unofficial兩模式都無條件取feature。
- **Feature語義界線：**FOG desktop init使用ViaductUploader；viaduct_uploader.rs:46–60在negative localhost_port，或port0／無X-Debug-ID且feature enabled時fake200，positive port／debug-tag例外140已有。不是停止local recording、所有SDK或所有transport的全域證明。Standalone CrashReporter自身SDK／uploader、Android test-init uploader=None與正常Kotlin SDK是不同入口，不藉本列追加平台／manual-debug policy或冒稱全受gkrust feature保護。
- **歷史保全：**fixed140仍conditional、working140已有unconditional效果，分開比較；f78d舊124完整Goal／body與cd420ffebba之May24 topology migration均保留，title／legacy Patch字樣不清洗，實體artifact相對舊124只多branding comment變更。保留patch_created:2026-03-12，不因changelog日期發明security_audit。
- **狀態／下一步：**固定三人及parent核對後記audit_pending，未完成的是153 source integration及原需full rebuild的後續驗收，不縮減原兩模式Goal。沒有改source／artifact／prefs／sibling，沒有apply、build或runtime tests；本輪只校正metadata與factual註解，不授權自行修feature／SDK行為。
