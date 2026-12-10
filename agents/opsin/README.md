# OPSIN Agent for Microsoft Discovery

> Open Parser for Systematic IUPAC Nomenclature: convert chemical names into structures (SMILES/InChI/CML).

**Domain:** Cheminformatics  
**Upstream project:** [https://github.com/dan2097/opsin](https://github.com/dan2097/opsin)  
**License:** MIT  
**Compute:** CPU-only (no GPU required)

## Overview

OPSIN reads chemical names from text files and writes structures and a count.
This **opt-in, one-agent demonstrator** pairs the existing Discovery Services
definition with a local GitHub Copilot (GHCP) agent for the Discovery App. It is
not a catalog migration or a proposed requirement for other agents.

## Capabilities

- Convert IUPAC names to SMILES and InChI
- Batch name-to-structure conversion

## Architecture

Author the **shared instructions** in [the GHCP descriptor](integrations/opsin.agent.md),
above its marked App-only block. That block adapts the action to a local terminal;
it is never part of the Services prompt. [The catalog YAML](agent.yaml) remains a
standalone Services definition and the authority for **all deployment settings**.
Its instructions are a checked projection, not a second place to author the prompt.
The [offline converter](../../.github/scripts/portable_agent.py) replaces only that
scalar, leaving model options, bindings, confirmations and data policy in place.

| Surface | Where the model / tool run | GPU | Authentication and boundaries |
|---|---|---|---|
| Discovery App / local GHCP | Copilot chat model; OPSIN in a **local** Podman or Docker engine. Local tool execution does not mean offline model inference. | No GPU for OPSIN. | Copilot entitlement, a trusted workspace and permission for the terminal and mounts. No Azure deployment or OPSIN API key. Respect host approval prompts. |
| Discovery Services | Project chat-model deployment; bound Discovery tool on a CPU node pool using its registry image. | `gpu: 0` for both minimum and maximum tool resources. | Authorized project identity, model and tool access, input/output storage and image pull access. Keep the template's policy; never copy credentials into a descriptor. |
| GHCP cloud coding agent | A separate hosted environment, **not** the App's local engine or a Discovery Services project. | No local GPU, container-engine access or accelerator entitlement may be assumed. | This local descriptor targets `vscode`; provisioning runners, credentials, network or workflow privileges is outside this example. |

## Tools

| Action | Description |
|---|---|
| `name_to_structure` | Convert chemical names (one per line in a text file) to SMILES. |

## Container Dependencies

- **conda-forge:** openjdk
- **pip:** py2opsin

## Usage

### Three paths, one selected agent

These correspond to the Local, Discovery and LocalToDiscovery paths in
[add-example-agents v1.16](../../skills/add-example-agents/SKILL.md). The skill
describes installation and deployment; the commands here only check or render
files. Use Python with **PyYAML already available**, from the checkout root:

```text
py -3.12 .github/scripts/portable_agent.py check
```

1. **Catalog → local GHCP (App).** `render-app` checks the Services projection
	before exporting the reviewed descriptor. To opt in, explicitly place the
	companion at `.github/agents/opsin.agent.md` in the chosen project. From this
	checkout, with that parent directory already present, use
	`py -3.12 .github/scripts/portable_agent.py render-app --out .github/agents/opsin.agent.md`.
	In another project keep the OPSIN package (including the tool and case) under
	`discovery_catalog/opsin`. From that project's root, set `$converter` to the
	absolute path of the linked converter in this checkout; it isn't installed
	with the agent. Use `py -3.12 $converter --agent-dir discovery_catalog/opsin render-app --out .github/agents/opsin.agent.md`.
	If a companion exists, export to a new scratch file and compare;
	never overwrite local instructions. No images are built at install time.
2. **Catalog → Services.** After `check`, [agent.yaml](agent.yaml) is the catalog
	input; `py -3.12 .github/scripts/portable_agent.py render-services --out opsin.catalog.review.yaml`
	renders the candidate to a **new** file for inspection. In a separately
	authorized deployment, reuse the registered OPSIN tool and its verified image.
	If the registration is missing, check for the image before considering a
	separate registration or build. The converter does none of this.
3. **Installed local companion → Services.** Do not refresh the local source from
	upstream. From the same project root, using the local OPSIN package and its
	original Services settings, run
	`py -3.12 $converter --agent-dir discovery_catalog/opsin render-services --companion .github/agents/opsin.agent.md --out opsin.local.review.yaml`.
	In the catalog layout use `agents/opsin` instead. The shared text comes from
	the **specified local companion**; only the matching, delimited App adapter is
	removed. The local name and description are checked against the template;
	conflicts require review, not silent renaming or truncation. Diff the candidate
	before accepting changes. No existing file is updated and no agent is published.

Use the rendered files for this proposal. The unmodified v1.16 skill does not
call this converter: its Local path overwrites the companion, and its
LocalToDiscovery path scrubs a generated preamble and takes the name and
description from the companion, with a description fallback and length cap.
It does not recognize this descriptor's App-only boundary.

The converter recognizes the reviewed App block by a fingerprint of its UTF-8
text (LF line endings, excluding delimiters). A changed block is refused even
if both local copies match each other. Review any new local behavior and its
Services mapping before updating that fingerprint. It is **not** an image digest.

On the App path, inspect the local image first and run by its **actual image ID**.
Only a confirmed cold miss warrants offering a separately approved build from
[the OPSIN tool context](tools/opsin); never build every image. On Services,
identify the actual bound tool and registry image in the destination. A matching
`latest` tag or rebuilding the same Dockerfile does not establish identical images.

### Shared DOC-106 case (App and Services)

Use [the case](test-case.json) and its sole input,
[alcohol-name.txt](test-inputs/alcohol-name.txt), on **both** surfaces. In the App
select the installed OPSIN agent and use the fixture directory read-only. In
Services stage the same file as the only input and select the bound OPSIN agent.
Use a fresh output location for each. Send this prompt verbatim:

> Use OPSIN to convert the name in alcohol-name.txt to SMILES. Report the name count and the SMILES from the output artifacts.

**Expected, not observed:** `final_results.json` has integer `summary.names = 1`
and lists `structures.json`. The latter has exactly one record, `name = ethanol`,
and a nonempty `smiles` for neutral ethanol (reference `CCO`; accept an equivalent
encoding of the same structure). The final answer must agree with those files.

**Evidence gate.** For each independently authorized run, record the source
revision, exact case and input hash, host/model, actual image identity, and the
completed `name_to_structure` call with its inputs and fresh output location.
Inspect both native files **from that call**, record their hashes and compare
their contents to the case. For Services, check the effective binding, available
action and policy as well. An answer, zero exit code, image inspection, successful
registration or static check alone is insufficient. Missing provenance or an
unreadable artifact leaves that surface unverified. **Neither runtime has been
validated by this demonstrator.**

## Prerequisites

- Offline authoring and checks need the OPSIN catalog folder, Python and PyYAML;
	no model, engine, registry, or Azure login is needed.
- For an App run, the selected GHCP host must expose `read/readFile` and
	`execute/runInTerminal`, with PowerShell, a working engine and the reviewed
	OPSIN image. These tool names do not grant permissions. If either is unavailable,
	stop rather than enabling a broader tool set.
- For a Services run, the project must have a compatible model deployment, the
	bound OPSIN action, storage and a suitable CPU node pool. Provisioning is separate.

## Configuration

| Parameter | Description | Example |
|---|---|---|
| `{{CHAT-MODEL}}` | Services-only deployment selection; GHCP uses its host's model. | Keep the catalog placeholder until authorized deployment. |
| `{{opsinToolId}}` | Services-only approved OPSIN tool binding; not a GHCP tool alias. | Resolve against the intended project's tool registration. |
| `input_directory` | Directory containing the input files for a run. | `/data/in` |
| `output_directory` | Directory where `final_results.json` and artifacts are written. | `/data/out` |
| `output_format` | Requested structure format. The shared case uses SMILES. | `SMILES` |

## Known Limitations

- The static converter supports **only this reviewed OPSIN CPU pairing**. It
	refuses a missing template, ambiguous adapter, conflicting identity or unmapped
	capability. Treat shared prompt edits as instructions for human review, not an
	executable program. Render to a new file; compare it to the old one before
	reconciling any drift. It does not import historical companions by guessing
	from headings or horizontal rules.
- A **keyed MCP connector** is not a local image or a tool-free prompt. Keep
	authorization, connection references, allowed tool names and approval policy
	on their original host. Native Services tools, knowledge bases and unmapped
	extensions stay in the Services template; App export refuses them. GHCP-only
	hooks, handoffs, agents, tool grants or model overrides need explicit mapping.
- A **genuinely tool-free** agent needs no image. v1.16 has a separate tool-free
	promotion path; this converter does not infer it from a missing tool folder.
	GPU agents need a compatible local device/runtime or a suitable Services pool;
	they are not converted to CPU agents. No other agent or hosting surface was tested.
- The Dockerfile uses a mutable base and package dependencies. Revision and image
	identity matter. The shared case covers SMILES for one name, not batch accuracy,
	other formats, performance, hosted compatibility or parity between models.

## Contributing

See the repository [`CONTRIBUTING.md`](../../CONTRIBUTING.md) for the catalog's contribution workflow.
