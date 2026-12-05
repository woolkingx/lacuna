---
number: 113
directory: gfx
module: webgl
status: prefs_only
last_updated: 2026-12-02T23:21:10+08:00
---

# 113-gfx-webgl

## Conclusion

- Patch: none
- Prefs: 113-webgl-prefs.json
- WebGL fingerprinting prefs (renderer/vendor string spoofing, debug info restrictions). No source patch needed for the existing WebGL scope.
- **ESR 153 impact:** WebGPU, GPU-process, D3D11/shared-texture, WebRender and driver/platform paths expanded outside the existing WebGL prefs. Do not treat the WebGL prefs as WebGPU coverage.

## ESR 153 Re-audit

- Reconfirm the existing WebGL renderer／debug-information prefs and their effective scope.
- Inventory WebGPU adapter/vendor/limits/features exposure and relevant static prefs separately.
- **140→153 pref migration note:** older `dom.webgpu.workers.enabled`, `webgl.out-of-process*`, `gfx.direct2d.*`, and `gfx.canvas.remote*` controls were removed or reorganized; check replacements such as WebGPU service-worker, HDR, accelerated-canvas, DComp/WebRender overlay, and export-surface prefs.
- Do not treat an old WebGL spoof/debug pref as coverage for removed GPU-process or newly added graphics surfaces.
- Check GPU-process, Direct2D, D3D11, WebRender, driver blocklist and platform fallback paths for new fingerprint or privacy surface.
- Compare other-project RFP／WebGPU／graphics handling as reference evidence only; no automatic policy import.
- Do not add WebGPU prefs or source patches until the bounded coverage audit proves a gap and identifies the correct gate.

## Changelog

### 2026-12-02 - 決策確認維持 WebGL 限制並關閉 WebGPU（結案為 prefs_only）

- **Owner 決策：** 保留 WebGL 繪圖功能與現有 `webgl.enable-debug-renderer-info: false`、`webgl.enable-renderer-query: false`（ESR 153 `ClientWebGLContext.cpp` 仍有效）；針對 ESR 153 Windows 原生預設開啟之 WebGPU（adapter features／limits 暴露 GPU 能力），比照參考專案在 `113-gfx/113-webgl-prefs.json` 補上 `dom.webgpu.enabled: false` 與 `dom.webgpu.service-workers.enabled: false`（無需新增 source patch）。原檔備份於 `.trash/113-webgl-esr153-20261202/`。
- **狀態與待驗：** 結案轉為 `prefs_only`（`Patch: none`）；尚待批次生成 `prefs-template.js`、build 與實際瀏覽器 WebGL／WebGPU 行為驗收。

### 2026-10-14 - ESR 153 graphics and WebGPU re-audit required

- Kept the existing WebGL privacy preference principle unchanged.
- Recorded WebGPU／GPU-process／driver coverage as a separate audit scope.
- Changed lifecycle state to `audit_pending`; no WebGL or WebGPU implementation was changed.
