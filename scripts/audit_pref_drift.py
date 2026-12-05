#!/usr/bin/env python3
"""Audit pref drift across 3 surfaces:

  source:   firefox-patch/*/*-prefs.json (preferences key)
  template: firefox-patch/100-custom/prefs-template.js (user_pref lines)
  upstream: firefox-esr-140.9/modules/libpref/init/StaticPrefList.yaml (name)

Reports:
  MISSING — in source, not in template (generate_prefs.py skipped)
  ORPHAN  — in template, not in source (stale ghost)
  UNKNOWN — in source/template, not in upstream (must be patch.* or exception)

Exit 0 clean, 1 drift detected.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path('/home/claude/projects/lacuna/firefox-patch')
ESR = pathlib.Path('/home/claude/projects/lacuna/firefox-esr-153.x')
TEMPLATE = ROOT / '100-custom' / 'prefs-template.js'
STATIC_LIST = ESR / 'modules' / 'libpref' / 'init' / 'StaticPrefList.yaml'

ALLOWED_NEW_NAMESPACES = ('patch.', 'lacuna.')

# Prefs that exist in prefs-template.js but have no source *-prefs.json — added directly by
# generate_prefs.py as bootstrap probes or template-internal markers.
EXPECTED_ORPHAN_TEMPLATE_KEYS = {
    'patch.lacuna.prefs.loaded',  # generate_prefs.py bootstrap probe — template-self-load check
}


def collect_source_prefs() -> dict[str, str]:
    """Map pref_key -> source file path."""
    out: dict[str, str] = {}
    for p in sorted(ROOT.glob('[0-9]*/[0-9]*-prefs.json')):
        try:
            data = json.loads(p.read_text(encoding='utf-8'))
        except Exception as e:
            print(f'WARN unparseable {p}: {e}', file=sys.stderr)
            continue
        prefs = data.get('preferences', {})
        if not isinstance(prefs, dict):
            continue
        rel = str(p.relative_to(ROOT))
        for key in prefs:
            if key in out:
                print(f'WARN duplicate pref {key} in {rel} (already in {out[key]})', file=sys.stderr)
            out[key] = rel
    return out


def collect_template_prefs() -> set[str]:
    if not TEMPLATE.exists():
        print(f'FAIL template missing: {TEMPLATE}', file=sys.stderr)
        sys.exit(2)
    text = TEMPLATE.read_text(encoding='utf-8')
    return set(re.findall(r'user_pref\("([^"]+)"', text))


def collect_upstream_prefs() -> set[str]:
    if not STATIC_LIST.exists():
        print(f'WARN upstream StaticPrefList missing: {STATIC_LIST}', file=sys.stderr)
        return set()
    text = STATIC_LIST.read_text(encoding='utf-8')
    return set(re.findall(r'^- name:\s+(\S+)', text, re.MULTILINE))


def is_allowed_new(key: str) -> bool:
    return any(key.startswith(p) for p in ALLOWED_NEW_NAMESPACES)


def main() -> int:
    src = collect_source_prefs()
    tpl = collect_template_prefs()
    ups = collect_upstream_prefs()

    src_keys = set(src.keys())
    missing = sorted(src_keys - tpl)
    orphan = sorted((tpl - src_keys) - EXPECTED_ORPHAN_TEMPLATE_KEYS)
    # Informational only — StaticPrefList covers compile-time prefs, not all Firefox prefs
    unknown_in_src = sorted(k for k in src_keys if not is_allowed_new(k) and ups and k not in ups)

    print(f'== source prefs.json files: {len({v for v in src.values()})}')
    print(f'== source pref keys:        {len(src_keys)}')
    print(f'== template pref keys:      {len(tpl)}')
    print(f'== upstream StaticPrefList: {len(ups)}')
    print()

    fail = False

    if missing:
        fail = True
        print(f'MISSING ({len(missing)}) — in *-prefs.json but absent from prefs-template.js (run generate_prefs.py):')
        for k in missing:
            print(f'  {k}  <- {src[k]}')
        print()

    if orphan:
        fail = True
        print(f'ORPHAN ({len(orphan)}) — in prefs-template.js but no source prefs.json claims it:')
        for k in orphan:
            print(f'  {k}')
        print()

    if unknown_in_src:
        # Informational only. StaticPrefList covers compile-time static prefs; runtime/dynamic
        # prefs (the majority of Firefox prefs) are absent by design. Use this list to spot
        # truly-removed-upstream keys, not as a drift signal.
        print(f'INFO ({len(unknown_in_src)} prefs not in StaticPrefList.yaml — expected; most Firefox prefs are dynamic, not static)')
        print()

    if not fail:
        print('OK pref drift audit clean (missing=0, orphan=0)')
        return 0

    print(f'FAIL drift detected (missing={len(missing)}, orphan={len(orphan)})')
    return 1


if __name__ == '__main__':
    sys.exit(main())
