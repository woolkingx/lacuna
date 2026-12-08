---
number: 102
directory: browser
module: canvas-prompt
status: patch_created
patch_file: 102-canvas-prompt.patch
last_updated: 2026-12-07T20:45:00+08:00
patch_created: 2026-12-07
---

# 102-browser-canvas-prompt

## Conclusion

- Patch: 102-canvas-prompt.patch
- Prefs: patch.browser.canvas_prompt.guard.enabled (default true)
- Guards `CanvasPermissionPromptHelper.observe()` in non-tabbrowser `<browser>` frames whose `documentGlobal` lacks `gNavigatorBundle`, `gBrowserBundle`, or `PopupNotifications`, preventing repeated `TypeError` logs under `190-container` `+AllTargets` RFP while keeping normal tab doorhanger prompts intact.

## Audit

### Callchain summary
- Trigger: `dom/canvas/CanvasUtils.cpp` (`RFPTarget::CanvasImageExtractionPrompt`) -> `dom/ipc/BrowserParent.cpp:4269` (`canvas-permissions-prompt`) -> `ObserverForwarder.sys.mjs` -> `browser/modules/CanvasPermissionPromptHelper.sys.mjs:36`
- Failure mode: Chrome sub-frames other than `browser.xhtml` have `browser?.documentGlobal` defined, so `if (!window)` passes, yet `gNavigatorBundle` is `undefined`, throwing on `getFormattedString()`.

### Decision tree result
- Network? No (local UI doorhanger prompt handler)
- UI entry? Yes (tab PopupNotification only available in `browser.xhtml`)
- Branch: A/compatibility guard (`patch_created` runtime safety)
- Status: `patch_created`

### Layer choice
- Selected layer: L1/L2 UI observer handler (`CanvasPermissionPromptHelper.sys.mjs`)
- Rationale: Avoids suppressing `RFPTarget::CanvasImageExtractionPrompt` in C++ or breaking tabbrowser prompts while stopping unrenderable non-tabbrowser crashes.

## Patch Implementation

### Files modified
- `browser/modules/CanvasPermissionPromptHelper.sys.mjs` — destructures `{ gNavigatorBundle, gBrowserBundle, PopupNotifications }` and returns cleanly when `patch.browser.canvas_prompt.guard.enabled` is true and any required UI global is missing.

### Pref controls
- `patch.browser.canvas_prompt.guard.enabled` (boolean, default `true`)

## Changelog

### 2026-12-07 - Initial patch for non-tabbrowser CanvasPermissionPromptHelper guard

- Added `102-canvas-prompt.patch` and `102-canvas-prompt-prefs.json` to prevent `gNavigatorBundle is undefined` TypeErrors without disabling tabbrowser canvas permission prompts.
