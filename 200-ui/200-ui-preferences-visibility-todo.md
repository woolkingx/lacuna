---
number: 200
directory: ui
module: preferences-visibility
status: patch_created
patch_file: 200-ui-preferences-visibility.patch
last_updated: 2026-12-05T21:05:00+08:00
patch_created: 2026-12-05
---

# 200-ui-preferences-visibility

## Conclusion

- Patch: 200-ui-preferences-visibility.patch
- Prefs: 200-ui-preferences-visibility-prefs.json
- Hides disabled `about:preferences` categories (`Account and sync`, `Passwords and autofill`, `AI controls`) when both their dedicated `patch.ui.preferences.*.hide` switch is `true` AND the underlying feature prefs are disabled.
- Restoring any underlying feature pref (or setting the `patch.ui.preferences.*.hide` switch to `false` in `about:preferences#lacuna`) restores the corresponding Settings category.
