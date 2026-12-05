---
number: 102
directory: browser
module: topsites
status: patch_created
patch_file: 102-topsites.patch
last_updated: 2026-12-03T01:40:25+08:00
patch_created: 2026-01-03
patch_updated: 2026-10-30
security_audit: 2026-01-03
---

# 102-browser-topsites

## 2026-10-30 ESR 153 patch 與 caller 契約

- 保留既有 `_getRemoteConfig()` 回 `[]` 和 `tippyTop` 回 `null` 的 true／missing 防護；`getSite()` 現在對 `null` 返回原有「無結果」的 `null`，避免原 artifact 的 `null.get()`。false 時仍取得原生 RS client；prefs 未變。
- `102-topsites.patch` 與臨時 153 source diff byte-identical；source syntax／whitespace、還原後 `git apply --check` 通過，source 已逐 byte 還原，尚未整體套用。舊 artifact 與 source 快照在 `.trash/topsites153-20261030-BL4nFQ3y/`。
- 這不代稱另一個 `TopSitesFeed`／Contile、其他 direct fetch 或 runtime/network 已受控；保留 `audit_pending`，手動 live 與產品驗收未完成。

## Conclusion

Research provenance: [`2026-10-26-esr-153-102-topsites-research-report.md`](../docs/report/2026-10-26-esr-153-102-topsites-research-report.md)

- Patch: 102-topsites.patch
- Prefs: none
- Top Sites fetches site data from RemoteSettings CDN (fixed URL). Native prefs cannot cover all network paths. Patch disables centralized collection at source.

## Changelog

### 2026-12-03 - 結案為 patch_created（確認 ESR 153 patch 與 caller 契約已就位）

- 確認 `102-topsites.patch`（`2026-10-30` 重建，含 `_getRemoteConfig()` 回 `[]`、`tippyTop` 回 `null` 與 `getSite()` null-guard）通過 `git apply --check`，且 `102-browser-prefs.json` 已設 `patch.browser.topsites.enabled: true`、`browser.topsites.useRemoteSetting: false`、`browser.topsites.contile.endpoint: ""`。
- 結案為 `patch_created`；`browser/extensions/newtab/lib/TopSitesFeed.sys.mjs` 歸屬 `102-newtab` 獨立審計，實際零 RemoteSettings 連線留待 build 後 live test 驗證。
- 原檔備份於 `.trash/102-topsites-esr153-20261203/`。

### 2026-01-03 - Initial audit and patch

- Multiple network exit points identified; native prefs insufficient
- Strategy: disable centralized collection (consistent with region/newtab approach)

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／未完成：**原artifact兩個hunk都保留：_getRemoteConfig先回[]，FaviconProvider.tippyTop先回null；最新b807只改comment品牌。153 `browser/components/topsites/TopSites.sys.mjs` 等同HEAD、兩guard都未套用，forward scoped HEAD index apply-check PASS、reverse check FAIL。因此patch檔案可套用不等於原source enforcement完成；native useRemoteSetting=false／Contile／sponsored controls不替代原決策。
- **Caller契約：**_getRemoteConfig的[]符合後續iteration；但getSite立即this.tippyTop.get(...)，artifact回null時會在此條件路徑失敗。fixed140與153都有相同caller，這是繼承的return-contract問題，不是153新API改動；不可以forward PASS作為盲套後完成的理由。
- **Pref／關係：**原Prefs:none保留為歷史，實際102-browser-prefs.json／template已註冊patch.browser.topsites.enabled=true。`browser/extensions/newtab/lib/TopSitesFeed.sys.mjs` 的另一組RemoteSettings／Contile入口在兩版均存在，native controls亦有對應false設定；其activation／原coverage邊界不在此被假定完成，亦不因發現相鄰service而自行追加hunk或改寫goal。
- **狀態結論／UNKNOWN：**固定team與parent改 `patch_created` → `audit_pending`，理由是source未套用及實際null/get契約未閉合。原f78d goal／rules／本文、patch_created及security_audit日期保留，只追加今天註解與last_updated；沒有修source／patch／新增pref。實際feed／package／runtime／network outcome未知，未build／runtime test，不宣稱全域NewTab／URLbar無網路。
