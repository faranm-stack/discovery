"""One offline case-contract check per catalog package. Never submit the plan."""
import csv
import json
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator

from catalog_case_index import render
from generate_smoke_manifest import generate_manifest
from plan_catalog_smoke import build_plan, load_curated_tasks, load_task_inputs
from smoke_contract import MISSING_TASK_INPUT


ROOT = Path(__file__).resolve().parents[2]
SMOKE = ROOT / '.github/smoke'
PACKAGES = sorted(p.name for p in (ROOT / 'agents').iterdir() if p.is_dir())
HOLD_TYPES = {'source_only_runtime', 'owner_case_review'}


def holds_by_agent(groups):
    assert set(groups) == HOLD_TYPES and all(isinstance(v, list) for v in groups.values())
    entries = [(name, reason) for reason, names in groups.items() for name in names]
    assert len(entries) == len(dict(entries)), 'duplicate case hold'
    return dict(entries)


@pytest.fixture(scope='session')
def catalog():
    manifest = generate_manifest(ROOT)
    assert not manifest['schema_errors'], 'fix package schema errors before recording case coverage'
    plan = build_plan(ROOT, manifest)
    cases = {c['catalog_agent']: c for c in plan['cases']}
    assert len(cases) == len(plan['cases']) and sorted(cases) == PACKAGES
    holds = holds_by_agent(yaml.safe_load((SMOKE / 'recipe-holds.yaml').read_bytes()))
    assert holds.keys() <= cases.keys(), 'hold refers to a removed package'
    assert not plan['execution_enabled']
    return cases, holds


def check_case(c, hold):
    assert c['static_status'] == 'passed' and c['runtime_status'] == 'not_run' and not c['live_ready']
    assert c['automatic_retries'] == 0 and c['max_response_submissions'] == 1
    if c['prompt_status'] == MISSING_TASK_INPUT:
        assert c['approved_prompt'] is None
        assert hold in HOLD_TYPES, 'new missing task or ambiguous inputs: supply a recipe or record a reviewed hold'
        return
    assert hold is None, 'remove the stale recipe hold and review the new case'
    assert c['prompt_status'] == c['recipe_status'] in {'documented_task_selected', 'curated_task_selected'}
    assert c['source_path'] in c['source_fingerprints'] and c['approved_prompt'] == c['candidate_prompt']
    assert c['candidate_prompt'].strip()
    assert c['expected_assertion'] == 'one_correlated_successful_tool_result'


@pytest.mark.parametrize('agent', PACKAGES)
def test_offline_case_contract(agent, catalog):
    cases, holds = catalog
    c, hold = cases[agent], holds.get(agent)
    check_case(c, hold)
    if hold == 'source_only_runtime':
        markers = [p.read_text(encoding='utf-8') for p in (ROOT/'agents'/agent/'tools').glob('*/Dockerfile')]
        assert any('Scaffold only: scientific dependencies and model artifacts are not provisioned.' in t
                   and 'exit 1' in t for t in markers), 'runtime gate changed: revisit this hold'


def test_unexplained_gap_and_stale_hold_are_detected(catalog):
    cases, _ = catalog
    case = cases['aizynthfinder']
    with pytest.raises(AssertionError, match='new missing task'):
        check_case({**case, 'prompt_status': MISSING_TASK_INPUT, 'approved_prompt': None}, None)
    with pytest.raises(AssertionError, match='stale recipe hold'):
        check_case(case, 'owner_case_review')
    with pytest.raises(AssertionError, match='duplicate'):
        holds_by_agent({k: ['example'] for k in HOLD_TYPES})


def test_case_index_tracks_current_catalog(catalog):
    cases, _ = catalog
    groups = yaml.safe_load((SMOKE/'recipe-holds.yaml').read_bytes())
    assert (SMOKE/'README.md').read_text(encoding='utf-8') == render(cases.values(), groups)


def test_checked_in_fixture_sources_and_recipes(catalog):
    cases, _ = catalog
    curated = load_curated_tasks(ROOT)
    inputs = load_task_inputs(ROOT)
    assert curated.keys() <= cases.keys() and inputs.keys() <= cases.keys()
    fixtures = {p.name: p for p in (SMOKE/'fixtures').rglob('*') if p.is_file()}
    assert len(fixtures) == sum(p.is_file() for p in (SMOKE/'fixtures').rglob('*')), 'ambiguous fixture filename'
    example = ROOT/'agents/r-statistics-agent/tools/r-statistics/examples/observations.csv'
    assert example.name not in fixtures
    fixtures[example.name] = example
    claimed = set()
    for slug in sorted(curated.keys() | inputs.keys()):
        c = cases[slug]
        if slug in curated:
            assert c['recipe_status'] == 'curated_task_selected' and c['expected_output']
            assert 'input_files' in curated[slug]
        files = curated[slug]['input_files'] if slug in curated else inputs[slug]
        assert c['input_files'] == files
        for name in files:
            assert name in fixtures, (slug, name)
            path = fixtures[name]
            assert not path.is_symlink() and 0 < path.stat().st_size <= 65536
            claimed.add(name)
    assert claimed == set(fixtures), 'unreferenced fixture'
    params = json.loads(fixtures['params.json'].read_bytes())
    schema = json.loads((ROOT/'agents/chip-rtl-lint/tools/rtl-lint/params.schema.json').read_bytes())
    Draft202012Validator(schema).validate(params)
    assert params['sources'] == ['/input/dut.v'] and params['autofix'] == 'no'
    with example.open(encoding='utf-8', newline='') as stream:
        observations = list(csv.DictReader(stream))
    assert (len(observations), sum(int(r['x']) for r in observations), sum(int(r['y']) for r in observations)) == (5, 15, 35)
    mgf = fixtures['identical-peaks.mgf'].read_text().split('BEGIN IONS')[1:]
    peaks = [[l for l in block.splitlines() if l[:1].isdigit()] for block in mgf]
    assert len(peaks) == 2 and peaks[0] == peaks[1] and len(peaks[0]) >= 3