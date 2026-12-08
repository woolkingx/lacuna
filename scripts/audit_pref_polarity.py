#!/usr/bin/env python3
"""audit_pref_polarity.py — find inverted patch.* pref usage in patches.

Doctrine: patch.* pref true => patch active (defense ON).
Therefore the canonical guard is `if (StaticPrefs::patch_xxx())`.
A guard like `if (!StaticPrefs::patch_xxx())` either:
  (a) genuinely means "do default behavior when patch is off" — acceptable
      but the patched code branch (the new behavior) MUST live in the
      `else` arm or after an explicit early return.
  (b) inverts polarity and ships defense disabled — BUG.

This script lists every `StaticPrefs::patch_*` reference in patch files,
classifies as POSITIVE / NEGATIVE / CALL_ONLY, and prints location +
file:hunk so a human can audit.

Exit 0 = scan complete (always; classification needs human judgment).
"""
import re
import sys
from pathlib import Path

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

def scan():
    negatives = []
    positives = []
    other = []
    for patch in sorted(PATCH_ROOT.glob('*/*.patch')):
        rel = patch.relative_to(PATCH_ROOT)
        text = patch.read_text(errors='replace')
        for lineno, line in enumerate(text.splitlines(), 1):
            if not line.startswith('+'):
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
    return negatives, positives, other

def main():
    neg, pos, other = scan()
    print(f"== POSITIVE guards (canonical: if (pref) ...): {len(pos)}")
    print(f"== NEGATIVE guards (suspect: if (!pref) ...): {len(neg)}")
    print(f"== Other refs (assignments, ternaries, calls): {len(other)}")
    print()
    if neg:
        print("---- NEGATIVE GUARDS (review for polarity bug) ----")
        for rel, lineno, pref, body in neg:
            print(f"{rel}:{lineno}  {pref}")
            print(f"    {body[:140]}")
    print()
    if other:
        print("---- OTHER REFS ----")
        for rel, lineno, kind, body in other:
            print(f"{rel}:{lineno}  {kind}")
            print(f"    {body[:140]}")

if __name__ == '__main__':
    main()
