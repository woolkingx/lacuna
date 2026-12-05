---
number: 102
directory: browser
module: urlbar-formfill
status: patch_created
patch_file: 102-browser-urlbar-formfill.patch
last_updated: 2026-10-29T00:00:00+08:00
patch_created: 2026-03-12
---

# 102-browser-urlbar-formfill

## Conclusion

- Patch: 102-browser-urlbar-formfill.patch
- Prefs: none (uses existing `browser.formfill.enable`)
- URL bar's `addToFormHistory()` ignores `browser.formfill.enable`, saving search history even when user disables form fill. Patch adds `!lazy.FormHistory.enabled` guard to the existing early-return condition. One-line fix for a Firefox consistency bug.

## Patch Details

Research report: [`2026-10-29-esr-153-102-browser-urlbar-formfill-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-urlbar-formfill-research-report.md)

- File: `browser/components/urlbar/UrlbarUtils.sys.mjs`
- Method: `addToFormHistory()` (~line 1157)
- Change: add `!lazy.FormHistory.enabled ||` to existing condition block
- `FormHistory` already imported as lazy module (line 21)

## Changelog

### 2026-03-12 - Initial patch creation

- One-line addition, applies cleanly
- No custom pref needed; respects existing `browser.formfill.enable`

### 2026-10-29 - Parent research integration

- Parent integrated three read-only reviews into [`2026-10-29-esr-153-102-browser-urlbar-formfill-research-report.md`](../docs/report/2026-10-29-esr-153-102-browser-urlbar-formfill-research-report.md).
- Retained `patch_created` and the one-line `!lazy.FormHistory.enabled` guard.
- Bounded the claim: it avoids a disabled-mode rejected `bump` attempt; source evidence does not prove prior durable persistence.
- Preserved private, empty, maximum-length, enabled, removal, Promise, and manual URLbar contracts.
- Build, profile, runtime, and database outcome remain UNKNOWN; no additional pref or source change was made.

### 2026-10-15 - ESR 153 非 audit 檢查註解

- **Observed：**已恢復最後 140 原文（`f78d2371f0c`）；原 patch 與 153 patch 都在 `UrlbarUtils.addToFormHistory()` 加入 `!lazy.FormHistory.enabled`。目前 code diff 為單行 guard，source／patch byte-identical，forward scoped HEAD index apply-check、edited source reverse check 與 diff check 通過，patch 已套用。
- **事實補充：**140／153 的 FormHistory.enabled 都讀取既有 browser.formfill.enable；FormHistory.update 在 disabled 時已拒絕非 remove 操作。因此原文的 saving search history 說法不是已證實 persistence；此 guard 避免發出會被拒絕的 bump，而不是本輪證明先前已落盤。原歷史文字保留，不改寫 goal。
- **契約：**addToFormHistory 為非 async 方法，但 early return 直接回傳 Promise.resolve()，enabled path 回傳 update Promise；private／empty／maxlength guards 及允許 remove 的路徑保留。153 fieldname 改用 DEFAULT_FORM_HISTORY_PARAM 是上游變動，不是本 patch 新增縮減。
- **狀態結論／UNKNOWN：**固定 team 與 parent 正確覆核後保留 `patch_created`；main 一次交付錯 todo 已拒收並更正，不作本項證據。實際 caller／profile／runtime outcome 未驗證；本輪未 build／runtime test，不新增 pref／source 改動。原 goal／rules／本文及 patch_created 日期保留，只更新 last_updated 與追加本段。
