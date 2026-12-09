---
number: 201
directory: portable
module: portable
status: patch_created
patch_file: 201-portable.patch
last_updated: 2026-12-08T23:10:00+08:00
patch_created: 2026-01-11
patch_updated: 2026-12-08
---

# 201-portable

## Conclusion

- Patch: 201-portable.patch
- Prefs: 201-portable-prefs.json (`patch.portable.cache_tilde.enabled: true` for JS cache/JSON `~/` contraction/expansion; portable `<exe_dir>/data/` mode itself remains always-on)
- Always-on portable mode: all data stored in `<exe_dir>/data/` (`MOZ_APP_DATA` respected when explicitly set), with a fixed Lacuna portable install hash (`"lacuna-portable"`), `.ini` & extension cache/JSON read/write `~/` (`<GREBinDir>`) equivalence (`profiles.ini`, `compatibility.ini`, `webext.sc.lz4`, `addonStartup.json.lz4`, `extensions.json`), Linux `$HOME/.mozilla` decoupling, disk profile pre-scan recovery, and unified `DirectoryService` resolution in `AddonManagerStartup.cpp` (`app-profile`, `app-system-profile`, `app-global`), leaving external `--profile` paths and `MultiInstanceLock` isolated.

## Changelog

### 2026-12-08 - C++ nsIXREDirProvider IDL SSOT consolidation & edge-case fixes (OPT-18)

- Extended `toolkit/xre/nsIXREDirProvider.idl` and `toolkit/xre/nsXREDirProvider.cpp` with scriptable SSOT members (`portableDataMode`, `portableAnchorDirectory`, `contractPortablePath`, `expandPortablePath`) plus POD-bool `ResolvePortableDataDir()` caching (`sPortableResolved` / `sPortableActive`, reset in `ClearUserDataProfileDirectoryFromGTest()`), eliminating repeated `data/` `stat()` calls and shutdown leak-check risks.
- Extracted `TryContractUnderAnchor()` inside `nsXREDirProvider.cpp` so both `ToPortableTildePath()` (preserving `GetPersistentDescriptor()` fallback for `profiles.ini`) and XPCOM `ContractPortablePath()` (returning `""` outside `GreBinD`) share one containment/traversal-validated path.
- Updated `toolkit/mozapps/extensions/AddonManagerStartup.cpp` (`Addon::FullPath()`) with `ResolvePortableTildeFile()` calling `@mozilla.org/xre/directory-provider;1` (`ExpandPortablePath()`) fail-fast via `MOZ_TRY` for both `addon.path` and non-unified `InstallLocation.Path()` `~/` values (no fallback to `NS_NewLocalFile`/`AppendRelativePath`).
- Migrated parent-process JS callers in `Extension.sys.mjs` (`contractPortableURI`/`expandPortableURI`), `ExtensionCommon.sys.mjs` (preserving `Services.cpmm.sharedData` child-process fallback), `XPIDatabase.sys.mjs`, and `XPIProvider.sys.mjs` (with isolated `try/catch` guards on `path` and `rootURI`) to `Ci.nsIXREDirProvider`, and fixed `Extension.cachePermissions()` to re-contract expanded `schemaURLs` back to `~/`/`jar:~/` before persisting `StartupCache.manifests`.
- Verified static gates, JS syntax/behavioral unit tests (including `experiment_apis`, `cachePermissions()`, and `WINNT` URI round-trip), `git apply -R --check`, clean `FIREFOX_153_8_0esr_RELEASE` forward+reverse apply (`10` files), and independent `wx-review` (`PASS`); full dual-OS `-j1` build (including XPIDL header/XPT generation) and Portable E2E remain deferred to the post-optimization build stage.

### 2026-12-08 - Option A portable ~/ cache/JSON conversion (`patch.portable.cache_tilde.enabled`)

- Updated `201-portable-prefs.json` with `patch.portable.cache_tilde.enabled = true` (toggleable default-true switch controlling `~/` contraction for extension cache/JSON persistence; always-on `<exe_dir>/data/` mode remains permanent).
- Updated `toolkit/components/extensions/Extension.sys.mjs` (`ExtensionData.parseManifest()`, `Extension.parseManifest()`) and `toolkit/components/extensions/ExtensionCommon.sys.mjs` (`SchemaAPIManager.initModuleData()`) so `StartupCache.manifests` (`webext.sc.lz4`) contracts `GreBinD`-anchored `file://` / `jar:file://` `experiment_apis` module & schema URLs to `~/` / `jar:~/` on cache write (`patch.portable.cache_tilde.enabled && !MOZ_APP_DATA && GreBinD/data isDirectory`) and expands `~/` / `jar:~/` dynamically on parent/child deserialization without modifying `XPCOMUtils.sys.mjs` or IDLs.
- Updated `toolkit/mozapps/extensions/internal/XPIProvider.sys.mjs` (`XPIStateLocation.toJSON()`/`restore()`, `XPIState.toJSON()`/constructor) and `toolkit/mozapps/extensions/internal/XPIDatabase.sys.mjs` (`AddonInternal.toJSON()`, `XPIDatabase.parseDB()`) using native `GreBinD`, `nsIFile.getRelativeDescriptor`/`setRelativeDescriptor` (with traversal validation), and `Services.io.newFileURI` to contract/expand `addonStartup.json.lz4` and `extensions.json` paths & `rootURI` across portable folder moves without relocation warnings.
- Original `201-portable.patch` backed up to `.trash/201-portable-cache-tilde-20261208/201-portable.patch`.

