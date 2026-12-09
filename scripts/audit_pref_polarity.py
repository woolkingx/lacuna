#!/usr/bin/env python3
"""audit_pref_polarity.py — find inverted polarity or fail-open fallbacks for patch.* prefs.

Doctrine: patch.* pref true => patch active (defense ON) and fail-closed default `true`.
Therefore:
  - C++/Rust: canonical guard is `if (StaticPrefs::patch_xxx())`.
  - JS/MJS:   canonical call is `Services.prefs.getBoolPref("patch.xxx", true)` without
              silent negation of the defense toggle or fail-open `false` fallback.

Use `--strict` to exit non-zero if any JS fail-open fallback (`false` or omitted) is found.
"""
import argparse
import re
import sys
from pathlib import Path

from pref_common import EXCLUDE_DIRS

PATCH_ROOT = Path(__file__).resolve().parent.parent
PREF_CALL = re.compile(
    r'(?:StaticPrefs::(patch_[a-zA-Z0-9_]+)\s*\(\s*\)|static_prefs::pref!\(\s*"(patch\.[^"]+)"\s*\))'
)
GUARD_NEG = re.compile(
    r'if\s*\(?\s*!\s*(?:(?:mozilla::)?StaticPrefs::(patch_[a-zA-Z0-9_]+)\s*\(\s*\)|static_prefs::pref!\(\s*"(patch\.[^"]+)"\s*\))'
)
GUARD_POS = re.compile(
    r'if\s*\(?\s*(?:(?:mozilla::)?StaticPrefs::(patch_[a-zA-Z0-9_]+)\s*\(\s*\)|static_prefs::pref!\(\s*"(patch\.[^"]+)"\s*\))'
)
JS_BOOL_GET = re.compile(
    r'(!\s*)?Services\.prefs\.getBoolPref\(\s*["\'](patch\.[^"\']+)["\'](?:\s*,\s*(true|false))?\s*\)'
)


def _added_lines_with_map(patch_text: str) -> tuple[str, list[int]]:
    """Join added patch lines (`+` non-header) and map each line index -> 1-based patch line."""
    bodies: list[str] = []
    orig_lines: list[int] = []
    for lineno, line in enumerate(patch_text.splitlines(), 1):
        if not line.startswith('+') or line.startswith('+++'):
            continue
        bodies.append(line[1:])
        orig_lines.append(lineno)
    return '\n'.join(bodies), orig_lines


def _offset_to_lineno(joined: str, orig_lines: list[int], offset: int) -> int:
    idx = joined.count('\n', 0, offset)
    return orig_lines[idx] if idx < len(orig_lines) else 0


def scan(patch_root: Path = PATCH_ROOT):
    negatives = []
    positives = []
    other = []
    js_positives = []
    js_negatives = []
    js_fail_open = []

    for patch in sorted(patch_root.glob('*/*.patch')):
        rel = patch.relative_to(patch_root)
        if any(part in EXCLUDE_DIRS or part.startswith('.') for part in rel.parts):
            continue
        text = patch.read_text(errors='replace')
        for lineno, line in enumerate(text.splitlines(), 1):
            if not line.startswith('+') or line.startswith('+++'):
                continue
            body = line[1:]
            if 'StaticPrefs::patch_' not in body and 'static_prefs::pref!("patch.' not in body:
                continue
            mneg = GUARD_NEG.search(body)
            mpos = GUARD_POS.search(body)
            if mneg:
                pref = mneg.group(1) or mneg.group(2)
                negatives.append((rel, lineno, pref, body.strip()))
            elif mpos:
                pref = mpos.group(1) or mpos.group(2)
                positives.append((rel, lineno, pref, body.strip()))
            else:
                m = PREF_CALL.search(body)
                if m:
                    other.append((rel, lineno, m.group(1) or m.group(2) or m.group(0), body.strip()))

        joined, orig_lines = _added_lines_with_map(text)
        for m in JS_BOOL_GET.finditer(joined):
            neg_prefix, pref, fallback = m.group(1), m.group(2), m.group(3)
            lineno = _offset_to_lineno(joined, orig_lines, m.start())
            snippet = ' '.join(m.group(0).split())
            if fallback != 'true':
                js_fail_open.append((rel, lineno, pref, fallback or '<omitted>', snippet))
            if neg_prefix:
                js_negatives.append((rel, lineno, pref, snippet))
            else:
                js_positives.append((rel, lineno, pref, snippet))

    return negatives, positives, other, js_positives, js_negatives, js_fail_open


def main(argv=None):
    parser = argparse.ArgumentParser(description='Audit patch.* polarity and JS fallbacks.')
    parser.add_argument('--strict', action='store_true', help='Exit non-zero if JS fail-open fallbacks exist.')
    args = parser.parse_args(argv)

    neg, pos, other, js_pos, js_neg, js_fail_open = scan()
    print(f"== POSITIVE native guards (canonical: if (pref) ...): {len(pos)}")
    print(f"== NEGATIVE native guards (review: if (!pref) ...): {len(neg)}")
    print(f"== Other native refs: {len(other)}")
    print(f"== JS getBoolPref('patch.*') positive: {len(js_pos)} | negated: {len(js_neg)} | fail-open (!= true): {len(js_fail_open)}")
    print()
    if neg:
        print("---- NEGATIVE NATIVE GUARDS (review for polarity bug) ----")
        for rel, lineno, pref, body in neg:
            print(f"{rel}:{lineno}  {pref}")
            print(f"    {body[:140]}")
        print()
    if js_neg:
        print("---- NEGATIVE JS GETBOOLPREF (verify intentional enabled-only wrapper) ----")
        for rel, lineno, pref, snippet in js_neg:
            print(f"{rel}:{lineno}  {pref}")
            print(f"    {snippet[:140]}")
        print()
    if js_fail_open:
        print("---- JS FAIL-OPEN FALLBACKS (must default to true) ----")
        for rel, lineno, pref, fb, snippet in js_fail_open:
            print(f"{rel}:{lineno}  {pref}  fallback={fb}")
            print(f"    {snippet[:140]}")
        print()
    if other:
        print("---- OTHER NATIVE REFS ----")
        for rel, lineno, kind, body in other:
            print(f"{rel}:{lineno}  {kind}")
            print(f"    {body[:140]}")
    if args.strict and js_fail_open:
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
