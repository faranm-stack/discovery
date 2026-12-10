"""Offline contract tests. Never invoke the agent, its container, or its dependencies."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import pytest
import yaml

import portable_agent as pa
from catalog_validation.agent_cases import check_agent_cases
from catalog_validation.schemas import CatalogSchemas, validate_against_schema


ROOT = Path(__file__).resolve().parents[2]
OPSIN = ROOT / 'agents/opsin'
MD = Path('integrations/opsin.agent.md')
YAML = Path('agent.yaml')
TOOL = Path('tools/opsin/tool.yaml')
FIXTURE = Path('test-inputs/alcohol-name.txt')


@pytest.fixture
def package():
    # Keep even the short-lived mirrors inside this checkout. No user config or runtime.
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        yield shutil.copytree(OPSIN, Path(tmp) / 'agents/opsin')


def text(path):
    return path.read_text(encoding='utf-8')


def change(path, old, new):
    before = text(path)
    assert old in before
    path.write_text(before.replace(old, new, 1), encoding='utf-8')


def test_checked_catalog_and_expected_settings():
    source = text(OPSIN / YAML)
    assert pa.convert('render-services', OPSIN) == source
    assert pa.convert('render-app', OPSIN) == text(OPSIN / MD)
    assert 'neither runtime was tested' in pa.convert('check', OPSIN)
    doc = yaml.safe_load(source)
    assert doc['model'] == {'id': '{{CHAT-MODEL}}', 'options': {'temperature': 0, 'topP': 0}}
    assert doc['discoveryExtensions'] == {
        'tools': [{'toolId': '{{opsinToolId}}', 'confirmation': 'Disabled'}], 'humanInTheLoop': 'Disabled',
        'disableDataHandlingTools': False, 'disableDiscoveryInjectedTools': False,
    }
    assert 'Invoke the bound OPSIN action' in doc['instructions']
    assert not any(s in doc['instructions'] for s in ('opsin:app-only', 'Discovery App', 'podman', 'docker',
                                                       '/app/entrypoint.py', 'runInTerminal', '--mount', '$engine'))


def test_cli_round_trip_from_installed_project(package):
    project = package.parents[1]
    mirror = Path('discovery_catalog/opsin')
    companion = Path('.github/agents/opsin.agent.md')
    candidate = Path('opsin.local.review.yaml')
    (project / mirror.parent).mkdir()
    package.rename(project / mirror)
    (project / companion.parent).mkdir(parents=True)

    def cli(*args):
        subprocess.run([sys.executable, '-B', pa.__file__, '--agent-dir', mirror, *args],
                       cwd=project, check=True, capture_output=True)

    cli('render-app', '--out', companion)
    cli('check', '--companion', companion)
    cli('render-services', '--companion', companion, '--out', candidate)
    assert (project / companion).read_bytes() == text(project / mirror / MD).encode('utf-8')
    fields = yaml.safe_load(text(project / companion).split('---\n', 2)[1])
    assert fields['target'] == 'vscode' and fields['tools'] == ['read/readFile', 'execute/runInTerminal']
    assert (project / candidate).read_bytes() == text(project / mirror / YAML).encode('utf-8')
    schemas = CatalogSchemas.load(ROOT)
    assert not schemas.config_errors()
    assert not validate_against_schema(yaml.safe_load(text(project / candidate)), schemas.agent, schemas.registry)


@pytest.mark.parametrize('crlf', [False, True], ids=['LF', 'CRLF'])
def test_installed_shared_edits_and_markdown_rule_survive_promotion(package, crlf):
    local = package / 'local.agent.md'
    # Genuine YAML, not a regex match: folded description with an indentation indicator.
    body = text(package / MD).replace('description: >-', 'description: >2-')
    extra = 'Do not omit this local review condition.\n\n---\n\nReport invalid names separately.'
    body = body.replace('\n\n' + pa.BEGIN, '\n\n' + extra + '\n\n' + pa.BEGIN)
    local.write_bytes(body.replace('\n', '\r\n' if crlf else '\n').encode())
    template = text(package / YAML).replace('instructions: |', 'instructions: |2-')
    (package / YAML).write_bytes(template.replace('\n', '\r\n' if crlf else '\n').encode())
    original = (package / YAML).read_bytes()
    assert 'neither runtime was tested' in pa.convert('check', package)
    with pytest.raises(pa.Refusal, match='drift'):
        pa.convert('check', package, local)
    result = pa.convert('render-services', package, local)
    assert extra in yaml.safe_load(result)['instructions'] and '\r' not in result
    assert pa.convert('render-services', package, local) == result
    assert (package / YAML).read_bytes() == original and 'opsin:app-only' not in result


@pytest.mark.parametrize('side', [YAML, MD], ids=['Services-edited', 'companion-edited'])
def test_drift_blocks_check_and_app_never_reconciles_in_place(package, side):
    change(package / side, 'Read one name', 'Read one supplied name')
    originals = [(path, path.read_bytes()) for path in (package / MD, package / YAML)]
    for mode in ('check', 'render-app'):
        with pytest.raises(pa.Refusal, match='drift'):
            pa.convert(mode, package)
    candidate = yaml.safe_load(pa.convert('render-services', package))
    assert ('Read one supplied name' in candidate['instructions']) == (side == MD)
    assert all(path.read_bytes() == before for path, before in originals)


def test_services_keeps_every_non_prompt_setting_and_native_block(package):
    path = package / YAML
    change(path, '  options:', '  provider: azure\n  options:\n    maxOutputTokens: 3072')
    change(path, "    - toolId: '{{opsinToolId}}'", "    - {toolId: '{{auxToolId}}', confirmation: Enabled}\n"
           "    - toolId: /subscriptions/example/resourceGroups/example/providers/Microsoft.Discovery/tools/opsin")
    for key, old, new in [('confirmation', 'Disabled', 'Enabled'), ('humanInTheLoop', 'Disabled', 'Enabled'),
                          ('disableDataHandlingTools', 'false', 'true'), ('disableDiscoveryInjectedTools', 'false', 'true')]:
        change(path, f'{key}: {old}', f'{key}: {new}')
    native = ("# Native settings, not GHCP grants\ntools:\n  - kind: mcp\n    name: lookup\n"
              "    connection: {kind: reference, authenticationMode: OAuth}\n"
              "    allowedTools: [lookup_only]\nmetadata: {example: retained}\n")
    path.write_text(text(path) + native, encoding='utf-8')
    before = yaml.safe_load(text(path))
    local = package / 'local.agent.md'
    shutil.copyfile(package / MD, local)
    change(local, 'Convert chemical names', 'For the reviewed input, convert chemical names')
    output = pa.convert('render-services', package, local)
    after = yaml.safe_load(output)
    assert after.pop('instructions') != before.pop('instructions')
    assert after == before and output.endswith(native)
    with pytest.raises(pa.Refusal, match='unmapped Services'):
        pa.convert('render-app', package)


@pytest.mark.parametrize('old,new', [
    ('humanInTheLoop: Disabled', 'humanInTheLoop: Enabled'),
    ('confirmation: Disabled', 'confirmation: Enabled'),
    ('disableDataHandlingTools: false', 'disableDataHandlingTools: true'),
    ('disableDiscoveryInjectedTools: false', 'disableDiscoveryInjectedTools: true'),
    ("    - toolId: '{{opsinToolId}}'", "    - {toolId: '{{extraToolId}}'}\n    - toolId: '{{opsinToolId}}'"),
    ('discoveryExtensions:', 'discoveryExtensions:\n  knowledgeBases: [{knowledgeBaseId: example}]'),
    ('kind: prompt', 'kind: prompt\ntools: [{name: connector, kind: mcp, allowedTools: [one]}]'),
    ('kind: prompt', 'kind: prompt\nadditionalInstructions: Keep this instruction.'),
    ('  options:', '  connection: {kind: reference}\n  options:'),
])
def test_unmapped_services_policy_never_exported_as_a_local_default(package, old, new):
    change(package / YAML, old, new)
    for mode in ('check', 'render-app'):
        with pytest.raises(pa.Refusal, match='unmapped Services'):
            pa.convert(mode, package)
    assert pa.convert('render-services', package) == text(package / YAML)


@pytest.mark.parametrize('setting', [
    'agents: [reviewer]', 'handoffs: []', 'model: other', 'mcp-servers: {}', 'hooks: {}',
    'tools: []', 'target: github-copilot', 'name: not-opsin', 'description: "unapproved: rename"',
    'name: !!python/tuple []', 'name: &name opsin',
], ids=['agents', 'handoffs', 'model', 'MCP', 'hooks', 'tool-list', 'cloud-target', 'name', 'description', 'tag', 'anchor'])
def test_companion_fields_require_explicit_mapping(package, setting):
    path = package / MD
    lines = text(path).splitlines(keepends=True)
    key = setting.split(':')[0] + ':'
    if key == 'description:':
        lines[2:4] = [setting + '\n']  # Original description is a folded scalar.
    else:
        found = next((i for i, line in enumerate(lines) if line.startswith(key)), None)
        if found is None:
            lines.insert(1, setting + '\n')
        else:
            lines[found] = setting + '\n'
    path.write_text(''.join(lines), encoding='utf-8')
    with pytest.raises(pa.Refusal):
        pa.convert('render-services', package)


@pytest.mark.parametrize('old,new', [
    ('name: opsin', 'name: opsin\nname: opsin'), ('---\n\nConvert', '\nConvert'),
    (pa.BEGIN, '---'), (pa.BEGIN, pa.BEGIN + '\n' + pa.BEGIN), (pa.END, ''),
    (pa.END, pa.END + '\nKeep these local approval instructions.'),
    ('Convert chemical names', 'Use docker run to convert chemical names'),
    ('Convert chemical names', 'Convert' * 4700 + ' chemical names'),
], ids=['duplicate-key', 'no-frontmatter-end', 'no-app-start', 'two-app-starts', 'no-app-end',
        'unclassified-tail', 'local-command-in-shared-text', 'over-prompt-limit'])
def test_ambiguous_or_unportable_text_refused_before_creating_output(package, old, new):
    local = package / 'local.agent.md'
    shutil.copyfile(package / MD, local)
    change(local, old, new)
    out = package / 'candidate.yaml'
    assert pa.main(['--agent-dir', str(package), 'render-services', '--companion', str(local), '--out', str(out)]) != 0
    assert not out.exists()


@pytest.mark.parametrize('also_in_mirror', [False, True])
def test_never_scrub_custom_local_adapter(package, also_in_mirror):
    local = package / 'installed.agent.md'
    shutil.copyfile(package / MD, local)
    change(local, 'Only run this action', 'Obtain a second approval. Only run this action')
    if also_in_mirror:
        shutil.copyfile(local, package / MD)
    with pytest.raises(pa.Refusal, match='custom local adapter'):
        pa.convert('render-services', package, local)
    assert 'Obtain a second approval.' in text(local)


def test_packaged_adapter_cannot_be_its_own_review_reference(package, monkeypatch):
    monkeypatch.setattr(pa, 'OPSIN', package)
    change(package / MD, 'Only run this action', 'Keep a local review step. Only run this action')
    for mode in ('check', 'render-app', 'render-services'):
        with pytest.raises(pa.Refusal, match='custom local adapter'):
            pa.convert(mode, package)


@pytest.mark.parametrize('missing', [MD, YAML, TOOL, 'tools/opsin/Dockerfile', 'tools/opsin/app/entrypoint.py',
                                     'metadata.yaml', 'test-case.json', FIXTURE])
def test_missing_input_stops_instead_of_fabricating(package, missing):
    (package / missing).unlink()
    with pytest.raises(pa.Refusal, match='missing'):
        pa.convert('render-services', package)


@pytest.mark.parametrize('file,old,new', [
    (YAML, 'name: opsin', 'name: different'), (YAML, 'kind: prompt', 'kind: hosted'),
    (YAML, '{{opsinToolId}}', '{{otherToolId}}'), (YAML, 'model:', 'unmappedModel:'),
    (YAML, 'instructions: |', 'instructions: !!python/object:unknown |'),
    (YAML, '  humanInTheLoop: Disabled', '  humanInTheLoop: Enabled\n  humanInTheLoop: Disabled'),
    (TOOL, 'gpu: 0', 'gpu: 1'), (TOOL, 'opsin:latest', 'opsin:other'),
    (TOOL, '/app/entrypoint.py', '/app/other.py'), (TOOL, '- input_directory', '- other_input'),
    ('metadata.yaml', 'agents/opsin/tools/opsin', 'agents/another/tools/opsin'),
])
def test_no_implicit_policy_action_image_or_compute_substitution(package, file, old, new):
    change(package / file, old, new)
    with pytest.raises(pa.Refusal):
        pa.convert('render-services', package)


def test_no_overwrite_including_installed_custom_companions(package):
    prefix = ['--agent-dir', str(package)]
    out = package / 'opsin.agent.md'
    assert pa.main([*prefix, 'render-app', '--out', str(out)]) == 0
    assert text(out) == text(package / MD)
    out.write_bytes(b'Keep my existing agent instructions.\r\n')
    for mode, destination in [('render-app', out), ('render-services', package / YAML), ('render-services', out)]:
        original = destination.read_bytes()
        assert pa.main([*prefix, mode, '--out', str(destination)]) != 0
        assert destination.read_bytes() == original


def test_local_adapter_has_a_concrete_nonpulling_action_not_a_generic_build_plan():
    _, adapter = text(OPSIN / MD).split(pa.BEGIN)
    assert 'image inspect opsin:latest' in adapter and 'confirmed absent' in adapter and 'expressly approved' in adapter
    assert 'build -t opsin:latest agents/opsin/tools/opsin' in adapter
    for part in ('run --rm --pull=never --network=none', 'target=/input,readonly', 'target=/output',
                 'NewGuid()', 'New-Item -ItemType Directory', '-ErrorAction Stop', 'if ($LASTEXITCODE -ne 0)',
                 '$imageId python3 /app/entrypoint.py --action name_to_structure --input /input --output /output --output_format SMILES'):
        assert part in adapter
    assert ' push ' not in adapter and 'sha256:' not in adapter and '-Force' not in adapter


def test_shared_doc106_case_is_an_expectation_not_a_receipt(package):
    repo = package.parents[1]
    case = json.loads(text(package / 'test-case.json'))
    assert set(case) == {'inputs', 'files', 'prompt', 'expected', 'evidence'}
    assert case['files'] == [FIXTURE.name] and text(package / FIXTURE).splitlines() == ['ethanol']
    assert '\n> ' + case['prompt'] + '\n' in text(package / 'README.md')
    for assertion in ('summary.names = 1', 'structures.json', 'ethanol', 'CCO'):
        assert assertion in case['expected']
    assert 'completed name_to_structure invocation' in case['evidence']
    assert not check_agent_cases(repo, ['agents/opsin/agent.yaml'])
    assert pa.main(['--agent-dir', str(package), 'check']) == 0
    assert not list(package.rglob('final_results.json')) and not list(package.rglob('structures.json'))
    (package / FIXTURE).unlink()
    assert [f.rule_id for f in check_agent_cases(repo, ['agents/opsin/agent.yaml'])] == ['DOC-106']


def test_converter_never_evaluates_companion_data(package, monkeypatch):
    import os
    import socket
    import subprocess

    def forbidden(*args, **kwargs):
        pytest.fail('conversion tried to launch a process or connect to a runtime')

    monkeypatch.setattr(subprocess, 'Popen', forbidden)
    monkeypatch.setattr(os, 'system', forbidden)
    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    local = package / 'local.agent.md'
    shutil.copyfile(package / MD, local)
    literal = 'Keep the literal notation $(example) and {{example}} in the result.'
    change(local, 'Convert chemical names', literal + '\n\nConvert chemical names')
    assert literal in yaml.safe_load(pa.convert('render-services', package, local))['instructions']
    assert pa.convert('render-app', package) == text(package / MD)