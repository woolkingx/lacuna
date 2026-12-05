---
number: 103
directory: build
module: staticpreflist
status: patch_created
patch_file: 103-staticpreflist.patch
last_updated: 2026-12-03T04:06:42+08:00
---

# 103-build-staticpreflist

## Conclusion

- Patch: 103-staticpreflist.patch
- Prefs: none
- StaticPrefList.yaml modifications for compile-time pref defaults. Moved from 100-custom/ during 2026-03-13 reorganization.

### 2026-12-02 - 決策確認並重建 ESR 153 patch（與 `103-moz-build` 成對同步）

- **決策與跨模組配對：** 與 `103-build/103-moz-build-todo.md` 同步處理；維持僅宣告目前全 repo 唯二 C++ `StaticPrefs::patch_*` consumer（`patch.privacy.font.echo.enabled` 對應 `113-gfx-font-echo.patch`，`patch.dom.sendbeacon.enabled` 對應 `110-dom-sendbeacon.patch`），均為 `bool`、`value: true`、`mirror: always`；JS-only `patch.*` 不進 YAML。`Prefs: none`（各自預設值由 `113-gfx-font-echo-prefs.json` 與 `110-dom-sendbeacon-prefs.json` 擁有）。
- **Patch 重建與驗證：** 修正原 `103-staticpreflist.patch` 內過時註解（將 `false = echo active / mock no-op` 改為 `true = 防護開啟`、`false = normal` 以對齊 `value: true` 語義），對 `firefox-esr-153.x`（`508788b6f83`）`modules/libpref/init/StaticPrefList.yaml` 由 scoped `git diff` 重建 patch，隨後以 `git apply -R` 還原 source 並通過 `git apply --check`。原檔備份於 `.trash/103-build-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；須與 `103-moz-build.patch` 一起在批次整合階段套用，生成 `StaticPrefs_patch.h` 與實際 build／runtime 行為待後續驗收。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**artifact只宣告patch.privacy.font.echo.enabled與patch.dom.sendbeacon.enabled，均bool／value:true／mirror:always，保留兩項而不加入JS-only prefs。153 `modules/libpref/init/StaticPrefList.yaml` 等於HEAD，兩項皆無，對應moz.build patch group也未整合；forward scoped cached apply-check=0、reverse=1。固定140 commit亦無宣告，不能以patched working140冒充baseline或稱153新移除。
- **語意／既有決策：**native YAML約71明載always保持mirror與pref同步；此處是編譯入預設及getter準備，不是immutable runtime開關。實際目前consumer artifacts與JSON／template均以true啟用既有防護：Navigator mock success；font三個files／branches為固定list、local() echo fallback及FontFaceSet::Check真回覆，合計含Navigator四個consumer files。font polarity歷史041f58f4fec亦明確true=defense；103 artifact仍寫false=防護／true=normal的註解已過時，不據此反轉value或自創policy，也不把artifact consumer寫成153已套用source。
- **狀態／UNKNOWN：**依handbook patch_created=exists且applied改audit_pending，需協調既有group／YAML／consumer整合，不宣稱目前build已壞。parent保留f78d原本文，原記錄無patch_created／security_audit日期故不新增；只追加本段及status／last_updated，未改source／artifact／pref／polarity、未build或runtime test；實際generated header／C++整合／防護outcome未驗收。

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。
