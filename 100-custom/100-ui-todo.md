---
number: 100
directory: custom
module: ui
status: prefs_only
last_updated: 2026-10-15T13:08:00+08:00
---

# 100-custom-ui

## Conclusion

- Patch: none
- Prefs: 100-ui-prefs.json
- UI behavior prefs (toolbar, tab, theme defaults). No network concerns; prefs-only configuration.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**本項既有 JSON 僅有 `ui.osk.enabled=false`，與原 140 artifact（`f78d2371f0c`）及 generated template 同名／同型／同值；未修改 JSON／source。
- **Observed：**140／153 的 Windows `WinIMEHandler.cpp` 仍以此 boolean（fallback true）控制 OSK 支援，`all.js` 的 Windows 預設為 true；153 `config/accessibility.mjs` 在 Windows guard 下仍註冊及顯示同一 pref。parent 與固定 team 覆核採用這些實際 OSK 路徑；main 曾混入 autoScroll reader 引文，已更正並排除，不作為證據。
- **繼承邊界／UNKNOWN：**Windows 平台範圍與非 Windows 不顯示相關 UI 為既有條件，不是新增退化；package／profile template delivery 與實際 IME／UI 行為未驗證，本輪未 build／runtime test。原泛稱 toolbar／tab／theme 不自行擴成其他功能要求。
- **狀態結論：**保留 `prefs_only`；未發現此 OSK 設定的未完成遷移工作。原 goal／rules／本文保留，只更新日期與追加本段。
