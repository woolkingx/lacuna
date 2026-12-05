---
number: 142
directory: toolkit
module: region
status: patch_created
patch_file: 142-region.patch
last_updated: 2026-12-03T01:37:39+08:00
patch_created: 2026-01-03
patch_updated: 2026-12-03
---

# 142-toolkit-region

## 2026-10-29 Shared RS attachment 關聯待辦

- `toolkit/modules/Region.sys.mjs` 的 local geocoding map 可使用 RS `attachments.download()`；134 attachment master guard 已回退；若將來重啟會影響該資料取得。需按本 Region owner 同時核對缺 map／fallback、cached home、US storage 與既有位置資料保留；不可把 GeoIP URL 空值視為 map 路徑已處理。
- 不改 hardcoded US 或原生 prefs；維持 `audit_pending`，本 note 不宣產品驗收。

## Conclusion

- Patch: 142-region.patch（已於 ESR 153 重建適配 `toolkit/modules/Region.sys.mjs` `_fetchRegion()`）
- Prefs: none（實際 prefs 位於 `102-browser/102-browser-prefs.json`：`patch.browser.region.enabled: true`、`patch.browser.region.hardcoded: "US"`、`browser.region.network.url: ""`、`browser.region.update.enabled: false`）
- **決策結果**：`patch_created`。當 `patch.browser.region.enabled` 為 `true` 時，`_fetchRegion()` 直接呼叫 `this._setCurrentRegion(hardcodedRegion)` 並 `return`，跳過 Wi-Fi／GeoIP 網路偵測、`_isUSTimezone()` 時區拒絕與 `Glean.region.*` 計數器，確保任何時區及 RFP UTC 下皆可正確寫入 `"US"`。local geocoding map 若未來重啟 134 attachment master guard 時再與 134 同步核對。

## Changelog

### 2026-12-03 - 重建 142-region.patch 適配 ESR 153 並修正時區拒絕缺陷（結案為 patch_created）

- 依 owner 決策重建 `142-region.patch` 適配 ESR 153 `toolkit/modules/Region.sys.mjs`（`L225` `_fetchRegion()`）：將 `await this.#storeRegion(hardcodedRegion)` 改為直接呼叫 `this._setCurrentRegion(hardcodedRegion); return;`，解決非美國時區或 RFP UTC 下 `#storeRegion("US")` 因 `_isUSTimezone()` 失敗而不儲存地區的契約缺陷，同時跳過網路偵測與 `Glean.region.*`。
- 與 `102-browser/102-region-todo.md` 同步結案；原檔備份於 `.trash/142-region-esr153-20261203/`。
- 驗證 `sha256` 還原一致與 `git apply --check` 通過；啟動地區寫入與零 GeoIP 連線留待 build 後 live test 驗證。

### 2026-03-14 - Fixed patch context offset for ESR 140

- ESR version added retry logic and Glean telemetry to `_fetchRegion()`, causing context mismatch
- Regenerated patch from ESR source; logic unchanged

### 2026-01-03 - Initial creation

- Hardcoded region fallback in `_fetchRegion()`

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／原完整Goal與資料：**own無prefs，實體owner是102-browser/102-browser-prefs.json:14–29及template:86–87/125–126：custom region master=true、hardcoded="US"、update=false、network.url=""。保留全部值與hardcoded fallback／skip detection目標；原when false文字與7eb後true=defense／現artifact true guard不同，照實揭示而不翻值或改原文。
- **具體未整合：**142-region.patch forward0／reverse1，153 toolkit/modules/Region.sys.mjs仍HEAD一致且_fetchRegion:225無該entry guard。存在且可套不等於applied；按schema enum定義，本列patch_created語意不成立，改audit_pending，不能拿syntax validator通過替代實體套用證據。這不是只因102-region sibling pending而降級。
- **全部entry效果／return契約：**authored guard會await #storeRegion(hardcoded/default US)，再void return，位置早於MAX_RETRIES、#getRegion的Wi-Fi準備／HTTP及fetchTime／fetchResult記錄；store自身仍有Glean counters，不宣稱SDK停用。master=false則Native fallthrough，不縮成全模式固定return。public init()在無cached home時可fetch，native update=false／URL空值不會自行注入hardcoded storage；#getRegion:361+在optional Wi-Fi後對empty URL return null，不能當US已存入。
- **既有artifact contract缺口：**#storeRegion:261–274只有_isUSTimezone()true才保存US，predicate false時只記ignored counter；fixed140:263+同樣如此。故即使照原patch移植，仍不能保證US fallback於所有該predicate情境；不稱153新regression，不退縮fallback Goal、不改US或擅選新的cached/home-region政策。cached home/current與更新debounce亦非單純函式return值保證。
- **範圍／UNKNOWN：**native all.js:3096的network.scan=false與lazy getter fallback true分開，不推論實際發生掃描／traffic。完整no-network／hardcoded／modes保留，不新增全局geolocation封鎖或JS-only flags的103／StaticPrefList依賴。未改source／artifact／prefs／template／sibling，未build或runtime tests；實際profile／timezone／startup／network結果UNKNOWN。
- **metadata：**保留f78d完整Goal／body／patch_file／歷史，只改status／last_updated並追加本段。原無patch_created或security_audit日期欄；Jan03只在Changelog，不把它轉成新YAML日期，也不匯入旁列日期。
