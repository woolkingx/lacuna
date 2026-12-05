---
number: 142
directory: toolkit
module: update
status: prefs_only
last_updated: 2026-12-03T00:12:42+08:00
---

# 142-toolkit-update

## Conclusion

- Patch: none (superseded by compile-time `--disable-updater` in mozconfig)
- Prefs: 142-update-prefs.json
- Firefox auto-update connects to aus5.mozilla.org periodically. Disabled at compile time via mozconfig. Runtime prefs provide defense-in-depth.

## Changelog

### 2026-12-03 - Confirmed compile-time disablement as primary defense and fixed runtime DID JSON (closed as prefs_only)

- **Owner decision:** Keep compile-time `--disable-updater` in `mozconfig`/`mozconfig.linux` (plus `--disable-update-agent` on Windows) as the primary defense (ESR 153 excludes the `toolkit/mozapps/update` subtree), and do not revive the retired `142-toolkit-update.patch` (`Patch: none`).
- **Prefs fix:** Corrected `142-toolkit/142-update-prefs.json` from the misused `"prefs"` wrapper to the standard `"preferences"` wrapper, removed the `patch.app.update.enabled` dead key retired along with the old patch, and added effective native runtime defense-in-depth keys `app.update.auto: false` and `app.update.service.enabled: false` (aligned with `142-toolkit-prefs.json`). Original file backed up in `.trash/142-update-esr153-20261203/`.
- **Status & pending checks:** Closed as `prefs_only`; still pending batch generation of `prefs-template.js`, build artifacts (confirming no updater binary/timer), and runtime acceptance.

### 2026-03-12 - Patch removed

- Original `142-toolkit-update.patch` obsoleted by compile-time `--disable-updater`
- Runtime prefs retained as defense-in-depth

### 2026-01-09 - Original patch created

- Intercepted UpdateService.sys.mjs (now superseded)

### 2026-10-15 - ESR 153 non-audit check notes

- **Primary compile-off effective:** `--disable-updater` in both root mozconfigs controls `MOZ_UPDATER` via `build/moz.configure/update-programs.configure:16-22`; `toolkit/moz.build:37-38` excludes all of `mozapps/update`, so services/auto timers in that subtree's `components.conf`/`nsUpdateService.manifest` are not registered, and `package-manifest:383-389` and `BrowserGlue` have additional `MOZ_UPDATER` gates. Root also sets `disable-update-agent`, which is N/A on Linux; compile-off was not marked failed merely because runtime/binary is UNKNOWN. `toolkit/toolkit.mozbuild:59` covers only `bspatch`/`Zucchini` and must not be confused with the whole-subtree gate.
- **Full Goal still unclosed:** Original Conclusion explicitly states `Runtime prefs provide defense-in-depth` and this layer cannot be dropped solely because primary is established. Local `142-update-prefs.json` used `prefs` instead of `preferences` wrapper and was skipped by `generate_prefs.py:53-55`; `custom true` in the template actually came from the master 13-key set. The sole `patch.app.update.enabled` reader was retired per the Mar 12 design and has no reader in current source/authored patches; `app.update.enabled` is also retired, and `app.update.auto` is a download/installation setting (with installation-specific branches), not a complete disablement of checking. Therefore active runtime-DID/pipeline claims lacked evidence and status was set to `audit_pending` per unfulfilled requirement rules, not downgraded solely for a dead key.
- **Existing decisions preserved:** The old patch was explicitly superseded by compile-off; keep that authorized history instead of auto-reviving guards or adding new policies. Without `MOZ_UPDATER`, the JSON `manual-updates` descriptor has no About Dialog updater path support and cannot be claimed as still working or restored on its own. This differs in scope from `master-index`, which only manages data and delegates source effects; do not propagate this entry's DID gap into `master` being wholly incomplete.
- **Verification / preservation:** Marked `audit_pending` after fixed three-member team and parent verification of both primary and DID layers; original `f78d` full Goal/body and Jan 09 creation / Mar 12 removal changelogs remain unchanged, without inventing `patch_created`/`security_audit` from changelogs. Did not modify configs/source/JSON/template/siblings or run apply/build/runtime tests; effective package/binary/traffic remain unknown and cannot be claimed as all-OS updater disabled. Follow-up must clarify and fulfill the original DID requirement rather than shrinking the Goal or patching implementation before rationale.
