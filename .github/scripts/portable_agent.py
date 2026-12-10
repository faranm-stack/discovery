"""Offline projection of the opt-in OPSIN companion. No runtime or deployment hooks."""

import argparse
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import re
import sys
from textwrap import indent

import yaml


OPSIN = Path(__file__).resolve().parents[2] / 'agents/opsin'
COMPANION = Path('integrations/opsin.agent.md')
BEGIN, END = '<!-- opsin:app-only -->', '<!-- /opsin:app-only -->'
APP_TOOLS = ['read/readFile', 'execute/runInTerminal']
# Text fingerprint of the LF-normalized App block only (not an image ID or runtime evidence).
APP_TEXT_SHA256 = 'bc7f2d49ac62b8eeabd68510627f990d78024061c55c3d0fe4d0c19dda31573b'
TOOL_ID = '{{opsinToolId}}'
TOOL_COMMAND = (
    'python3 /app/entrypoint.py --action name_to_structure --input {{input_directory}} '
    '--output {{output_directory}} {{#if output_format}}--output_format {{output_format}}{{/if}}'
)
SERVICE_NOTE = (
    '## Discovery Services execution\n'
    'Invoke the bound OPSIN action with `input_directory`, `output_directory` and '
    '`output_format`. The service executes the tool; read the artifacts it returns.'
)
LOCAL_SYNTAX = re.compile(
    r'\b(podman|docker|dockerfile|powershell|pwsh|runInTerminal)\b|\.github/agents/|'
    r'discovery_catalog[/\\]|/app/entrypoint\.py|--mount\b|--pull=|```(?:sh|bash|cmd|bat)\b', re.I)


class Refusal(ValueError):
    """The requested projection would be ambiguous, lossy or outside this example."""


class _Loader(yaml.SafeLoader):
    def compose_node(self, parent, index):
        if getattr(self.peek_event(), 'anchor', None) is not None:
            raise Refusal('YAML anchors and aliases are not supported')
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):
        keys = [key.value for key, _ in node.value if key.tag == 'tag:yaml.org,2002:str']
        if len(keys) != len(node.value) or len(set(keys)) != len(keys):
            raise Refusal('expected unique string YAML keys (no merges)')
        return super().construct_mapping(node, deep=deep)


def mapping(text, label):
    """Parse data, not templates or commands. Keep source marks for a lossless splice."""
    try:
        loader = _Loader(text)
        try:
            root = loader.get_single_node()
            if not isinstance(root, yaml.MappingNode) or root.tag != 'tag:yaml.org,2002:map':
                raise Refusal(f'{label}: expected one YAML mapping')
            return loader.construct_document(root), {key.value: node for key, node in root.value}
        finally:
            loader.dispose()
    except (yaml.YAMLError, RecursionError) as exc:
        raise Refusal(f'{label}: invalid or unsupported YAML') from exc


def read(path):
    if not path.is_file():
        raise Refusal(f'missing regular file: {path.name}')
    if path.stat().st_size > 256 * 1024:
        raise Refusal(f'{path.name}: exceeds the OPSIN example size limit')
    return path.read_text(encoding='utf-8-sig')  # Universal newlines, including Windows CRLF.


@dataclass(frozen=True)
class Companion:
    text: str
    shared: str


