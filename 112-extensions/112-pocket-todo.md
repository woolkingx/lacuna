---
number: 112
directory: extensions
module: pocket
status: prefs_only
last_updated: 2026-10-15T15:49:25+08:00
---

# 112-extensions-pocket

## Conclusion

- Patch: none
- Prefs: 112-pocket-prefs.json
- Pocket integration disabled via `extensions.pocket.enabled = false`. No source patch needed; native pref fully disables the feature.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／三值：**JSON的extensions.pocket.enabled=false、extensions.pocket.api=""、extensions.pocket.site=""與template279–281各單一同值／type一致，無修改。fixed140有browser/components/pocket production tree、moz.build entry與readers：Pocket.sys.mjs:13讀site、pktApi.sys.mjs:91讀site／286讀api，另有enabled reader；不是兩版本都沒元件。
- **153 source實況：**HEAD無該component tree，實際browser/components/moz.build未列Pocket；browser／toolkit／modules的legacy full keys、MOZ_POCKET及舊module registration查無。build owner與CustomizableUI source均HEAD一致，`browser/components/customizableui/CustomizableUI.sys.mjs:835–842` 並清除舊save-to-pocket-button placement。原native-pref機制是歷史描述，不能說三值在153仍有live reader；但被停用的legacy integration本身已不在此source，非留下仍活動而未受控的同一功能，不能因dead key就認定停用目標未完成。
- **獨立邊界：**NewTab的TopStoriesFeed／DiscoveryStreamFeed仍有Pocket／Stories／SPoCS references及endpoints，不能把component removal寫成所有Pocket品牌network已封鎖。handbook modules-index原有102-newtab owner明列remote TopSites／Pocket／snippets，本項原三key對應112 legacy integration；不取代／合併那條goal，不改NewTab owner狀態或替其驗收。
- **結論／UNKNOWN：**保留prefs_only作既有三值配置記錄，source層legacy integration absence不需新增patch；不自行retire／刪除或reclassify。保留f78d原本文，只追加註解／last_updated；原無patch_created／security_audit故不新增。未改source／pref／policy、未build或runtime test；實際packaging／profile與任何獨立推薦路徑的網路結果未驗收。
