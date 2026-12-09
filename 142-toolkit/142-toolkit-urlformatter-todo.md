---
number: 142
directory: toolkit
module: urlformatter
status: patch_created
patch_file: 142-toolkit-urlformatter.patch
last_updated: 2026-12-08T22:20:00+08:00
patch_created: 2026-03-12
---

# 124-toolkit-urlformatter

## Conclusion

- Patch: 142-toolkit-urlformatter.patch
- Prefs: `142-toolkit-urlformatter-prefs.json` (`patch.privacy.urlformatter.enabled`, default: `true` — protects when enabled)
- Firefox embeds system fingerprinting data (OS, architecture/ABI, CPU, RAM, channel, region, build ID, distribution) into URL template variables (`%OS%`, `%BUILD_TARGET%`, `%OS_VERSION%`, `%SYSTEM_CAPABILITIES%`, etc.) for outgoing service requests. Patch neutralizes 10 template variables across `URLFormatter.sys.mjs` (9 dynamic guards) and `UpdateUtils.sys.mjs` (7 dynamic guards) using P5d-consistent Windows/Linux tokens (`WINNT`/`WINNT_x86_64-msvc`/`Windows_NT 10.0` vs `Linux`/`Linux_x86_64-gcc3`/`Linux`).
- **2026-12-08 (Batch 2 `OPT-11`):** Moved URLFormatter (`OSVersion`, `distribution`) and UpdateUtils (`OSVersion`, `gInstructionSet`) guards from one-shot `ChromeUtils.defineLazyGetter` thunks into dynamic `_defaults` / `formatUpdateURL()` / `getSystemCapabilities()` paths so `patch.privacy.urlformatter.enabled` hot-toggles cleanly; added `BUILD_TARGET` guards; aligned Windows vs Linux tokens to P5d without double URL-encoding; removed redundant `getMemoryMB()`/`getDistributionPrefValue()` checks; retained `UpdateUtils.sys.mjs` defense alongside `--disable-updater` (Principle 2 & 5).

## Changelog

### 2026-12-03 - Status converged to patch_created (ESR 153 port and apply-check confirmed)

- Confirmed that the ESR 153 patch/prefs for this module were migrated in this round and passed `git apply --check`; formally converged status from `audit_pending` to `patch_created`. Original files backed up in `.trash/converge-17-esr153-20261203/`; actual runtime behavior remains to be verified via post-build live tests.

### 2026-12-02 - Decision confirmed and APPBUILDID / BUILD_ID reinforced (Option B)

- **Owner decision:** Keep `LOCALE` (already fixed to `en-US`) and `VERSION` (preserved for support link compatibility) unchanged; add guards for `APPBUILDID` (`URLFormatter.sys.mjs`) and `BUILD_ID` (`UpdateUtils.sys.mjs`) to return `""` when `patch.privacy.urlformatter.enabled = true` (default/fallback), aligning with `PLATFORMBUILDID` to prevent personal build timestamp leaks. Total 17 insertion points (URLFormatter: 9, UpdateUtils: 8).
- **Prefs:** `142-toolkit-urlformatter-prefs.json` keeps `patch.privacy.urlformatter.enabled = true` unchanged.
- **ESR 153 patch rebuild & verification:** Rebuilt `142-toolkit-urlformatter.patch` from scoped `git diff` (`diff --check` clean) against both source files in `firefox-esr-153.x` (`508788b6f83`), then restored both source files with `git apply -R` (SHA256 matches) and passed `git apply --check` (exit 0). Original files backed up in `.trash/142-urlformatter-esr153-20261202/`.
- **Remaining dependencies / UNKNOWN:** Status remains `audit_pending`; not yet actually applied, with build and runtime behavior pending subsequent integration and acceptance.

### 2026-03-12 - Initial creation

- 15 pref guard insertion points across 2 files
- Neutralized variables: OS_VERSION, OS, CHANNEL, DISTRIBUTION, DISTRIBUTION_VERSION, PLATFORMBUILDID, REGION, SYSTEM_CAPABILITIES

### 2026-05-24 - Migrated from 124-toolkit/ to 142-toolkit/

- Directory collision cleanup (handbook topology debt). Patch file renamed `124-toolkit-urlformatter.patch` -> `142-toolkit-urlformatter.patch`; YAML number 124 -> 142.

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / unapplied:** Fully read all 15 guard insertion points (not 15 unique variables): 8 in URLFormatter, 7 in UpdateUtils. Both targets in 153 match HEAD with no hooks, forward check 0 / reverse 1, `exists-and-applied` unmet, so changed to `audit_pending`. In JSON/`template:58`, the pref is actually `true`: artifact protects when `true` and uses native when `false`; original body `default: false` text is preserved, but its semantics/inverted value must not be applied in reverse.
- **Full effects / original values:** In URLFormatter: `OSVersion` = encoded default, `distribution` = `{id/version: default}`, `REGION` = `ZZ`, `PLATFORMBUILDID` = empty, `OS` = `Linux`, `CHANNEL` = `esr`, both `distribution` tokens = `default`; in UpdateUtils: `channel` = `esr`, both `distribution` tokens and helper = `default`, `memory`/`instruction` = `unknown`, `OSVersion` = encoded `Linux 6.12.1-1`. All 8+7 points preserved rather than checking a single getter. `SYSTEM_CAPABILITIES` still composes `ISET:unknown,MEM:unknown`, not an empty string.
- **Unclosed description / lifecycle:** JSON mentions `LOCALE`/`VERSION`, but the artifact does not guard them; `APPBUILDID`/`ABI` etc. remain native, so the 15 points cannot be equated with de-identifying all fingerprints / all service requests. Original broad goal and description are preserved with coverage gaps kept unresolved, without adding new variables, generic values, or narrowing the Goal. Several lazy getters read the flag only on first evaluation and do not guarantee immediate revocation of existing cached values on hot-toggle; this is an existing design boundary and not claimed as PASS across all dynamic modes.
- **Capabilities / ownership:** `formatURL` and `UpdateUtils.formatUpdateURL` perform string substitution and do not by themselves prove actual HTTP/traffic behavior. Disabling Update at compile time does not remove other `URLFormatter` service/manual consumers; disabling updater cannot substitute for the whole two-file Goal, nor expand into a policy blocking all URIs/SDKs. `fixed140` analogous helpers are kept separate from `working140` patched state; existing scope limits are not reported as new ESR 153 omissions.
- **Preservation / status:** Marked `audit_pending` after fixed three-member team and parent verification; preserved full `f78` former 124 body, `cd420` May 24 migration, and `patch_created: 2026-03-12`, without inventing `security_audit`. Only updated `status`/`last_updated` and appended notes; did not modify source/artifact/JSON/template/siblings or run apply/build/runtime tests. Still requires integration of all 15 points / both modes and clarification of broad-description coverage; mechanical applicability does not equal completion.
