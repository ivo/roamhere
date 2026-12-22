#!/usr/bin/env python3
"""Check worlds/*.json, then write worlds.json and the tables in WORLDS.md.

The list and the website show a world only after somebody played it here: its file then has the field `checked`.

Usage: python3 tools/build.py [--check]   (--check changes nothing)
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = '<!-- worlds:start -->', '<!-- worlds:end -->'
REGIONS = json.loads((ROOT / 'schema/regions.json').read_text('utf8'))
REGION = {c: r for r, codes in REGIONS.items() for c in codes.split()}
TYPES = {'object': dict, 'array': list, 'string': str, 'boolean': bool, 'number': (int, float)}


def problems(value, rule, schema, where):
    """The part of JSON Schema that roam-here.schema.json uses."""
    if '$ref' in rule:
        rule = schema['$defs'][rule['$ref'].rsplit('/', 1)[1]]
    kind = rule.get('type')
    if kind and (not isinstance(value, TYPES[kind]) or kind == 'number' and isinstance(value, bool)):
        return [f'{where}: must be of type {kind}']
    out = []
    if 'const' in rule and value != rule['const']:
        out.append(f'{where}: must be {rule["const"]!r}')
    if 'enum' in rule and value not in rule['enum']:
        out.append(f'{where}: must be one of {rule["enum"]}')
    if isinstance(value, str):
        if 'pattern' in rule and not re.search(rule['pattern'], value):
            out.append(f'{where}: does not match {rule["pattern"]}')
        if not rule.get('minLength', 0) <= len(value) <= rule.get('maxLength', 10**9):
            out.append(f'{where}: wrong length ({len(value)})')
    if kind == 'number' and not rule.get('minimum', value) <= value <= rule.get('maximum', value):
        out.append(f'{where}: out of range')
    if isinstance(value, list):
        if len(value) < rule.get('minItems', 0):
            out.append(f'{where}: is empty')
        if len(value) > rule.get('maxItems', len(value)):
            out.append(f'{where}: more than {rule["maxItems"]} entries')
        for i, item in enumerate(value):
            out += problems(item, rule.get('items', {}), schema, f'{where}[{i}]')
    if isinstance(value, dict):
        out += [f'{where}: {k} is missing' for k in rule.get('required', []) if k not in value]
        for k, v in value.items():
            if k in rule.get('properties', {}):
                out += problems(v, rule['properties'][k], schema, f'{where}.{k}')
            elif rule.get('additionalProperties') is False:
                out.append(f'{where}: unknown field {k}')
    return out


def outside(w):
    """Why a checked world does not meet the basic rules: free, in the browser, without an account. Advertising is allowed, but the list names it."""
    return ', '.join([k for k in ('account', 'costs') if k in w] + ([] if 'web' in w.get('platforms', ['web']) else ['platforms']))


def row(w):
    name = f'**[{w["name"]}]({w["play"]})**'
    makers = ', '.join(f'[{m["name"]}]({m["url"]})' if 'url' in m else m['name'] for m in w.get('makers', []))
    s = w.get('source')
    code = f'[{s.get("licence", "no licence")}]({s["url"]}){" 🤝" if s.get("contributing") else ""}' if s else 'not public'
    cells = [f'{w["place"]}, {"/".join(w["country"])}', f'{name}. {w["summary"]}.' + (' Read more: ' + ', '.join(f'[{l["title"]}]({l["url"]})' for l in w['links']) + '.' if 'links' in w else '') + (f' **Ads:** {w["ads"]}.' if 'ads' in w else ''), makers or 'not stated']
    cells += [w.get('engine', 'not stated'), w.get('ai', ''), code]
    return '| ' + ' | '.join(c.replace('|', '\\|') for c in cells) + ' |'


def main():
    schema = json.loads((ROOT / 'schema/roam-here.schema.json').read_text('utf8'))
    worlds, errors = [], []
    for path in sorted((ROOT / 'worlds').glob('*.json')):
        try:
            w = json.loads(path.read_text('utf8'))
        except ValueError as e:
            errors.append(f'{path.name}: {e}')
            continue
        found = problems(w, schema, schema, path.name)
        if not found and w['id'] != path.stem:
            found.append(f'{path.name}: id must be {path.stem}')
        if not found and w['country'][0] not in REGION:
            found.append(f'{path.name}: add country {w["country"][0]} to schema/regions.json')
        if not found and 'checked' in w and (why := outside(w)):
            found.append(f'{path.name}: a checked world must meet the basic rules ({why})')
        errors += found
        worlds.append(w)
    if errors:
        sys.exit('\n'.join(errors))

    worlds.sort(key=lambda w: (w['place'].lower(), w['name'].lower()))
    listed = [w for w in worlds if 'checked' in w]
    tables = []
    for region in REGIONS:
        rows = [row(w) for w in listed if REGION[w['country'][0]] == region]
        if rows:
            tables.append('\n'.join([f'### {region}\n', '| Place | World | Made by | Engine | AI | Code |', '|---|---|---|---|---|---|', *rows]))
    head, rest = (ROOT / 'WORLDS.md').read_text('utf8').split(START)
    short = lambda data: json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n'
    files = {
        'WORLDS.md': f'{head}{START}\n\n' + '\n\n'.join(tables) + f'\n\n{END}{rest.split(END)[1]}',
        'worlds.json': short(worlds),
    }
    stale = [f for f, text in files.items() if not (ROOT / f).exists() or (ROOT / f).read_text('utf8') != text]
    if '--check' in sys.argv:
        if stale:
            sys.exit('Run python3 tools/build.py. Out of date: ' + ', '.join(stale))
    else:
        for f in stale:
            (ROOT / f).write_text(files[f], 'utf8')
    waiting = [w['id'] for w in worlds if 'checked' not in w]
    print(f'{len(listed)} worlds in the list, {sum("jump" in w for w in listed)} with jump points' + (f'. Nobody played these yet: {", ".join(waiting)}' if waiting else ''))


if __name__ == '__main__':
    main()
