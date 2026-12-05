---
number: 100
directory: custom
module: general
status: prefs_only
last_updated: 2026-10-15T12:58:02+08:00
---

# 100-custom-general

## Conclusion

- Patch: none
- Prefs: 100-general-prefs.json
- General browser behavior prefs (homepage, startup, misc UI defaults). No network concerns; prefs-only configuration.

### 2026-10-15 - ESR 153 Non-Audit Check Notes

- **Observed:** Existing JSON only has `general.autoScroll=false`, matching the original 140 artifact (`f78d2371f0c`), and generated `prefs-template.js` retains the same-named boolean false. Sequential read-only review by the fixed three-member team and parent verification found no new migration gap in this item.
- **Observed:** Upstream 140/153 defaults to false on `UNIX_BUT_NOT_MAC` and true on other platforms; 153's `ClickHandlerChild.sys.mjs`, `browser-custom-element.mjs`, and the new `config/accessibility.mjs` still read this pref. The unified false override follows existing behavior; no JSON/source was modified.
- **Inferred / UNKNOWN:** The original description's general reference to homepage/startup does not imply adding other pref requirements; actual package/profile delivery and runtime UI behavior remain unverified, as no build/runtime test was run in this round.
- **Status conclusion:** Retain `prefs_only`; no incomplete work was found in the mapping between this single pref's setting and its readers. Original goal/rules/body are preserved, with only the date updated and this section appended.
