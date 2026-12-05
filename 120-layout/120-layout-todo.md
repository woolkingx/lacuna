---
number: 120
directory: layout
module: layout
status: prefs_only
last_updated: 2026-12-02T23:36:35+08:00
---

# 120-layout

## Conclusion

- Patch: none
- Prefs: 120-layout-prefs.json
- Layout engine prefs (`layout.spellcheckDefault = 0` disables automatic spellcheck while preserving manual spellcheck). Font/WebGL fingerprinting belong to `113-gfx`; container fingerprinting belongs to `190-container`.

## Changelog

### 2026-12-02 - Decision Confirmed and Scope Boundaries Clarified (Closed as prefs_only)

- **Owner decision:** Confirmed `120-layout` is solely responsible for `layout.spellcheckDefault = 0` in `120-layout/120-layout-prefs.json` (still effective in ESR 153 `EditorBase.cpp`, while preserving manual spellcheck); font/graphics anti-fingerprinting listed in the historical summary is owned separately by `113-gfx` (`font-echo`, `webgl`) and `190-container`, with no duplicate settings or patches added to this module. Original files backed up in `.trash/120-layout-esr153-20261202/`.
- **Status & pending verification:** Closed as `prefs_only` (`Patch: none`); pending batch generation of `prefs-template.js`, build, and runtime editor spellcheck behavior acceptance.

### 2026-10-15 - ESR 153 Non-Audit Inspection Notes

- **Observed / single actual value:** `120-layout-prefs.json` contains only `layout.spellcheckDefault = int 0`, matching template line 332 in single `0`/type. `modules/libpref/init/StaticPrefList.yaml:11451–11454` has native `default=1` and `mirror: always`; `editor/libeditor/EditorBase.cpp:556–566` honors user checkbox overrides first, then disables automatic spellcheck when `0`. `fixed140` had the same reader logic, so this control was not lost in 153; its existing value is not changed nor are new CSS keys added because of the scope gap.
- **DOM getter eligibility:** `dom/html/nsGenericHTMLElement.cpp:309–359` intentionally does not expose raw pref `0`; branches for explicit `spellcheck` attribute, editable/`textarea`, etc., can return `true`, and `level==2` at the end is only the `input-text` default. A getter returning `true` cannot be taken to mean native `0` failed, nor can `0` be claimed to make all DOM getters `false` or permanently prevent users from enabling manual spellcheck.
- **Original Goal not yet closed:** The original `f78d` body and handbook `modules-index` listed CSS fingerprinting resistance / font rendering rather than spellcheck alone. No corresponding CSS/RFP/font controls exist in the data, so single spellcheck reader/value parity is insufficient to accept the broader original Goal. Existing scopes such as `113-font-echo`/`190-fingerprint` are related, but cannot be unilaterally treated as completed replacements or used to hand off/retire this Goal; mapping and acceptance remained missing, so the Goal was not narrowed to spellcheck to retain a completed-like verdict. Status was therefore changed to `audit_pending`, preserving all original Goals/body and values pending explicit owner coverage/acceptance criteria without deciding new patches or font/CSS strategies here.
- **UNKNOWN / boundaries of this pass:** Only updated `status`/`last_updated` and appended this section, with no `patch_created`/`security_audit` added. No source/JSON/template/policy edits, builds, or runtime tests were performed; profile deployment, manual overrides, and full CSS/font intent remain unverified. This does not claim a new 153 reader bug, nor does data-artifact correctness mask the Goal-to-evidence gap.
