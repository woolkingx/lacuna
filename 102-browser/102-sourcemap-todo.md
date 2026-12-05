---
number: 102
directory: browser
module: sourcemap
status: prefs_only
last_updated: 2026-10-29T00:00:00+08:00
security_audit: 2026-01-07
---

# 102-browser-sourcemap

## Conclusion

Research report: [`2026-10-29-esr-153-102-browser-sourcemap-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-sourcemap-research-report.md)

- Patch: none
- Prefs: 102-sourcemap-prefs.json
- DevTools source map service auto-connects to remote servers to fetch source maps. Audit identified need for patch, but prefs disable automatic connection. Patch deferred.

### 2026-10-29 - Parent research integration

- Parent integrated three completed bounded reviews into [`2026-10-29-esr-153-102-browser-sourcemap-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-sourcemap-research-report.md).
- Retained `prefs_only` and the existing `devtools.source-map.client-service.enabled=false` preference; no source patch is indicated.
- Bounded the result to automatic source-map service, debugger, and Style Editor paths.
- Preserved the direct `network-request.js` HTTP(S) capability as a separate leaf and UNKNOWN rather than claiming a global source-map/network prohibition.
- Retained UNKNOWNs for direct/manual consumers, ESR-140 source-path retrieval, effective pref delivery, runtime/build/package behavior, and actual HTTP activity.
- No build, runtime, or network acceptance is claimed.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**JSON 唯一 boolean pref devtools.source-map.client-service.enabled=false 與 generated template 單一同值一致。153 `devtools/client/framework/source-map-url-service.js` 以該 pref 控制 source population／watch／subscription dispatch；debugger `src/actions/sources/newSources.js` 的 loadSourceMap 在 false 時先 return（包含該入口的 Wasm），StyleEditorUI 在 getOriginalURLs 前亦檢查同一 pref。140 有對應 gates，未發現153-only dead reader／自動路徑bypass。
- **狀態結論：**固定 team 與 parent 保留 `prefs_only`；原以 native pref 暫緩 patch 的記錄保留，沒有證實本項 migration 未完成。原 f78d goal／rules／本文及 security_audit 日期不改，只追加今天註解與更新 last_updated；未新增 patch／pref 或改 source。
- **UNKNOWN／限制：**`devtools/client/shared/source-map-loader/utils/network-request.js` 本身仍可在被直接呼叫時HTTP(S) fetch，並非所有loader都被全域禁止；leaf有fetch能力不等於已證實自動bypass。manual／其他consumer與實際profile／delivery／runtime network未驗證，未 build／runtime test，不新增Wasm或手動載入policy。
