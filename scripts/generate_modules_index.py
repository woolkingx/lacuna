#!/usr/bin/env python3
"""Generate modules-index.md (or legacy HTML rows) from [0-9]*/*-todo.md YAML frontmatter."""
import pathlib, re, sys, html
import yaml

ROOT = pathlib.Path('/home/claude/projects/lacuna/firefox-patch')
todos = sorted(ROOT.glob('[0-9]*/[0-9]*-todo.md'))

rows = []
for p in todos:
    text = p.read_text(encoding='utf-8', errors='replace')
    m = re.match(r'^---\n(.*?)\n---\n(.*)', text, re.DOTALL)
    front = {}
    body = text
    if m:
        try:
            front = yaml.safe_load(m.group(1)) or {}
        except Exception:
            front = {}
        body = m.group(2)
    # purpose: under "## Conclusion", find first descriptive bullet
    # (skip metadata bullets like "Patch:", "Prefs:", "Result:")
    purpose = ''
    cm = re.search(r'##\s*Conclusion[^\n]*\n+(.*?)(?:\n##\s|\Z)', body, re.DOTALL)
    if cm:
        for line in cm.group(1).split('\n'):
            line = line.strip()
            if not line.startswith('- '):
                continue
            content = line[2:].strip()
            # skip metadata bullets
            if re.match(r'^(Patch|Prefs|Status|Result|Audit|Strategy)\s*:', content):
                continue
            purpose = content
            break
    if not purpose:
        # fallback: 功能說明 zh section
        fm = re.search(r'##\s*功能說明[^\n]*\n+([^\n][^\n]*)', body)
        if fm:
            purpose = fm.group(1).strip()
    if purpose:
        purpose = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', purpose)
        purpose = re.sub(r'\*\*([^*]+)\*\*', r'\1', purpose)
        purpose = re.sub(r'`([^`]+)`', r'\1', purpose)
        if len(purpose) > 100:
            purpose = purpose[:97] + '...'
    rel = p.relative_to(ROOT)
    number = front.get('number', '—')
    directory = front.get('directory', p.parent.name.split('-', 1)[-1] if '-' in p.parent.name else p.parent.name)
    module = front.get('module', p.stem.replace('-todo', ''))
    status = front.get('status', '—')
    patch_file = front.get('patch_file', '—')
    last_updated = front.get('last_updated', '—')
    if hasattr(last_updated, 'isoformat'):
        last_updated = last_updated.isoformat()
    last_updated = str(last_updated)[:10]
    rows.append({
        'number': number, 'directory': directory, 'module': module,
        'status': status, 'patch_file': patch_file, 'last_updated': last_updated,
        'purpose': purpose or '—', 'href': f'../{rel}',
    })

mode = sys.argv[1] if len(sys.argv) > 1 else 'rows'

if mode == 'rows':
    print(f'<!-- {len(rows)} rows -->')
    for r in rows:
        print(
            f'    <tr><td>{html.escape(str(r["number"]))}</td>'
            f'<td>{html.escape(str(r["directory"]))}</td>'
            f'<td><a href="{html.escape(r["href"])}">{html.escape(str(r["module"]))}</a></td>'
            f'<td>{html.escape(str(r["status"]))}</td>'
            f'<td><code>{html.escape(str(r["patch_file"]))}</code></td>'
            f'<td>{html.escape(str(r["last_updated"]))}</td>'
            f'<td>{html.escape(str(r["purpose"]))}</td></tr>'
        )
elif mode == 'sidebar':
    print(f'<!-- {len(rows)} module sidebar links -->')
    for r in rows:
        label = f'{r["number"]}-{r["directory"]} / {r["module"]}'
        print(f'        <a href="{html.escape(r["href"])}">{html.escape(label)}</a>')
elif mode == 'markdown':
    print('---')
    print('tags: [handbook]')
    print('description: "Modules Index"')
    print('version: "0.2.0"')
    print('---')
    print()
    print('# Modules Index')
    print()
    print(f'## {len(rows)} Modules ^modules')
    print()
    print('Source: YAML front-matter + first descriptive bullet of `## Conclusion` in each `{N}-{dir}/{N}-{module}-todo.md`.')
    print()
    print('| # | directory | module | status | patch file | last updated | purpose |')
    print('| --- | --- | --- | --- | --- | --- | --- |')
    for r in rows:
        purpose_md = r['purpose'].replace('|', '\\|')
        print(
            f'| {r["number"]} | {r["directory"]} | [{r["module"]}]({r["href"]}) '
            f'| {r["status"]} | `{r["patch_file"]}` | {r["last_updated"]} | {purpose_md} |'
        )
else:
    print(f'unknown mode: {mode}', file=sys.stderr)
    sys.exit(2)
