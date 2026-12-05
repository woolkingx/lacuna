---
number: 102
directory: browser
module: shopping
status: no_patch_needed
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-03
---

# 102-browser-shopping

## Conclusion

Research report: [`2026-10-29-esr-153-102-browser-shopping-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-shopping-research-report.md)

- Patch: none
- Prefs: none
- Shopping review checker disabled by native controls. No patch needed.

### 2026-10-29 - Parent research integration

- Parent integrated three completed bounded reviews and parent source checks into [`2026-10-29-esr-153-102-browser-shopping-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-shopping-research-report.md).
- Retained `no_patch_needed`; no shopping source or pref change is indicated.
- Bounded the conclusion to the absence of an active shopping/review-checker implementation, actor/build registration, startup entry point, and shopping-specific network sink in both fixed snapshots.
- Qualified the historical “disabled by native controls” wording; current evidence primarily demonstrates feature/entry-point absence.
- Preserved UNKNOWNs for historical removal rationale, unrelated commerce/sidebar/SERP features, and build/runtime/network behavior.
- No build, runtime, or network acceptance is claimed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**fixed140／153 的 tracked tree 都沒有 browser/components/shopping 或 toolkit/components/shopping；BrowserGlue／DesktopActorRegistry／component moz.build／firefox.js 的有界 owner 核對沒有 Review Checker hook。153 legacy ShoppingProduct／ShoppingSidebar／ReviewChecker／shopping.experience2023 production symbols 未匹配；140 僅有 sidebar docs 舊範例，不是 active entry。profiles shopping SVG／SERP telemetry tests 是同名素材，不是該功能。
- **狀態結論：**固定 team 與 parent 保留 `no_patch_needed`；現有 source feature／入口不存在，未發現需要新增 patch／pref 的未完成工作。原 native controls 敘述保留，但不當成153仍有有效控制reader的證據；此處記錄兩個固定snapshot的absence，不宣稱153才移除。原 f78d goal／rules／本文及 security_audit 日期保留，只追加今天註解與更新 last_updated。
- **UNKNOWN：**更早移除時間／原因、其他commerce／AI功能及runtime／network outcome。未 build／runtime test，不外推成所有sidebar／shopping活動皆停用。
