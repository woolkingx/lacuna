---
number: 100
directory: custom
module: normandy-disable
status: patch_created
patch_file: 100-custom-normandy-disable.patch
last_updated: 2026-10-15T12:48:21+08:00
patch_created: 2026-03-12
---

# 100-custom-normandy-disable

## Conclusion

- Patch: 100-custom-normandy-disable.patch
- Prefs: none (compile-time removal makes runtime prefs unnecessary)
- Normandy (experiment/rollout system) and Health Report disabled at compile time via `MOZ_NORMANDY=False` and `MOZ_SERVICES_HEALTHREPORT=False`. Follows Tor Browser approach (BB 41635). Supersedes the previous runtime pref approach (`100-app-normandy-todo.md`, now deleted).

## Patch Strategy

Three-file compile-time disable:

1. **browser/moz.configure** -- `MOZ_NORMANDY=False`, `MOZ_SERVICES_HEALTHREPORT=False`
2. **browser/components/BrowserComponents.manifest** -- `#ifdef MOZ_NORMANDY` guard on `Normandy.uninit`
3. **toolkit/components/moz.build** -- normandy build dir conditional on `CONFIG["MOZ_NORMANDY"]`

## Related Changes

- 100-app-prefs.json: removed 5 Normandy runtime prefs (no longer needed)
- 100-firststartup.patch: renamed to `.disabled` (redundant with compile-time flag)

## Reference

- `konform/patches/tb/bb41635-disable-normandy.patch`
- `konform/patches/disable-data-reporting-at-compile-time.patch`

## Changelog

### 2026-03-12 - Initial creation

- Compile-time Normandy disable targeting firefox-esr 140.1.0
- Replaces previous runtime pref approach

### 2026-10-15 - ESR 153 重新檢查註解

- 本文原有內容已還原至 ESR 140 最後版 `f78d2371f0c`；本段僅追加檢查記錄，原 goal、策略、結構及 metadata 不變，原 `patch_created` 不表示 ESR 153 已驗收。
- **Observed：**固定三人依序提供唯讀證據，parent 核對目前 patch 與 ESR 153 三檔 source diff 一致，reverse applicability check 通過；變更為兩個 compile flags 設為 False、shutdown manifest guard、Normandy build directory gate。此檢查只證明 edited source 與 patch 的機械對應。
- **Observed：**`toolkit/components/normandy/moz.build` 納入 `jar.mn`，後者提供 `resource://normandy` 資源；保留的 `nimbus/ExperimentAPI.sys.mjs`、`nimbus/lib/ExperimentManager.sys.mjs`、`messaging-system/targeting/Targeting.sys.mjs` 與 `utils/ClientEnvironment.sys.mjs` 仍有使用其中共用模組的路徑。關閉 Health Report 也不等於關閉 `MOZ_DATA_REPORTING`，其 configure 條件另含 telemetry、crashreporter 與 Normandy。
- **Inferred：**排除 Normandy packaging 與保留模組之間存在尚未閉合的資源依賴；startup／shutdown guard 不足以證明所有 retained callers 安全。尚不能宣稱實際 runtime failure。
- **UNKNOWN：**實際 configure 值、生成後 resource mappings、相關路徑的 runtime 行為與 fresh-profile network outcome。本輪未執行 configure、build 或 runtime test。
- **檢查結論／待決策：**100 的 ESR 153 驗收尚未完成。共享模組要如何處理仍未批准；保留必要共用資源或調整 caller 都只是候選方案，不改寫原決策，也不據此擴大 source／patch scope。相關 handbook 為現有 `docs/handbook/doctrine.md`（P1–P3）及 `proof.html`（Smoke Check）；尚無對應 build／smoke 驗收證據。
- **同日後續核對：**比較原 140 patch（`f78d2371f0c`）與 153 patch，而非只比較未套補丁的 upstream。原 patch 另含 `MOZ_APP_VENDOR="Lacuna"`；此前移除此 hunk 遺失了原覆蓋，現已在 ESR 153 source 補回，再由三檔 `git diff` 重新生成 patch。兩個 flags、shutdown guard、vendor 與 conditional directory gate 的原有補丁效果均已保留；未發現其他設定承接或衝突的 vendor owner。
- **同日驗證：**parent 與 advisor-file 讀回確認 source／patch byte-identical、三檔共 8 insertions／4 deletions，`git diff --check` 通過；parent 對 edited source 的 reverse check 與對 scoped HEAD index 的 forward `git apply --check --cached` 均通過，沒有修改 index。shutdown guard 在 upstream 153 仍缺少，並非多餘。這些是 source／artifact parity 與 mechanical applicability 證據，不是 build／runtime 證據。
- **風險分類補充：**主要 Nimbus／messaging／utils 共用 Normandy 資源及 profile state 在固定 ESR 140 source 已存在；153 移除了 RemoteSettingsExperimentLoader 的一條直接 CleanupManager 依賴。繼承風險不能冒充已驗證安全，但不應一律分類為 153 新增退化，也不以預先查全為恢復既有補丁效果的門檻。
- **目前有界結論：**原 140 補丁效果的 ESR 153 source／artifact parity 覆核通過；產品 build／runtime acceptance 仍開放。生成資源、有效 configure 值、既有 profile、vendor 衍生路徑及網路行為保留 UNKNOWN，隨後續關係繼續補齊；未批准共享資源架構變更，亦未 commit／push。
