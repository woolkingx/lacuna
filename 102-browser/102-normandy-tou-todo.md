---
number: 102
directory: browser
module: normandy-tou
status: prefs_only
patch_file: none
last_updated: 2026-12-03T04:46:00+08:00
---

# 102-browser-normandy-tou

## Conclusion

- Patch: none（`153.8.0esr` 原生 prefs 於入口點完整攔截，無需 patch switch；已轉 `prefs_only`）
- Prefs: `102-normandy-tou-prefs.json`
- 關閉 Normandy 遠端實驗（`app.normandy.enabled=false`、`app.normandy.api_url=""`）、Terms of Use 啟動通知（`termsofuse.bypassNotification=true`）與 What's New Page（`startup.homepage_override_nimbus_disable_wnp=true`）。

## Audit

### Callchain summary
- Entry: `Normandy.init()` (`Normandy.sys.mjs:137`) → `RecipeRunner.init()` (`RecipeRunner.sys.mjs:90-128`)、`OnboardingMessageProvider.sys.mjs:177`、`BrowserContentHandler.sys.mjs:910`
- Upstream callers: browser startup / idle tasks
- Downstream callees: `normandy.cdn.mozilla.net`、ToU modal、WNP startup tab
- Identified background triggers: `RecipeRunner.checkPrefs()` 檢查 `app.normandy.enabled` 與 `app.normandy.api_url`，為 `false`/空字串時直接略過 `run()`；`termsofuse.bypassNotification=true` 跳過 ToU 通知；`startup.homepage_override_nimbus_disable_wnp=true` 停用 WNP

### Decision tree result
- Network?: yes（Normandy API、WNP）
- UI entry?: yes（ToU 提示／WNP 分頁）
- Branch: P1 + P2 + P3（入口原生 pref 即可完全攔截，無旁路，不新增不必要 patch）
- Status: `prefs_only`

### Layer choice
- Selected layer: `prefs_only`（建議）
- Rationale: 已於 `153.8.0esr` 驗證 `Normandy.sys.mjs`、`RecipeRunner.sys.mjs`、`OnboardingMessageProvider.sys.mjs`、`BrowserContentHandler.sys.mjs` 均受原生 pref 嚴格閘控；依 patch switch 原則不新增冗餘 patch。

## Changelog

### 2026-12-03 - ESR 153.8.0 callchain & Doctrine audit

- Verified `153.8.0esr` callchain (`Normandy.sys.mjs:137`, `RecipeRunner.sys.mjs:90-128`, `OnboardingMessageProvider.sys.mjs:177`, `BrowserContentHandler.sys.mjs:910`) + `trace_dag.py` (`102-normandy-tou.trace.json`).
- Confirmed `prefs_only` satisfies Doctrine P1–P3 without patch; awaiting owner approval.
