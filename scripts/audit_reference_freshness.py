#!/usr/bin/env python3
"""Audit references chapter freshness.

Walks `docs/handbook/references/*.md`, extracts `last_upstream_check` from
each Markdown metadata table, classifies against today:

  OK    — checked within 180 days
  WARN  — 180-365 days
  FAIL  — > 365 days

Exit 0 if no FAIL (WARN allowed); 1 if any FAIL; 2 on usage error.
"""
import datetime
import pathlib
import re
import sys

ROOT = pathlib.Path('/home/claude/projects/lacuna/firefox-patch')
REFS = ROOT / 'docs' / 'handbook' / 'references'

WARN_DAYS = 180
FAIL_DAYS = 365

CHECK_RE = re.compile(
    r'^\|\s*last_upstream_check\s*\|\s*([^|]+?)\s*\|',
    re.IGNORECASE | re.MULTILINE,
)
PROJECT_RE = re.compile(
    r'^#\s+(.+?)\s*$',
    re.IGNORECASE | re.MULTILINE,
)


def extract_date(text: str, pattern: re.Pattern) -> str | None:
    m = pattern.search(text)
    return m.group(1).strip() if m else None


def parse_iso(s: str) -> datetime.date | None:
    s = s.strip()
    # Trim any trailing notes like '2026-05-24 (note: ...)'
    s = re.split(r'[\s(]', s, 1)[0]
    try:
        return datetime.date.fromisoformat(s)
    except ValueError:
        return None


def main() -> int:
    if not REFS.is_dir():
        print(f'FAIL references dir missing: {REFS}', file=sys.stderr)
        return 2

    today = datetime.date.today()
    files = sorted(REFS.glob('*.md'))
    if not files:
        print(f'WARN no reference subpages in {REFS}', file=sys.stderr)
        return 0

    print(f'== checked: {len(files)} reference pages')
    print(f'== today:   {today.isoformat()}')
    print(f'== thresholds: WARN >{WARN_DAYS} days, FAIL >{FAIL_DAYS} days')
    print()

    print(f'{"status":7}  {"project":30}  {"last_upstream_check":20}  {"age_days":>9}')
    print('-' * 75)

    any_fail = False
    any_warn = False

    for p in files:
        text = p.read_text(encoding='utf-8')
        project = extract_date(text, PROJECT_RE) or p.stem
        raw = extract_date(text, CHECK_RE)
        if raw is None:
            print(f'{"UNKNOWN":7}  {project:30}  {"(field missing)":20}  {"-":>9}')
            any_warn = True
            continue
        d = parse_iso(raw)
        if d is None:
            print(f'{"BADDATE":7}  {project:30}  {raw[:20]:20}  {"-":>9}')
            any_warn = True
            continue
        age = (today - d).days
        if age > FAIL_DAYS:
            status = 'FAIL'
            any_fail = True
        elif age > WARN_DAYS:
            status = 'WARN'
            any_warn = True
        else:
            status = 'OK'
        print(f'{status:7}  {project:30}  {d.isoformat():20}  {age:>9}')

    print()
    if any_fail:
        print('FAIL one or more reference pages > 365 days stale')
        return 1
    if any_warn:
        print('OK with warnings (refresh recommended)')
        return 0
    print('OK all reference pages fresh')
    return 0


if __name__ == '__main__':
    sys.exit(main())
