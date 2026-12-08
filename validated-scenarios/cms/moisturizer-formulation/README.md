# Validated Scenario CMS — Which five moisturizer formulations should we test next?

**Test copy on this fork; no passing run is claimed.** Start with [Step 1](#step-1-set-up-and-confirm-the-environment). The [full guide](Validated-Scenario-CMS-Moisturizer-Formulation.md) has the same three prompts, the [manual Bookshelf walkthrough](Validated-Scenario-CMS-Moisturizer-Formulation.md#create-the-bookshelf-manually), and the [14-paper list](Validated-Scenario-CMS-Moisturizer-Formulation.md#reference-papers).

**Before you index:** 13 papers have a checked public PDF. For [paper 11](https://pubmed.ncbi.nlm.nih.gov/29104718/), bring a readable copy you have permission to index and record its source and checksum. The public record is not a PDF. If any paper is missing or its terms don't permit your use, stop at setup; don't silently run with 13.

## Checklist

1. Open a new Discovery session in a project where you can use Scientific Reasoning, a Bookshelf and **bo-doe** (Bayesian optimization / design of experiments). [Project and chat setup](#before-you-start-open-a-project-and-a-chat).
2. Select **GPT-6.1-sol** for the session and for Bookshelf answers. This is the owner's specified setup, not a claim that this package has passed.
3. [Set up and confirm](#step-1-set-up-and-confirm-the-environment). You create the Bookshelf; record how long indexing takes. Stop if the corpus is unconfirmed.
4. [Run one round](#step-2-run-the-experiment). Use the five supplied rows to **propose** five more. No physical or simulated experiments run.
5. [Check the result](#step-3-verify-your-results-against-the-validated-reference). Open the lab JSON, the written recommendation and the interactive report. Check all 15 criteria.

## What this Validated Scenario does

Imagine your team has tried five versions of a light face lotion. Which five should it make next? Discovery consults the skincare papers, then uses **bo-doe** to fit models to the five supplied observations. It weighs six goals together: hydration, reduced water loss through the skin, viscosity, tack, stability and cost.

The result is a **lab plan**, not a winning product. You get five proposed recipes, why each is worth trying, predicted outcomes and a statement of uncertainty. The starting observations are synthetic demonstration data. There are no measured results for the proposed recipes. We stop at the handoff from round 1 to round 2; the cold start, lab simulator and later rounds are not part of this scenario.

## What you need

| Requirement | Details |
|---|---|
| Discovery project | Andre's reference environment is Discovery Services. To try the desktop app, check that **the same session** can query your shelf and use a working [bo-doe agent](https://github.com/microsoft/discovery/tree/1ca7240225adf87328cebe47db1dd271503408f4/agents/bo-doe). A local shelf is not automatically a Services shelf. Record which route you actually test. |
| Models | Specified base and Bookshelf answer model: **GPT-6.1-sol**. If unavailable, record the newer version or equivalent model actually used and label it a different profile; do not claim validation of the specified profile. |
| Papers | The 14 works in the [source register](files/paper-sources.json), from the original DOI/publisher or an authorized open-access source. A public download is not blanket permission for commercial use or indexing. Do not upload protected copies or substitute papers. |
| Container runtime | None on the desktop if bo-doe runs in Services. For a local bo-doe tool, use an already configured tool and running Podman or Docker engine. The local optimizer route has not been validated for this scenario. |
| Computer / disk | No client OS, architecture or storage minimum has been validated for this package. The project needs space for the approved papers, their index and the output files. |

## How long it takes

| Stage | Time |
|---|---|
| Setup | Not measured. Time paper acquisition separately from indexing. |
| Index the Bookshelf | Required: **under 20 minutes**. The historical Services shelf recorded about 5 min 9 s of indexing (about 7 min 58 s from enrichment start to index end). Measure your own run; this is not a guaranteed time. |
| Propose five / verify the three outputs | Not measured. Record each separately; do not include a 28-day lab wait. |

## What's in the files

- [Fixed input prompt](files/round-2-input.md) and [round-1 observations](files/round-1-observations.csv): the same five inputs and six outcomes per row. Use these, not the earlier cold-start task.
- [Lab JSON schema](files/batch-2.schema.json): the format and bounds for the next five experiments. It contains no example results.
- [Paper-source register](files/paper-sources.json): the 14 works in the actual shelf source, original identifiers, access information, and bytes/hashes for the 13 verified public editions. Paper 11 has a PubMed record, with no DOI listed. No PDFs are hosted here. The [older archive inventory](files/corpus.manifest.json) is not a download list.

## Before you start: open a project and a chat

In the desktop app, go to **Projects → New project**, choose an empty folder such as `Validated-Scenario-CMS-Moisturizer`, then **Open local project → New session**. If you're using Services, open your authorized test project instead and start a fresh session there. Select the base model, enable **Scientific Reasoning**, and check that `bo-doe` and Bookshelves are available to that session. If they aren't, record the missing capability rather than switching projects midway. Don't use or overwrite a shared demo shelf.

## Run it in three steps

Paste **one box per step**, in order, in the same chat. Wait for each step to finish. Step 1 contains the guide link. If you prefer to download the inputs yourself, attach the [guide and files from this branch](Validated-Scenario-CMS-Moisturizer-Formulation.md#required-files) first and use **the same three boxes**. The longer scientific brief is an input to Step 2, not a fourth prompt.

### Step 1: Set up and confirm the environment

```text
Set up this moisturizer scenario: https://github.com/faranm-stack/discovery/blob/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/Validated-Scenario-CMS-Moisturizer-Formulation.md
Use the attached guide and files if I supplied them. Explain how we'll use the five observations. Check Scientific Reasoning, both models and bo-doe. Ask before downloading anything, then verify the inputs. Show the numbered Bookshelf form steps in chat; I'll create and time it myself. Wait for me to confirm indexing is finished, then ask the shelf a test question and show its source. Tell me Ready or Blocked and why. Don't fit a model yet.
```

**Your manual step:** After checking the papers, open **AI capabilities → Bookshelves → New bookshelf** in the app. Follow the [form values and clicks in the guide](Validated-Scenario-CMS-Moisturizer-Formulation.md#create-the-bookshelf-manually). Upload just the 14 permitted PDFs. Start your timer when indexing starts; wait for **Successful**, then return to the same chat. Don't send Step 2 until the shelf answers the test question with a named paper and the assistant says **Ready**.

### Step 2: Run the experiment

```text
Use the guide's fixed brief and the five supplied observations, 1.1 to 1.5. Explain the main trade-off and ask before starting. After I approve, query my skincare Bookshelf and use bo-doe to fit the six outcomes and propose five formulations for batch 2. Save and link batch-2.json, recommendation.md and a self-contained interactive report.html. Label predictions and uncertainty. Stop there; don't simulate measurements or start another round.
```

**Done when:** You can open three files from this run. An agent's promise to create them is not an output.

### Step 3: Verify your results against the validated reference

```text
Check this run against all 15 criteria in section 6. Show a table with the result and evidence for each check. Open the three outputs, check the five formulations and their water balance, link the files, and give me a one-sentence verdict. Mark missing evidence as not verified; if nothing ran, say NOT RUN. Don't rerun anything.
```

**Done when:** All 15 checks have evidence and pass. This means the workflow produced a supported plan, **not** that the five proposed formulations meet the six lab targets. If blocked, keep the step, model, timing and sanitized error; do not post licensed paper text or private project data.

## Supporting files

See the [guide's required-file table](Validated-Scenario-CMS-Moisturizer-Formulation.md#required-files) for exact byte sizes and SHA-256 hashes. The [older prompt](files/moisturizer-prompt.md) and [archive inventory](files/corpus.manifest.json) remain as historical material only; neither replaces the warm-start prompt or a readable, confirmed Bookshelf.