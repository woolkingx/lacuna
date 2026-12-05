---
number: 113
directory: gfx
module: font-echo
status: patch_created
patch_file: 113-gfx-font-echo.patch
last_updated: 2026-12-03T04:06:42+08:00
patch_created: 2026-03-12
patch_updated: 2026-12-02
---

# 113-gfx-font-echo

## Conclusion

- Patch: 113-gfx-font-echo.patch
- Prefs: 113-gfx-font-echo-prefs.json
- Four-point font fingerprinting defense. "Echo + whitelist" strategy makes all font probe APIs return consistent, predictable results so every machine looks identical. No 27MB font bundle needed (unlike Tor Browser). Pref: `patch.privacy.font.echo.enabled` (true = echo defense active, per project doctrine `patch.* = true means patch in effect`).
- **ESR 153 impact:** upstream changed all three Font Echo target files; `git apply --check` fails for the existing patch. Existing principle remains unchanged, but patch context and behavior require re-audit before migration or regeneration.

## ESR 153 Re-audit

- Rebase each hunk against `gfxPlatformFontList.cpp`, `gfxUserFontSet.cpp`, and `layout/style/FontFaceSet.cpp`.
- Reconfirm the four-point echo behavior and polarity after upstream changes.
- Compare reference-project RFP／WebGL／font strategies as evidence only; do not copy their graphics policy automatically.
- Do not regenerate, rewrite, or mark the patch applied until source review and verification are complete.

## Patch Details

| Point | Target | Strategy | File |
|-------|--------|----------|------|
| 1 | `document.fonts.check()` | Always return true | `layout/style/FontFaceSet.cpp` |
| 2 | `GetFontList()` | Return fixed 12-font list | `gfx/thebes/gfxPlatformFontList.cpp` |
| 3 | `@font-face local()` | Fall back to Arial instead of missing font | `gfx/thebes/gfxUserFontSet.cpp` |
| 4 | `font.system.whitelist` | Built-in Firefox pref (no code change) | prefs-only |

Also adds "patch" pref group to `modules/libpref/moz.build` + `StaticPrefList.yaml`.

## Changelog

### 2026-12-03 - 狀態收斂為 patch_created（ESR 153 移植與 apply-check 已確認）

- 確認本模組對應之 ESR 153 patch／prefs 已於本輪遷移完成且 `git apply --check` 通過，正式將狀態由 `audit_pending` 收斂為 `patch_created`；原檔備份於 `.trash/converge-17-esr153-20261203/`，實際執行期行為留待 build 後 live test 驗證。

### 2026-12-02 - 決策確認維持 Echo 路線並重建 ESR 153 patch

- **Owner 決策：** 維持 Echo 方案（目標為合理隱私而非 Tor 式全套字型打包），不於本輪導入 `--enable-bundled-fonts` 與 Tor `tighten-fonts`。
- **Pref 處理：** `113-gfx-font-echo-prefs.json` 維持原樣：`patch.privacy.font.echo.enabled = true`；`font.system.whitelist` 暫不改為純拉丁逗號清單，避免未打包 CJK 字型前遮蔽系統中文字型造成中文網頁缺字（維持現有 parse fallback 行為與風險註記）。
- **ESR 153 patch 重建與驗證：** 對照 `firefox-esr-153.x`（`508788b6f83`）三支目標檔案：
  1. `gfx/thebes/gfxPlatformFontList.cpp`（`GetFontList` L1188）：對齊 `StaticPrefs_mathml.h` include 與新行號，保留 12 字型固定 echo 回傳。
  2. `gfx/thebes/gfxUserFontSet.cpp`（`DoLoadNextSrc` L467–471）：適配 ESR 153 新簽章 `RefPtr<gfxFontEntry> fe` 與 `fontSet->GetFontVisibilityProvider()`（取代舊版 raw pointer 與 `GetPresContext()`）。
  3. `layout/style/FontFaceSet.cpp`（`FontFaceSet::Check` L166）：對齊 include 順序與新行號，保留早返 `true`。
  - 由 scoped `git diff`（`diff --check` 無錯誤）重建 `113-gfx-font-echo.patch`，隨後以 `git apply -R` 還原三支 source（SHA256 一致）並通過 `git apply --check`。原檔備份於 `.trash/113-font-echo-esr153-20261202/`。
- **剩餘依賴／UNKNOWN：** 維持 `audit_pending`；編譯期依賴 `103-staticpreflist` 與 `103-moz-build`（已同步重建待套用），實際套用、build、Canvas/text metrics 與 CreepJS 指紋結果仍待後續整合與驗收。

### 2026-03-12 - Initial creation

- Four-point defense covering all known font fingerprinting vectors
- Zero maintenance cost, no font bundle required

### 2026-05-25 - Polarity fix (CRITICAL)

- All 3 sites used `if (!StaticPrefs::patch_privacy_font_echo_enabled())`, inverting project doctrine `patch.* = true means patch active`. With default `true`, defense was OFF on every install — Linux container looked protected only because no fonts were installed; Windows users were exposed to full OS font enumeration.
- Detected via `scripts/audit_pref_polarity.py` (new) after Windows real-machine fingerprint test showed font surface fully exposed.
- Flipped 3 guards (`!pref` → `pref`) in source, regenerated patch via `regenerate_patches.py`. Patch + source now consistent.
- Pending: rebuild + re-run CreepJS to confirm fonts hash stabilizes to a fixed value matching the 12-font echo list.

### 2026-10-14 - ESR 153 Font Echo re-audit required

- Recorded that the existing patch does not apply cleanly to ESR 153.
- Kept the anti-fingerprinting principle unchanged.
- Deferred patch regeneration until all target hunks and behavior are rechecked.
