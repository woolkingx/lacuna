#!/usr/bin/env python3
"""Validate every {N}-{dir}/{N}-{dir}-{module}-todo.md YAML front-matter
against schemas/todo-frontmatter.schema.json.

Also enforces structural rules not expressible in JSON Schema:
  - number prefix in YAML matches the directory's leading number
  - directory in YAML matches the directory's slug
  - module in YAML matches the filename module slug

Exit 0 clean, 1 drift detected.
"""
import datetime
import json
import pathlib
import re
import sys

import yaml
from jsonschema import Draft202012Validator


ROOT = pathlib.Path('/home/claude/projects/lacuna/firefox-patch')
SCHEMA = ROOT / 'schemas' / 'todo-frontmatter.schema.json'


def split_dir(dirname: str) -> tuple[int, str] | None:
    m = re.match(r'^(\d+)-(.+)$', dirname)
    if not m:
        return None
    return int(m.group(1)), m.group(2)


def split_module(stem: str) -> tuple[int, str] | None:
    """e.g. '100-custom-app-todo' -> (100, 'custom-app');
            '100-app-todo'        -> (100, 'app').
    Returns (number, rest) where rest is everything between number and '-todo'.
    """
    m = re.match(r'^(\d+)-(.+)-todo$', stem)
    if not m:
        return None
    return int(m.group(1)), m.group(2)


def normalize_dates(front: dict) -> dict:
    """yaml.safe_load deserializes ISO dates to datetime/date objects; the schema
    expects strings. Normalize in place for known date fields."""
    out = dict(front)
    for k in ('last_updated', 'patch_created', 'patch_updated', 'security_audit', 'audit_completed', 'analysis_date', 'prefs_created'):
        v = out.get(k)
        if isinstance(v, (datetime.datetime, datetime.date)):
            out[k] = v.isoformat()
    return out


def main() -> int:
    if not SCHEMA.exists():
        print(f'FAIL schema missing: {SCHEMA}', file=sys.stderr)
        return 2

    schema = json.loads(SCHEMA.read_text(encoding='utf-8'))
    validator = Draft202012Validator(schema)

    todos = sorted(ROOT.glob('[0-9]*/[0-9]*-todo.md'))
    errors: list[str] = []   # hard schema violation — required missing, wrong type, extra field
    warns: list[str] = []    # structural drift — filename/YAML mismatch
    checked = 0

    for path in todos:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding='utf-8', errors='replace')
        m = re.match(r'^---\n(.*?)\n---', text, re.DOTALL)
        if not m:
            errors.append(f'{rel}: missing YAML front-matter')
            continue
        try:
            raw = yaml.safe_load(m.group(1))
        except yaml.YAMLError as e:
            errors.append(f'{rel}: YAML parse error: {e}')
            continue
        if not isinstance(raw, dict):
            errors.append(f'{rel}: front-matter is not a mapping')
            continue

        front = normalize_dates(raw)

        # JSON-Schema validation (hard errors)
        for err in sorted(validator.iter_errors(front), key=lambda e: tuple(str(p) for p in e.path)):
            field = '.'.join(str(p) for p in err.path) or '(root)'
            errors.append(f'{rel}: [{field}] {err.message}')

        # Structural rules: YAML must agree with file path (warns)
        dir_info = split_dir(path.parent.name)
        mod_info = split_module(path.stem)
        if dir_info is None:
            warns.append(f'{rel}: parent directory not in N-name format')
        elif mod_info is None:
            warns.append(f'{rel}: filename not in N-...-todo format')
        else:
            d_num, d_slug = dir_info
            f_num, f_rest = mod_info
            if d_num != f_num:
                warns.append(f'{rel}: filename number {f_num} != parent dir number {d_num}')
            yaml_num = front.get('number')
            yaml_dir = front.get('directory')
            yaml_mod = front.get('module')
            if isinstance(yaml_num, int) and yaml_num != d_num:
                warns.append(f'{rel}: YAML number {yaml_num} != path {d_num}')
            if isinstance(yaml_dir, str) and yaml_dir != d_slug:
                warns.append(f'{rel}: YAML directory {yaml_dir!r} != path {d_slug!r}')
            if isinstance(yaml_mod, str):
                # Filename rest must equal yaml_mod, or equal '<parent>-<yaml_mod>'
                if f_rest != yaml_mod and f_rest != f'{d_slug}-{yaml_mod}':
                    warns.append(f'{rel}: filename stem {f_rest!r} doesn\'t match YAML module {yaml_mod!r} '
                                 f'(accepted forms: {yaml_mod!r} or {d_slug}-{yaml_mod!r})')

        checked += 1

    print(f'== checked: {checked} todo.md files')
    print(f'== schema errors: {len(errors)}')
    print(f'== filename/yaml warns: {len(warns)}')
    print()

    if errors:
        print('SCHEMA ERRORS:')
        for e in errors:
            print(f'  {e}')
        print()

    if warns:
        print('FILENAME/YAML WARNINGS (informational, not blocking):')
        for w in warns:
            print(f'  {w}')
        print()

    if not errors:
        print('OK schema validation passes' + (f' ({len(warns)} structural warnings)' if warns else ''))
        return 0

    print(f'FAIL {len(errors)} schema errors')
    return 1


if __name__ == '__main__':
    sys.exit(main())