def parse_companion(path, service):
    text = read(path)
    header, fence, body = text.removeprefix('---\n').partition('\n---\n')
    if not text.startswith('---\n') or not fence:
        raise Refusal('missing delimited GHCP frontmatter')
    fields, _ = mapping(header, 'GHCP frontmatter')
    if fields.keys() != {'name', 'description', 'tools', 'target'}:
        raise Refusal('unmapped or missing GHCP frontmatter field; review capabilities manually')
    if fields['target'] != 'vscode' or fields['tools'] != APP_TOOLS:
        raise Refusal('unmapped GHCP target or tool grants; this adapter is local OPSIN only')
    if (fields['name'] != service['name'] or not isinstance(fields['description'], str)
            or fields['description'].removesuffix('\n') != service['description'].removesuffix('\n')):
        raise Refusal('companion name/description conflicts with Services; reconcile explicitly')

    shared, start, tail = body.removeprefix('\n').partition(f'\n\n{BEGIN}\n')
    adapter, end, extra = tail.partition(f'\n{END}')
    if (not start or not end or body.count(BEGIN) != 1 or body.count(END) != 1
            or extra not in ('', '\n') or not adapter.strip() or not shared.strip()):
        raise Refusal('ambiguous App adapter boundary or unclassified instructions; not stripping text')
    if sha256(adapter.encode('utf-8')).hexdigest() != APP_TEXT_SHA256:
        raise Refusal('custom local adapter instructions need manual mapping; not discarding them')
    if LOCAL_SYNTAX.search(shared) or '## Discovery Services execution' in shared:
        raise Refusal('runtime-specific text in shared instructions; review rather than scrub it')
    return Companion(text, shared)


def check_package(folder):
    """This adapter covers one reviewed CPU action, not every folder with a Dockerfile."""
    tool = folder / 'tools/opsin'
    for path in (tool / 'Dockerfile', tool / 'app/entrypoint.py', tool / 'app/io_utils.py',
                 folder / 'test-case.json', folder / 'test-inputs/alcohol-name.txt'):
        if not path.is_file():
            raise Refusal(f'missing OPSIN package input: {path.relative_to(folder)}')
    meta, _ = mapping(read(folder / 'metadata.yaml'), 'metadata')
    if (meta.get('name') != 'opsin' or meta.get('associated_agents')
            or meta.get('associated_tools') != ['agents/opsin/tools/opsin']):
        raise Refusal('only the single OPSIN tool dependency is mapped')
    spec, _ = mapping(read(tool / 'tool.yaml'), 'OPSIN tool')
    try:
        worker, = spec['infra']
        action, = spec['actions']
        schema = action['input_schema']
        supported = (
            spec['name'] == 'opsin' and worker['infra_type'] == 'container'
            and worker['image']['acr'] == '{name}.azurecr.io/opsin:latest'
            and all(worker['compute'][k]['gpu'] == 0 for k in ('min_resources', 'max_resources'))
            and action['name'] == 'name_to_structure' and action['infra_node'] == worker['name']
            and action['command'] == TOOL_COMMAND and schema['type'] == 'object'
            and set(schema['required']) == {'input_directory', 'output_directory'}
            and set(schema['properties']) == {'input_directory', 'output_directory', 'output_format'}
            and all(p['type'] == 'string' for p in schema['properties'].values())
        )
    except (KeyError, ValueError, TypeError):
        supported = False
    if not supported:
        raise Refusal('unsupported tool, image, action or GPU requirement; review the CPU adapter')


def check_app_settings(service):
    # No general Services -> GHCP capability mapping. In particular an MCP or KB is
    # not a tool-free prompt, and a tool ID is not a GHCP terminal permission.
    if service.keys() - {'kind', 'name', 'displayName', 'description', 'instructions', 'model', 'discoveryExtensions'}:
        raise Refusal('unmapped Services fields (e.g. native tools/MCP); cannot export to App')
    model = service['model']
    if not isinstance(model, dict) or model.keys() - {'id', 'options'}:
        raise Refusal('unmapped Services model/connection; cannot export to App')
    if not isinstance(model.get('id'), str) or not model['id'].strip():
        raise Refusal('missing Services model ID')
    ext = service['discoveryExtensions']
    if (ext.keys() != {'tools', 'humanInTheLoop', 'disableDataHandlingTools', 'disableDiscoveryInjectedTools'}
            or ext['tools'] != [{'toolId': TOOL_ID, 'confirmation': 'Disabled'}]
            or ext['humanInTheLoop'] != 'Disabled' or ext['disableDataHandlingTools'] is not False
            or ext['disableDiscoveryInjectedTools'] is not False):
        raise Refusal('unmapped Services bindings, confirmations or data policy; cannot export to App')


