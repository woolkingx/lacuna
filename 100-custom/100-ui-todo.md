---
number: 100
directory: custom
module: ui
status: prefs_only
last_updated: 2026-10-15T13:08:00+08:00
---

# 100-custom-ui

## Conclusion

- Patch: none
- Prefs: 100-ui-prefs.json
- UI behavior prefs (toolbar, tab, theme defaults). No network concerns; prefs-only configuration.

### 2026-10-15 - ESR 153 Non-Audit Check Notes

- **Observed:** Existing JSON for this item only has `ui.osk.enabled=false`, matching the original 140 artifact (`f78d2371f0c`) and generated template in name/type/value; no JSON/source was modified.
- **Observed:** Windows `WinIMEHandler.cpp` in 140/153 still uses this boolean (fallback true) to control OSK support, with Windows default true in `all.js`; 153 `config/accessibility.mjs` under the Windows guard still registers and displays the same pref. Parent and fixed-team review adopted these actual OSK paths; main had previously mixed in an autoScroll reader citation, which has been corrected and excluded rather than used as evidence.
- **Inherited boundaries / UNKNOWN:** Windows platform scope and hiding related UI on non-Windows platforms are pre-existing conditions, not new regressions; package/profile template delivery and actual IME/UI behavior remain unverified, with no build/runtime test in this round. The original general reference to toolbar/tab/theme is not expanded into requirements for other features.
- **Status conclusion:** Retain `prefs_only`; no incomplete migration work was found for this OSK setting. Original goal/rules/body are preserved, with only the date updated and this section appended.
