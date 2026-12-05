---
number: 103
directory: build
module: preferences
status: patch_created
patch_file: 103-preferences.patch
last_updated: 2026-12-03T03:09:07+08:00
patch_created: 2026-03-18
---

# 103-build-preferences

## Conclusion

- Patch: 103-preferences.patch
- Prefs: none
- Auto-copies `prefs-template.js` to new profiles as `prefs.js` on first launch. Inserts logic in `Preferences::ReadSavedPrefs()` to detect missing prefs.js, then copies from `<exe_dir>/prefs-template.js`.

## Changelog

### 2026-12-03 - 結案為 patch_created（確認 ESR 153 apply-check 通過且 prefs-template 已重新生成）

- 確認 `103-preferences.patch`（`Preferences::ReadSavedPrefs()` 自動複製 `prefs-template.js`）通過 ESR 153 `git apply --check`，且 `scripts/generate_prefs.py` 已對齊 `firefox-esr-153.x` 並重新生成 `100-custom/prefs-template.js`（334 項 prefs）。
- 原檔備份於 `.trash/scripts-esr153-20261203/`；實際首次啟動自動複製 `prefs.js` 留待整合與 build 後 live test 驗證。

### 2026-03-18 - Split patch: removed telemetry-default hunks

- Telemetry `TelemetryPrefValue()` hunks moved to `124-toolkit-telemetry-default.patch` (was duplicated)
- This patch now only contains the prefs-template auto-copy logic (ReadSavedPrefs hunk)

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／歷史：**保留最新b8cee0544f8的March18分拆本文與Changelog；目前103 artifact只有ReadSavedPrefs copy hunk，不恢復舊TelemetryPrefValue重複效果。歷史124 telemetry名對應目前實際追蹤的 `142-toolkit/142-toolkit-telemetry-default.patch`，不建立第二個owner。
- **153整合：**`modules/libpref/Preferences.cpp:4660+` 等於HEAD，直接解析profile prefs.js，沒有template hook；forward scoped cached apply-check=0、reverse=1。固定140 commit亦無hook，不能把patched working140混成fixed baseline或稱153新移除。依handbook schema的patch_created=file exists且applied，改audit_pending，不以機械可套用或runtime未知替代整合證據。
- **契約資格：**artifact在prefs.js缺失時，從NS_GRE_DIR下找prefs-template.js，CopyTo(profileParent,prefs.js)後走native open；已有prefs.js不覆寫，失敗非fatal。`toolkit/xre/nsXREDirProvider.cpp:390–397` 區分mGREDir與mGREBinDir，故原exe-dir用語不代表所有平台實際部署位置。沒有first-ever marker；缺檔可再次觸發，不保證任意copy失敗後都可重試或是每次啟動強制套用。
- **邊界／UNKNOWN：**generate_prefs.py仍只部署firefox-esr-140.9（另有100-prefs-template audit_pending），153產物／GRE topology／new-profile載入仍未驗收；不自行重設portable/profile架構，不聲稱目前build壞掉。只追加本段及status／last_updated，保留原文，原記錄無patch_created／security_audit日期故不新增；未改source／patch／pref／policy、未build或runtime test。
