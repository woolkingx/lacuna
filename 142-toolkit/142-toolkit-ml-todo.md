---
number: 142
directory: toolkit
module: ml
status: patch_created
patch_file: 142-toolkit-ml.patch
last_updated: 2026-12-08T22:35:00+08:00
patch_created: 2026-10-29
patch_updated: 2026-12-08
---

# 142-toolkit-ml

## Conclusion

- Patch: `142-toolkit-ml.patch` (split from `102-browser/102-genai-hardening.patch` on 2026-12-08 so `toolkit/components/ml` ownership aligns with `142-toolkit/`)
- Prefs: `142-toolkit-ml-prefs.json` (`patch.toolkit.ml.enabled = true`)
- Guards `toolkit/components/ml/content/ModelHub.sys.mjs` (`#fetch`, `getModelDataAsFile`, `getOwnerIcon`) behind `Services.prefs.getBoolPref("patch.toolkit.ml.enabled", true)` to block HuggingFace/Mozilla model downloads and remote owner icon requests even if triggered independently of `102-browser` AI UI controls.
- See [`142-ml-remote-lists-todo.md`](./142-ml-remote-lists-todo.md) for ML native pref/endpoint baselines and [`102-genai-hardening-todo.md`](../102-browser/102-genai-hardening-todo.md) for `browser/components/{genai,aiwindow}` AI hardening.

## Changelog

### 2026-12-08 - Split toolkit/components/ml/ModelHub.sys.mjs ownership from 102-genai-hardening

- Moved the `toolkit/components/ml/content/ModelHub.sys.mjs` patch hunks from `102-browser/102-genai-hardening.patch` to `142-toolkit/142-toolkit-ml.patch` and relocated `patch.toolkit.ml.enabled` from `102-browser/102-browser-prefs.json` to `142-toolkit/142-toolkit-ml-prefs.json` (`OPT-15`).