def convert(mode, folder, local=None):
    if mode not in ('check', 'render-app', 'render-services') or (local and mode == 'render-app'):
        raise Refusal('unsupported projection')
    template = read(folder / 'agent.yaml')
    service, nodes = mapping(template, 'Services template')
    if service.get('name') != 'opsin' or service.get('kind') != 'prompt':
        raise Refusal('only the opt-in OPSIN prompt agent is supported')
    if not service.get('model') or not isinstance(service.get('description'), str) or not service['description'].strip():
        raise Refusal('missing Services model or description; not inventing defaults')
    ext = service.get('discoveryExtensions')
    bindings = ext.get('tools') if isinstance(ext, dict) else None
    if not isinstance(bindings, list) or not any(
        isinstance(b, dict) and isinstance(b.get('toolId'), str) and
        (b['toolId'] == TOOL_ID or re.fullmatch(
            r'/subscriptions/[^/]+/resourceGroups/[^/]+/providers/Microsoft\.Discovery/tools/opsin', b['toolId']))
        for b in bindings
    ):
        raise Refusal('missing OPSIN binding; not synthesizing tool IDs')
    slot = nodes.get('instructions')
    if not isinstance(slot, yaml.ScalarNode) or slot.style not in ('|', '>'):
        raise Refusal('expected a Services instructions block scalar')
    if not isinstance(service['instructions'], str) or not service['instructions'].strip():
        raise Refusal('expected a nonempty Services instructions block scalar')
    check_package(folder)
    packaged = parse_companion(folder / COMPANION, service)
    source = parse_companion(local, service) if local else packaged
    prompt = f'{source.shared}\n\n{SERVICE_NOTE}\n'
    if len(prompt) > 32_000:
        raise Refusal('Services instructions exceed 32000 characters; not truncating')

    if mode != 'render-services':
        check_app_settings(service)
        if source.shared != packaged.shared or service['instructions'].removesuffix('\n') != prompt[:-1]:
            raise Refusal('prompt drift: compare the companion and Services instructions before exporting')
        return packaged.text if mode == 'render-app' else 'Static OPSIN projection matches; neither runtime was tested.\n'

    # Use PyYAML's top-level scalar marks, NOT a regex over YAML or a reconstructed
    # subset of deployment settings. Opaque native integrations stay in Services.
    result = template[:slot.start_mark.index] + '|\n' + indent(prompt, '  ') + template[slot.end_mark.index:]
    projected, _ = mapping(result, 'rendered Services template')
    if projected != {**service, 'instructions': prompt}:
        raise Refusal('cannot replace only the instructions in this template')
    return result


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--agent-dir', type=Path, default=OPSIN, help='reviewed OPSIN package including the Services template')
    modes = cli.add_subparsers(dest='mode', required=True)
    for mode in ('check', 'render-app', 'render-services'):
        parser = modes.add_parser(mode)
        if mode != 'render-app':
            parser.add_argument('--companion', type=Path, help='explicit installed local OPSIN companion (no refresh)')
        if mode != 'check':
            parser.add_argument('--out', type=Path, required=True, help='new file only; parent must already exist')
    args = cli.parse_args(argv)
    try:
        result = convert(args.mode, args.agent_dir, getattr(args, 'companion', None))
        if args.mode == 'check':
            print(result, end='')
        else:
            with args.out.open('xb') as stream:
                stream.write(result.encode('utf-8'))
            print('Static render only; review the new file. Nothing was run or deployed.')
    except FileExistsError:
        print('refused: output exists; keep it and choose a new path for comparison', file=sys.stderr)
        return 1
    except (OSError, ValueError) as exc:
        print(f'refused: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())