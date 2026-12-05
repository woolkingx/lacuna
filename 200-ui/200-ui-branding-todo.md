---
number: 200
directory: ui
module: branding
status: patch_created
patch_file: 200-ui-branding.patch
last_updated: 2026-12-03T03:08:07+08:00
patch_created: 2026-03-13
---

# 200-ui-branding

## Conclusion

- Patch: 200-ui-branding.patch
- Prefs: none
- Replaces Firefox brand strings with Lacuna in `browser/branding/official/locales/en-US/`. 7 strings in brand.ftl + 3 in brand.properties = 10 total. Trademark notice cleared. Technical strings (gecko, syncBrandShortName) unchanged.

## Changelog

### 2026-12-03 - Closed as patch_created (confirmed ESR 153 apply-check passed)

- Confirmed `200-ui-branding.patch` (four targets: `configure.sh`, `brand.ftl`, `brand.properties`, `config/create_rc.py`) passed ESR 153 `git apply --check`; kept the original patch and closed as `patch_created`.
- Original files backed up in `.trash/200-ui-branding-esr153-20261203/`; actual patch application, compilation, and brand string/icon rendering remain to be verified via integration and post-build live tests.

### 2026-03-13 - Initial creation

- brand.ftl: shorter/short/shortcut/full/product-name/vendor -> Lacuna, trademarkInfo cleared
- brand.properties: shorterName/shortName/fullName -> Lacuna

### 2026-10-15 - ESR 153 non-audit check notes

- **Observed / four targets unapplied:** Forward check 0 / reverse 1; official `configure.sh`, `brand.ftl`, `brand.properties`, and `config/create_rc.py` all match HEAD. All 7 FTL effects (6 `Lacuna` values and empty `trademarkInfo` expression) + 3 properties `Lacuna` values are unimplemented; changed to `audit_pending` per `exists-and-applied` without treating artifact existence or mechanical applicability as completing all 10 items.
- **Full payload / unresolved scope:** Beyond the original 10 locale effects, the artifact also changes `DISPLAYNAME`/`BASENAME=Lacuna`, `REMOTINGNAME=lacuna`, and `except (MissingVCSTool, Exception)` in `create_rc.py`. All four targets already existed in the `f78` historical artifact and were not newly added in 153; these exceed the original locale text description and are all preserved pending scope verification without unauthorized removal or assuming broad exception handling is required/authorized for the branding Goal. Original technical `gecko`/`sync` exclusions are preserved; the two current `en-US` targets do not contain those symbols, so their values cannot be claimed as measured or extended to modify other technical strings.
- **Actual selection / verification boundaries:** Both root `mozconfigs:10` explicitly pass `--with-branding=browser/branding/official`; `toolkit/moz.configure:3256-3274` still accepts `with-branding` without an official flag, so one must not claim `enable-official` is required to use the official path or misidentify the current selection as unofficial. This proves only config selection, not built/verified generated UI or all locales/assets, nor does it mark other rebrand/packaging scope as complete.
- **Preservation / status:** Marked `audit_pending` after fixed three-member team and parent verification; `f78` full original Goal/body and `patch_created: 2026-03-13` remain unchanged without inventing `security_audit`. Did not modify source/artifact/branding selection/assets/prefs/siblings or run apply/build/runtime tests; full integration of original effects and clarification of extra scope remain pending, with no new branding/l10n/error-handling policy added.
