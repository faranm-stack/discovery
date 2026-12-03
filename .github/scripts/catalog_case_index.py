"""Render the public definition index, not execution results or approval records."""
import argparse
from collections import Counter
from pathlib import Path
from urllib.parse import quote

import yaml

from generate_smoke_manifest import generate_manifest
from plan_catalog_smoke import build_plan


def render(cases, holds):
    reasons = {name: group for group, names in holds.items() for name in names}
    labels = {'documented_task_selected': 'Authored task', 'curated_task_selected': 'Curated task',
              'source_only_runtime': 'Hold: source-only runtime', 'owner_case_review': 'Hold: owner case review'}
    totals = Counter()
    table = []
    for c in sorted(cases, key=lambda x: x['catalog_agent']):
        name = c['catalog_agent']
        status = labels.get(reasons.get(name, c['recipe_status']))
        if status is None:
            raise ValueError(f'No case disposition for {name}')
        totals[status] += 1
        path = c.get('source_path') or '.github/smoke/recipe-holds.yaml'
        url = '../../' + quote(path, safe='/')
        if c.get('source_start_line'):
            url += f"#L{c['source_start_line']}"
        package = f'[{name}](../../agents/{quote(name, safe="")}/)'
        files = len(c['input_files']) if name not in reasons else '—'
        table.append(f'| {package} | [{status}]({url}) | {files} |')
    return '\n'.join(['# Catalog test-case index', '',
        '**Offline definitions only. No prompts submitted, no runtime grades and no permission to run.**', '',
        f'{len(table)} packages: ' + '; '.join(f'{totals[label]} {label}' for label in labels.values()) + '.', '',
        'The attachment column is the number of literal filenames the planner will request, not proof that no other inputs are needed or that files have been staged.',
        'A hold is a passing *accounting check*, not a passing agent. See the [operator guide](../scripts/catalog-smoke.md).', '',
        '| Catalog package | Test definition or hold | Declared attachments |', '|---|---|---:|', *table, ''])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify rather than regenerate the index')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    manifest = generate_manifest(root)
    if manifest['schema_errors']:
        raise SystemExit('Catalog schema errors; index not generated')
    cases = build_plan(root, manifest)['cases']
    doc = root/'.github/smoke'
    text = render(cases, yaml.safe_load((doc/'recipe-holds.yaml').read_bytes()))
    out = doc/'README.md'
    if args.check:
        return int(not out.is_file() or out.read_text(encoding='utf-8') != text)
    out.write_text(text, encoding='utf-8', newline='\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())