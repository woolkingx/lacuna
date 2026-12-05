---
number: 100
directory: custom
module: general
status: prefs_only
last_updated: 2026-10-15T12:58:02+08:00
---

# 100-custom-general

## Conclusion

- Patch: none
- Prefs: 100-general-prefs.json
- General browser behavior prefs (homepage, startup, misc UI defaults). No network concerns; prefs-only configuration.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**既有 JSON 僅有 `general.autoScroll=false`，與原 140 artifact（`f78d2371f0c`）一致，generated `prefs-template.js` 保留同名 boolean false。固定三人依序唯讀覆核與 parent 核對未發現本項新增遷移缺口。
- **Observed：**140／153 上游的 `UNIX_BUT_NOT_MAC` 預設 false、其他平台 true；153 的 `ClickHandlerChild.sys.mjs`、`browser-custom-element.mjs` 及新 `config/accessibility.mjs` 仍讀取此 pref。統一 false 的 override 沿用既有行為，未修改 JSON／source。
- **Inferred／UNKNOWN：**泛稱 homepage／startup 的原描述不等於新增其他設定要求；實際 package／profile delivery 與 runtime UI 行為仍未驗證，本輪未執行 build／runtime test。
- **狀態結論：**保留 `prefs_only`；既有單一 pref 的設定與 reader 對應未發現未完成工作。原 goal／rules／本文保留，只更新日期及追加本段。
