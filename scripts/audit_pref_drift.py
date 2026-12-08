#!/usr/bin/env python3
"""Audit pref drift across 3 surfaces:

  source:   firefox-patch/**/*-prefs.json (preferences key)
  defaults: firefox-patch/100-custom/00-lacuna.js (pref(...) lines)
  upstream: firefox-esr-153.x/modules/libpref/init/StaticPrefList.yaml (name)

Reports:
  MISSING — in source (and not exempt), missing from 00-lacuna.js
  ORPHAN  — in 00-lacuna.js, not in source (stale ghost or leaked exempt key)
  UNKNOWN — in source, not in StaticPrefList.yaml (expected; most Firefox prefs are dynamic)

Exit 0 clean, 1 drift detected.
"""
import json
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ESR = pathlib.Path(os.environ.get('LACUNA_ESR_DIR', str(ROOT.parent / 'firefox-esr-153.x')))
TEMPLATE = ROOT / '100-custom' / '00-lacuna.js'
STATIC_LIST = ESR / 'modules' / 'libpref' / 'init' / 'StaticPrefList.yaml'
EXCLUDE_DIRS = {'.cleanup', '.backup', '.trash', '.git', '__pycache__'}

ALLOWED_NEW_NAMESPACES = ('patch.', 'lacuna.')

# Prefs that exist in 00-lacuna.js but have no source *-prefs.json — added directly by
# generate_prefs.py as bootstrap probes or default-branch load markers.
EXPECTED_ORPHAN_TEMPLATE_KEYS = {
    'patch.lacuna.prefs.loaded',  # generate_prefs.py bootstrap probe — default-branch load check
}

# Option A: Exempt from 00-lacuna.js Default branch so clearUserPref() restores upstream defaults.
DEFAULT_BRANCH_EXEMPT_KEYS = {
    'identity.fxaccounts.auth.uri',
    'identity.fxaccounts.remote.root',
    'identity.fxaccounts.remote.profile.uri',
    'identity.fxaccounts.remote.oauth.uri',
    'identity.fxaccounts.remote.pairing.uri',
    'identity.sync.tokenserver.uri',
    'identity.fxaccounts.autoconfig.uri',
}


def collect_source_prefs() -> dict[str, str]:
    """Map pref_key -> source file path via pruned recursive walk."""
    out: dict[str, str] = {}
    matched: list[pathlib.Path] = []
    for root, dirs, files_in_dir in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDE_DIRS)
        for fname in files_in_dir:
            if fname.endswith('prefs.json'):
                matched.append(pathlib.Path(root) / fname)

    for p in sorted(matched):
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
        print(f'FAIL default prefs file missing: {TEMPLATE}', file=sys.stderr)
        sys.exit(2)
    text = TEMPLATE.read_text(encoding='utf-8')
    return set(re.findall(r'^\s*pref\("([^"]+)"', text, re.MULTILINE))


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
    expected_default_keys = src_keys - DEFAULT_BRANCH_EXEMPT_KEYS
    missing = sorted(expected_default_keys - tpl)
    orphan = sorted((tpl - expected_default_keys) - EXPECTED_ORPHAN_TEMPLATE_KEYS)
    leaked_exempt = sorted(tpl & DEFAULT_BRANCH_EXEMPT_KEYS)
    # Informational only — StaticPrefList covers compile-time prefs, not all Firefox prefs
    unknown_in_src = sorted(k for k in src_keys if not is_allowed_new(k) and ups and k not in ups)

    print(f'== source prefs.json files: {len({v for v in src.values()})}')
    print(f'== source pref keys:        {len(src_keys)}')
    print(f'== 00-lacuna.js pref keys:  {len(tpl)} (exempt Option A: {len(DEFAULT_BRANCH_EXEMPT_KEYS)})')
    print(f'== upstream StaticPrefList: {len(ups)}')
    print()

    fail = False

    if missing:
        fail = True
        print(f'MISSING ({len(missing)}) — in *-prefs.json but absent from 00-lacuna.js (run generate_prefs.py):')
        for k in missing:
            print(f'  {k}  <- {src[k]}')
        print()

    if orphan or leaked_exempt:
        fail = True
        print(f'ORPHAN ({len(orphan)}) / EXEMPT-LEAK ({len(leaked_exempt)}) in 00-lacuna.js:')
        for k in orphan:
            print(f'  ORPHAN: {k}')
        for k in leaked_exempt:
            print(f'  EXEMPT_LEAK: {k}')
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
