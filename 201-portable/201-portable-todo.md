---
number: 201
directory: portable
module: portable
status: patch_created
patch_file: 201-portable.patch
last_updated: 2026-12-03T03:06:15+08:00
patch_created: 2026-01-11
patch_updated: 2026-12-03
---

# 201-portable

## Conclusion

- Patch: 201-portable.patch
- Prefs: 201-portable-prefs.json
- Always-on portable mode: all data stored in `<exe_dir>/data/`. Patch inserts portable path logic at the top of `GetUserDataDirectoryHome()` with auto-creation and logging. No mode toggle; Lacuna is always portable.

## Changelog

### 2026-12-03 - Rebuilt 201-portable.patch for ESR 153 and fixed cross-platform UTF-8 log (closed as patch_created)

- Rebuilt `201-portable.patch` per owner decision for ESR 153 `toolkit/xre/nsXREDirProvider.cpp` (`L1107` `GetUserDataDirectoryHome()`), fully preserving always-on portable mode, `<exe_dir>/data/`, `0700` auto-creation, and `ALREADY_EXISTS` handling.
- Fixed cross-platform compilation format issue: changed `%ls` + `path.get()` (UTF-16 `char16_t*`) in `printf` to `%s` + `NS_ConvertUTF16toUTF8(path).get()`, ensuring consistent compilation and logging across Windows/Linux/macOS.
- Original files backed up to `.trash/201-portable-esr153-20261203/`; `nsXREDirProvider.cpp` restored (`sha256` matches), `git apply --check` passed; actual compilation and `<exe_dir>/data/` portable execution deferred to post-build live test verification.

### 2026-03-14 - Rebuilt patch for ESR 140

- Original delta patch assumed pre-existing portable base code (from firefox-release)
- Regenerated as complete insertion (38 lines) against clean ESR 140 source
- Logic unchanged; verified with `git apply --check`

### 2026-01-18 - Added logging

- Printf logging for portable data directory path

### 2026-01-11 - Initial creation

- Portable mode via `GetUserDataDirectoryHome()` override

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Full Goal / Assets:** Preserve always-on mode, no mode toggle, `binary/data` path, auto-create, Jan 18 logging, and 38-line full insertion; `preferences={}` in `201-portable-prefs.json` is intentional, so do not create a new pref or fallback disable policy. This is not just a hunk check, nor does it revert portable mode to OS default profile paths.
- **Application Gaps:** 153 target `toolkit/xre/nsXREDirProvider.cpp` matches HEAD; forward check exit 0 only proves applicability, while reverse exit 1 is FAIL; the original portable block is not applied. Native `GetUserDataDirectoryHome:1107+` still uses OS home/cache without this portable behavior. Reading the same function in fixed 140 `7f9ec29..` also showed no portable code, and the file reviewer retracted ambiguous reverse-checks; working 140 cannot substitute for fixed upstream or 153 integration evidence.
- **Path / Branches:** 153 `Initialize:143-153` uses `XRE_GetBinaryPath->GetParent(mGREBinDir)`, so the anchor is the binary parent (on Mac, `Contents/MacOS` rather than `.app` parent). The artifact obtains `dir/data` at the start of `GetUserDataDirectoryHome` and returns + logs on existing / `create0700` / `ALREADY_EXISTS`, allowing normal/local callers to share this home; however, `Clone`/`Append`/`Create` failures can fall through to native behavior, and `Exists` result / whether target is a directory are not fully checked. These are pre-existing always-on guarantee gaps in the artifact, not claimed as new 153 regressions, nor fixed or policy-changed on our own.
- **Boundaries / Logging:** `MOZ_APP_DATA` / `MOZ_LOCAL_APP_DATA` and cached/explicit profile paths in `GetUserDataDirectory:1234+` are handled before home or separately, so this home override alone cannot claim all profiles, cache, or arbitrary OS downloads/secrets are contained. Preserved the full original Goal and explicit manual path boundaries without deciding for the owner to block manual paths. Cross-platform logging risk of `%ls` with `nsString` UTF-16 is also retained as pending verification, without claiming compilation already failed or runtime leakage was observed.
- **Status / Preservation:** All three members and parent confirmed the whole Goal is not yet complete and changed `patch_created` to `audit_pending`; original `f78` body preserved verbatim, `patch_created` Jan 11 / `patch_updated` Mar 14 unchanged, no new `security_audit`. Only updated `status` / `last_updated` / appended facts; did not modify source/pref/artifact, apply, build, run runtime tests/profile operations, or commit. Authorized fixes and acceptance for full paths, local-cache, error handling, logging, and delivery are still required.
