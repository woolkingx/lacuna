---
number: 100
directory: custom
module: app
status: prefs_only
last_updated: 2026-10-15T12:55:33+08:00
---

# 100-custom-app

## Conclusion

- Patch: none
- Prefs: 100-app-prefs.json
- Master index for app-level prefs. Normandy runtime prefs removed (now handled by compile-time disable in 100-custom-normandy-disable). Remaining prefs cover app-level defaults.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**七項 `100-app-prefs.json` 名稱／型別／值與原 140 artifact（`f78d2371f0c`）一致；parent 逐項解析確認 generated `prefs-template.js` 中七值吻合，非宣稱整份 template 未改。固定三人依序唯讀覆核未發現此設定切面的新增退化。
- **Observed：**studies／update／support pref 的 153 預設或 reader 仍存在；原五個 Normandy runtime pref 移除有歷史 lineage，compile-time 行為由獨立 Normandy todo 承接。上游仍保留相關名稱不等於這份 JSON 漏遷移，也不證明 Normandy 產品驗收完成。
- **既有約束：**`toolkit/components/timermanager/UpdateTimerManager.sys.mjs` 在 140／153 都將 `timerMinimumDelay=86400` 秒限制為最多 300 秒、`timerFirstInterval=86400000` 毫秒限制為最多 120000 毫秒；不能把設定值誤稱為已實現 24 小時 timer delay。`nsUpdateService.manifest` 的 update interval 上限為 86400 秒，對應設定在此上限內。
- **UNKNOWN：**實際 profile／package 的 template delivery、有效 runtime scheduling／UI／network；本輪未執行 build 或 runtime test。
- **狀態結論：**保留 `prefs_only`（pref override、無 source patch）；沒有發現需改為未完成的設定遷移缺口。原目標／決策／本文保留，只更新日期與追加本段，不新增 timer 行為要求、不修改 JSON／source。
