---
number: 142
directory: toolkit
module: breakpad
status: prefs_only
last_updated: 2026-10-15T17:24:20+08:00
---

# 142-toolkit-breakpad

## Conclusion

- Patch: none
- Prefs: 142-breakpad-prefs.json
- Breakpad crash reporting prefs. Disables crash report submission to Mozilla. No source patch needed.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / Actual pref effect:** Own JSON and template only have `breakpad.reportURL=""`; comments at `browser/app/profile/firefox.js:1550-1551` explicitly specify the `about:crashes` link, and `CrashReports.sys.mjs:13-18` and `toolkit/crashreporter/content/crashes.js:42-53` use URL validity to control report lists/links. It is not an upload endpoint; an empty value alone cannot be used to claim all transport is disabled for the original submission-disable Goal. fixed140 has the same pref role, with no 153 rename/removal found.
- **Goal -> Existing effective control, no new policy chosen:** What directly corresponds to submission-disable is `--disable-crashreporter` already present and unchanged in HEAD at `firefox-patch/mozconfig:23-25` and `mozconfig.linux:22-24`; `toolkit/moz.configure:3474-3482` maps the option to `MOZ_CRASHREPORTER`, and `toolkit/crashreporter/moz.build:31/100` packages native crash components/`CrashSubmit`/`CrashReports` only in the enabled branch. When built with existing compile-off settings supplied, this entry shows no owned gap requiring a new source patch, so bounded `prefs_only` is retained; do not rely on literal `export MOZ_CRASHREPORTER=0` as an independent global guarantee, nor re-decide whether to enable the reporter.
- **Other entrypoints / not equivalent to full shutdown:** `CrashSubmit.sys.mjs:127+` takes the POST endpoint from `extra.ServerURL`/`MOZ_CRASHREPORTER_URL`, and Rust `config.rs:205/258-263` takes `report_url` from env/extra without reading own `reportURL`. Shared browser's `autoSubmit2=false`/`sendReport=false` are separate JS auto/UI defaults, while reporter-enabled variants still have manual consent paths, native `submit_report` default `true`, env auto-submit, etc.; do not pass them off as a whole-client gate, add new endpoint bans, or re-enable a disabled reporter. Local dumps/metrics are not upload evidence; Glean/OS have separate owners.
- **Config readiness vs. actual outcome separated:** `apply_patches.py:86-88` supplies root config to `.mozconfig`; currently exact 153 `.mozconfig`/`mozconfig.linux` paths have no files—do not claim builds already used that config or conversely claim all other `MOZCONFIG` paths do not exist. This is a pending shared deployment/build acceptance item, so do not blanket-downgrade this entry's metadata solely for being unbuilt. Source/config readers were verified, while actual build flags/binary/profile/network remain UNKNOWN; unbuilt and no runtime tests, so do not claim all variants/SDK/system-wide network-free status.
- **Preserved and changed:** Original Goal, full `f78d` body, empty value, and existing compile-off decision preserved; only updated `last_updated` and appended this section without modifying source/prefs/patch/config/siblings. Originally had no `patch_created`/`security_audit`, so did not import sibling dates.
