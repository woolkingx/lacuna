---
number: 142
directory: toolkit
module: testing
status: no_patch_needed
last_updated: 2026-10-15T17:56:12+08:00
security_audit: 2026-01-03
---

# 142-toolkit-testing

## Conclusion

- Patch: none
- Prefs: none
- Testing infrastructure has no network activity in production builds. No patch needed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed／配置至test樹：**既有mozconfig:56／mozconfig.linux:42有--disable-tests；root moz.configure:91–101映射ENABLE_TESTS，toolkit/toolkit.mozbuild:176–187依該值納入mochitest／xpcshell／modules等test樹。root moz.build仍traverse testing，不能說所有testing code被移除；testing/modules/moz.build宣告TESTING_JS_MODULES，frontend/context.py:3088+定義test-only destination，不等於runtime distribution的普通modules。
- **Production／opt-in界線：**package-manifest.in:203–207可依ENABLE_WEBDRIVER包remote chrome，disable-tests不是disable-WebDriver。RemoteAgent初始enabled=false，以--remote-debugging-port於command-line-startup啟用後才註冊final-ui-startup listener；Marionette有MOZ_MARIONETTE環境變數存在／--marionette的明確入口。test HTTP server、可listen能力及可打包支援不等於自主production outbound；不新增WebDriver ban，不破壞P1/P2的manual developer支援。GFX等production probe名稱含test不等於本列test harness已啟動，亦不聲稱它們全未打包／無OS活動。
- **歷史／驗證範圍：**fixed140仍有同名remote／test-module／toolkit build分層；本次相關153 sources與HEAD一致。未找到所屬production自主request缺口；有效build／package／外部env與runtime仍未實測，不能把配置宣告當binary證明，也不僅因共享部署UNKNOWN而降級。本輪沒有執行test harness、build或runtime tests。
- **狀態／保留：**固定三人與parent有界檢查後保留no_patch_needed；保留f78d完整原body／Goal、security_audit:2026-01-03，只改last_updated並追加本段。未改source、prefs、patch或sibling，不冒稱新security audit／全系統no-network驗收。
