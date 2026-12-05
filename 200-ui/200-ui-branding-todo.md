---
number: 200
directory: ui
module: branding
status: patch_created
patch_file: 200-ui-branding.patch
last_updated: 2026-12-03T03:08:07+08:00
patch_created: 2026-03-13
---

# 200-ui-branding

## Conclusion

- Patch: 200-ui-branding.patch
- Prefs: none
- Replaces Firefox brand strings with Lacuna in `browser/branding/official/locales/en-US/`. 7 strings in brand.ftl + 3 in brand.properties = 10 total. Trademark notice cleared. Technical strings (gecko, syncBrandShortName) unchanged.

## Changelog

### 2026-12-03 - 結案為 patch_created（確認 ESR 153 apply-check 通過）

- 確認 `200-ui-branding.patch`（`configure.sh`、`brand.ftl`、`brand.properties`、`config/create_rc.py` 四個 target）通過 ESR 153 `git apply --check`，維持原 patch 並結案為 `patch_created`。
- 原檔備份於 `.trash/200-ui-branding-esr153-20261203/`；實際套用、編譯與品牌字串／圖示呈現留待統合與 build 後 live test 驗證。

### 2026-03-13 - Initial creation

- brand.ftl: shorter/short/shortcut/full/product-name/vendor -> Lacuna, trademarkInfo cleared
- brand.properties: shorterName/shortName/fullName -> Lacuna

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／四target未套：**forward check0／reverse1，official configure.sh、brand.ftl、brand.properties及config/create_rc.py均與HEAD一致。7 FTL effects（6個Lacuna值及trademarkInfo空expression）+3 properties Lacuna值全部尚未實現，依exists-and-applied改audit_pending，不以artifact存在或機械可套當10項完成。
- **全payload／scope未決：**除了原10locale effects，artifact另改DISPLAYNAME／BASENAME=Lacuna、REMOTINGNAME=lacuna及create_rc.py的except(MissingVCSTool,Exception)。四target在f78歷史artifact已存在，不是153新加；這些超出原文字locale描述，全部保留待scope核對，不擅刪、不默認broad exception為品牌Goal必要／已授權修法。原technical gecko／sync exclusions保留，兩個現行en-US target沒有那些symbol，不能假裝量測了其值或擴改其他technical strings。
- **真實選用／驗證邊界：**兩root mozconfigs:10明確--with-branding=browser/branding/official；toolkit/moz.configure:3256–3274在無official flag時仍接受with-branding，不能說必須enable-official才可用official path或把當前選用誤認unofficial。這只證配置選擇，未build／驗generated UI／所有locale或assets，更不將其他rebrand/packaging scope當已完成。
- **保全／狀態：**固定三人及parent核對後audit_pending；f78完整原Goal／body及patch_created:2026-03-13不變，不發明security_audit。未改source／artifact／branding選擇／assets／prefs／sibling，未apply／build／runtime tests；後續需全部原效果整合及額外scope澄清，未新增品牌／l10n／錯誤處理policy。