### 2026-12-08 - .ini ~/ equivalence, profile recovery, and AddonManagerStartup unified DirectoryService lookup (Plan v5 M1-M4)

- Updated `toolkit/xre/nsXREDirProvider.{h,cpp}` with hardened `GetPortableAnchorDir()` (`gDirServiceProvider->GetGREBinDir()` primary before XPCOM init, `NS_GRE_BIN_DIR` fallback), `EqualOrContains()`, `ToPortableTildePath()`, `FromPortableTildePath()` (strict validation rejecting `"~foo"`, `'\\'`, leading `'/'`, and `"."`/`".."` traversal, plus `\\?\` / junction fallback to persistent descriptor), `ResolveDescriptorWithTilde()`, and `ShouldUsePortableTildeForProfile()` (`!MOZ_APP_DATA && IsPortableDataMode() && EqualOrContains(greBinDir, profileDir)`).
- Decoupled Linux portable `nsXREDirProvider::AppendProfilePath()` from host `$HOME/.mozilla` (`LegacyHomeExists()` / `IsForceLegacyHome()`) while preserving legacy `<GREBinDir>/data/.lacuna/lacuna` reuse only when `!aLocal` (`ProfD`), keeping `ProfLD` at `data/lacuna/lacuna`.
- Updated `toolkit/profile/nsToolkitProfileService.cpp`: `IsProfileForCurrentInstall()` expands `~/` in `LastPlatformDir`; `Init()` expands `~/` in `!isRelative` entries, recovers broken/cross-OS portable `IsRelative=0` entries by leaf under `<ProfilesRootDir>` even when `NS_NewLocalFileWithPersistentDescriptor` returns `NS_FAILED(rv)` (excluding `"~*"`), matches `[Install*]` `Default=` against normalized descriptor, pre-normalization `filePath`, `~/`, and leaf with Windows case/`/` normalization, and syncs `Default=`; `GetProfileDescriptor()` contracts non-`mAppData` profiles inside `<GREBinDir>` to `~/`; `SelectStartupProfile()` enforces `!mStartWithLast` prior to recovery, runs portable `[Install*]` recovery and deterministic `<ProfilesRootDir>` disk pre-scan (`CreateUniqueProfile()`, excluding `Crash Reports`/`Pending Pings`/`Profile Groups`/`minidumps`), and handles dangling non-empty `Default=` recovery.
- Updated `toolkit/xre/nsAppRunner.cpp` (`CheckCompatibility()`, `WriteVersion()`, `XRE_mainStartup()`): gates `~/` contraction and silent `aNeedsTildeRewrite` legacy `compatibility.ini` rewrite strictly via `ShouldUsePortableTildeForProfile(aProfileDir)` so external `--profile` directories keep standard persistent descriptors and cache/storage invalidation is never falsely triggered on folder move.
- Updated `toolkit/mozapps/extensions/AddonManagerStartup.cpp`: stores `InstallLocation` key `mName` and resolves `"app-profile"`, `"app-system-profile"`, and `"app-global"` via `NS_GetSpecialDirectory` (`NS_APP_USER_PROFILE_50_DIR`, `XRE_ADDON_APP_DIR`) inside `Addon::FullPath()` before falling back to `mLocation.Path()`, eliminating false `missing = true` pruning for `locale` language packs and `app-global` addons without modifying JSON formats or `.sys.mjs` files.
- Original patch backed up to `.trash/201-portable-20261208/201-portable.patch`; `git apply -R --check` passed cleanly; Linux/Windows builds and E2E matrix deferred to authorized M5.

### 2026-12-07 - Relative portable install hash and l0-l2 / moved-folder profile migration (Plan M1)

- Added `nsXREDirProvider::ResolvePortableDataDir()` / `nsXREDirProvider::IsPortableDataMode()` (`toolkit/xre/nsXREDirProvider.h`, `toolkit/xre/nsXREDirProvider.cpp`) checking `!MOZ_APP_DATA`, `<GREBinDir>/data` directory type (including in `NS_ERROR_FILE_ALREADY_EXISTS`), and reusing it inside `GetUserDataDirectoryHome()` so `mTempData`/`ProfLD` never leaks into `<exe_dir>/data/` when `MOZ_APP_DATA` is set; updated `nsXREDirProvider::GetInstallHash()` to hash `u"lacuna-portable"_ns` in portable mode while keeping `nsXREDirProvider::GetLegacyInstallHash()` and global `::GetInstallHash()` (`MultiInstanceLock.cpp`) path-based so concurrent separate Lacuna folders do not contend on instance locks.
- Updated `nsToolkitProfileService::SelectStartupProfile()` (`toolkit/profile/nsToolkitProfileService.cpp`) to migrate pre-existing `l0-l2` / relocated portable profiles (`Install*` target uniqueness / `mNormalDefault` with `Exists && IsDirectory`, `SetDefaultProfile` / `[Install*]` copy, `mIsFirstRun = false`, `Flush`, plus `XRE_PROFILE_PATH` first-run restart guard).
- Accepted Windows trade-off (`Mn1`): `WinTaskbar.cpp` and `ToastNotification.cpp` call `gDirServiceProvider->GetInstallHash()`, sharing one Lacuna portable AppUserModelID across portable folders on Windows without affecting profile or process isolation.
- Original patch backed up in `.trash/m1-portable-20261207/`; `git apply -R --check` passed; build and live move/multi-instance acceptance pending M6-M7.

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
