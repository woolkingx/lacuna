---
number: 102
directory: browser
module: region
status: no_patch_needed
patch_file: none
last_updated: 2026-12-03T01:37:39+08:00
---

# 102-browser-region

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-region-research-report.md`](../docs/report/2026-10-26-esr-153-102-region-research-report.md)

- Patch: none (handled by `142-toolkit/142-region.patch` in `142-toolkit/`)
- Prefs: none (handled by `102-browser/102-browser-prefs.json`)
- **決策結果**：`no_patch_needed`（配對依賴 `142-toolkit/142-region-todo.md`）。`142-region.patch` 已於 ESR 153 重建並修正直接呼叫 `_setCurrentRegion(hardcodedRegion)`，確保任意時區／RFP UTC 下皆直接寫入 `"US"` 並跳過網路偵測。

## Changelog

### 2026-12-03 - 配對結案為 no_patch_needed（依賴 142-region.patch）

- 與 `142-toolkit/142-region-todo.md` 同步結案；backing patch `142-region.patch` 已適配 ESR 153 `Region.sys.mjs` 并改採 `_setCurrentRegion(hardcodedRegion)` 繞過 `_isUSTimezone()` 拒絕缺陷。
- 備份位於 `.trash/142-region-esr153-20261203/`；啟動地區設定與零 GeoIP 連線留待 build 後 live test 驗證。

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**browser 層的 region 使用 toolkit `Region.sys.mjs`；153 的 `browser/components/urlbar/UrlbarProvidersManager.sys.mjs` 約499行明確 await Region.init()。Region module 本身 import 後也 init；沒有既存 browser.search.region 時，init 排程 _fetchRegion。
- **未完成依賴：**本 todo 指向的 `142-toolkit/142-region.patch` artifact 存在，forward scoped HEAD index apply-check PASS，edited-source reverse check 在225行失敗；目前153 `toolkit/modules/Region.sys.mjs` 與 HEAD 完全相同，_fetchRegion 沒有 Lacuna hardcoded guard。故原 Patched there 不能代表目前153已完成。
- **Pref／source 區分：**現有 JSON／template 設定 patch.browser.region.enabled=true、hardcoded=US、update=false、network.url 空值。這些值不會自行注入 missing source guard／儲存 hardcoded region。source 的 #getRegion 可在 optional Wi-Fi 準備及 URL formatter 後，對空URL直接 return null，未進入該 HTTP request；這不等於 hardcoded fallback 已套用，也不是實際掃描／network 觀測。
- **狀態結論：**固定 team 與 parent 確認後 `completed` → `audit_pending`，理由是 backing source patch 未套用，而非一概以 runtime UNKNOWN 降級。此項保留原 f78d goal／rules／本文與 toolkit delegation；142 todo 仍待其固定清單項次檢查，本輪沒有改寫它或套用 patch／新增 pref。
- **UNKNOWN：**實際 profile／package／runtime outcome、其他 region consumers 及 local-geocoding 行為；未 configure／build／runtime test，不從本次檢查選擇 US／timezone policy。
