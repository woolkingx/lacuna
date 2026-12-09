---
number: 102
directory: browser
module: window-title
status: patch_created
patch_file: 102-window-title.patch
last_updated: 2026-12-08T22:15:00+08:00
patch_created: 2026-12-03
---

# 102-browser-window-title

## Conclusion

- Patch: `102-window-title.patch` (masks `contentTitle` in `browser/components/tabbrowser/content/tabbrowser.js` `getWindowTitleForBrowser` based on `patch.browser.window_title.generic`; updated 2026-12-08 to fail-closed fallback `true` with `// LACUNA PATCH` markers)
- Prefs: `102-window-title-prefs.json` (`patch.browser.window_title.generic = true`)
- References the **Generic Window Titles** opt-in privacy feature added in Mullvad Browser 16.0 / Tor Browser 16.0 (based on ESR 153): fixes the window title bar to a generic string so other local applications or OS APIs cannot snoop on the currently browsed webpage via the window title.

## Audit

### Observed & External Reference
- Mullvad Browser 16.0 / Tor Browser 16.0 (ESR 153 base) provide an opt-in option under *Settings → Privacy and security → Protections from third-party applications*, replacing dynamic webpage titles with a generic string when enabled (kept off by default to avoid impacting screen readers and multi-window identification).
- Lacuna currently has no corresponding patch or pref control.

### Pending decisions
1. Confirm whether Lacuna needs a similar opt-in `patch.*` pref and `200-ui` toggle (default `false` or `true`), or list it as a future enhancement out of scope for this round (`no_patch_needed` / `wontfix`).
