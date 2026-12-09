---
number: 102
directory: browser
module: languages
status: patch_created
patch_file: 102-languages.patch
last_updated: 2026-12-09T15:18:00+08:00
patch_created: 2026-12-09
---

# 102-browser-languages

## Conclusion

- Patch: `102-languages.patch`
- Prefs: `patch.browser.languages.manual_remote.enabled` (default `true`), `intl.multilingual.downloadEnabled` (default `true`), `intl.multilingual.aboutWelcome.languageMismatchEnabled` (default `false`)
- Eliminates unprompted outbound requests to `services.addons.mozilla.org` when opening `about:preferences#paneLanguages` under ESR 153 Settings Redesign, replacing automatic `paneshown` pre-fetching with an explicit user-clicked update button after the Preferred language menu.

## Audit

### Callchain summary
- Trigger 1 (Preferences): Navigating to `about:preferences#paneLanguages` (`browser.settings-redesign.enabled = true`) fires `paneshown` (`e.detail.category == "paneLanguages"`) in `browser/components/preferences/config/languages.mjs` -> `BrowserLanguageRemoteLocalesSetting.get()` -> `LangPackMatcher.mockable.getAvailableLangpacks()` -> `AddonRepository.getAvailableLangpacks()` -> `fetch("https://services.addons.mozilla.org/api/v4/addons/language-tools/...")`, even for English-only users who never touch the language dropdown.
- Trigger 2 (Onboarding mismatch): `AboutWelcomeParent.sys.mjs:374` calls `LangPackMatcher.negotiateLangPackForLanguageMismatch()` when `intl.multilingual.aboutWelcome.languageMismatchEnabled` is `true` (`firefox.js:2901`).

### Decision tree result
- Network? Yes (unprompted AMO API query on pane entry)
- UI entry? Yes (`moz-button` `browserLanguageRemoteUpdate` in `browserLanguage` group)
- Branch: A/switch-gated manual trigger (`patch_created`)
- Status: `patch_created`

### Layer choice
- Selected layer: Settings config & Fluent resource (`browser/components/preferences/config/languages.mjs` and `browser/locales/en-US/browser/preferences/languages.ftl`), preserving native `intl.multilingual.downloadEnabled` for manual use and keeping upstream `onPaneshown` intact behind `patch.browser.languages.manual_remote.enabled`.
- Rationale: Avoids breaking user-initiated language pack lookup (`v153.8.0-l2` decision) while stopping unprompted background fetches on `#paneLanguages` entry; places all UI/FTL changes inside the `.patch` file rather than pipeline scripts.

## Patch Implementation

### Files modified
- `browser/components/preferences/config/languages.mjs` — gates `onPaneshown` auto-fetch behind `Services.prefs.getBoolPref("patch.browser.languages.manual_remote.enabled", true)`, adds `reload()` / loading state on `BrowserLanguageRemoteLocalesSetting`, and adds `browserLanguageRemoteUpdate` (`moz-button`) directly after `browserLanguagePreferred`.
- `browser/locales/en-US/browser/preferences/languages.ftl` — adds `browser-languages-remote-update`, `browser-languages-remote-loading`, and `browser-languages-remote-refresh`.

### Pref controls
- `patch.browser.languages.manual_remote.enabled` (boolean, default `true`)
- `intl.multilingual.downloadEnabled` (boolean, default `true`)
- `intl.multilingual.aboutWelcome.languageMismatchEnabled` (boolean, default `false`)

## Changelog

### 2026-12-09 - Initial patch for manual remote language pack loading in `#paneLanguages`

- Added `102-languages.patch`, `102-languages-prefs.json`, and `102-languages-todo.md` to gate automatic `paneLanguages` AMO language-tools fetching behind `patch.browser.languages.manual_remote.enabled` with an explicit update button after Preferred language.
