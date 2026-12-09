# Validated Scenario CMS — Which five moisturizer formulations should we test next?

Use five sample formulations and a Bookshelf of skincare research to plan the next five experiments for a daily face lotion. You’ll get a lab-ready batch, a written recommendation and an interactive report explaining the predictions and trade-offs.

## Checklist

1. [Open a project and a new session](#before-you-start-open-a-project-and-a-chat) with **Scientific Reasoning**, Bookshelves and the **bo-doe** experiment-planning agent.
2. Select **GPT-6.1-sol** for chat and, when you create the Bookshelf, for its answers.
3. [Set up](#step-1-set-up-and-confirm-the-environment). Chat checks your inputs, gives you the form values and asks **you** to create the Bookshelf.
4. [Plan the next five experiments](#step-2-run-the-experiment). Send this prompt after chat confirms the shelf is ready.
5. [Verify the results](#step-3-verify-your-results-against-the-validated-reference). Open your three files and check the 15 results.

## What this Validated Scenario does

The lotion needs to hydrate skin, reduce water loss, pump easily, feel non-sticky, remain stable and meet a cost limit. One of the five supplied formulations meets the other five targets but costs **$5.60/kg** against a **$4.60/kg** limit.

Discovery queries the papers, then uses **bo-doe** (Bayesian optimization and design of experiments) to fit a model for each outcome. For each proposed formulation you’ll see why it is worth testing and where the model is uncertain. The five starting observations are synthetic example data; the values for the next five are predictions, not measurements.

## What you need

| Requirement | Details |
|---|---|
| Discovery project | Use Discovery Services, or a desktop project where **the same session** can query your shelf and invoke [bo-doe](https://github.com/microsoft/discovery/tree/1ca7240225adf87328cebe47db1dd271503408f4/agents/bo-doe). A desktop shelf is not automatically available in Services. |
| Models | Use **GPT-6.1-sol** for both chat and Bookshelf answers. If it isn’t listed, choose its newer version or an equivalent model and record what you used. |
| Papers | Gather the [14 reference papers](Validated-Scenario-CMS-Moisturizer-Formulation.md#reference-papers) in editions you may index. Paper 11, [*Topical Vitamin C and the Skin*](https://jcadonline.com/topical-vitamin-c-and-the-skin-mechanisms-of-action-and-clinical-applications/), is free to read; use it in the shelf only if your organization has permission. [Publisher permissions](https://jcadonline.com/permissions/). If a required paper cannot be used, stop before indexing. |
| Container runtime | None on the desktop if bo-doe runs in Services. For a local bo-doe tool, use an already configured tool and running Podman or Docker engine. The local optimizer route has not been validated for this scenario. |
| Computer / disk | No client OS, architecture or storage minimum has been validated for this package. The project needs space for the approved papers, their index and the output files. |

## How long it takes

| Stage | Time |
|---|---|
| Gather the inputs | Not measured. Record this separately from indexing. |
| Index the Bookshelf | A reference Services shelf indexed the 14 articles in **5 min 9 s**. The criterion for your run is **under 20 minutes**. |
| Recommend and verify | Not measured end to end. Record the time for the recommendation and the time to verify the three files separately. |

## What's in the files

- [Formulation brief](files/round-2-input.md) and [five observations](files/round-1-observations.csv): nine formulation settings and six outcomes for each experiment.
- [Lab JSON schema](files/batch-2.schema.json): the format and bounds for the next five experiments. It contains no example results.
- [Paper sources](files/paper-sources.json): titles, article links, use terms and checksums for identifying the correct editions. The papers stay with their publishers and archives.

## Before you start: open a project and a chat

In the desktop app, go to **Projects → New project**, choose an empty folder such as `Validated-Scenario-CMS-Moisturizer`, then **Open local project → New session**. If you're using Services, open your authorized test project instead and start a fresh session there. Select the base model, enable **Scientific Reasoning**, and check that `bo-doe` and Bookshelves are available to that session. If they aren't, record the missing capability rather than switching projects midway. Don't use or overwrite a shared demo shelf.

## Run it in three steps

Paste **one box per step** in the same chat. Wait for each step to finish. Step 1 contains the guide link. If you already downloaded the [guide and inputs](Validated-Scenario-CMS-Moisturizer-Formulation.md#required-files), attach them and use the same prompts.

### Step 1: Set up and confirm the environment

```text
Set up this moisturizer scenario: https://github.com/faranm-stack/discovery/blob/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/Validated-Scenario-CMS-Moisturizer-Formulation.md
Use my attached files if provided. Explain the experiment and check Scientific Reasoning, both models and bo-doe. Ask before downloading; verify that I can index all 14 papers. Show the numbered form steps here and ask me to create the Bookshelf myself. Wait for me to confirm it shows Successful for all 14 papers. Only then ask the shelf a test question, show its source and tell me whether I’m ready for Step 2. Don’t fit a model yet.
```

**What happens next:** Chat asks, **“Please create the Bookshelf using the steps above. Does it show Successful for all 14 papers?”** Open **AI capabilities → Bookshelves → New bookshelf**, follow the [numbered form instructions](Validated-Scenario-CMS-Moisturizer-Formulation.md#create-the-bookshelf-manually), and time the indexing. Reply **Yes, it shows Successful**, **Not yet — show me the steps**, or **It shows Failed**. Chat waits; it does not create the shelf for you. Continue when its test answer names a paper and chat says **Ready**.

### Step 2: Run the experiment

```text
Use the formulation brief and observations 1.1–1.5. Explain the main trade-off and ask before starting. After I approve, query my skincare Bookshelf and use bo-doe to model all six outcomes and propose five formulations for batch 2. Explain why each is worth testing and how uncertain the predictions are. Save and link batch-2.json, recommendation.md and a self-contained interactive report.html. Stop after this batch.
```

**Done when:** You can open the JSON, written recommendation and interactive report from your run.

### Step 3: Verify your results against the validated reference

```text
Check this run against all 15 criteria in section 6. Show a table with the result and evidence for each check. Open the three outputs, check the five formulations and their water balance, link the files, and give me a one-sentence verdict. Mark missing evidence as not verified; if nothing ran, say NOT RUN. Don't rerun anything.
```

**Done when:** All 15 checks have evidence and pass. This means the workflow produced a supported plan, **not** that the five proposed formulations meet the six lab targets. If blocked, keep the step, model, timing and sanitized error; do not post licensed paper text or private project data.

## Supporting files

See [required files](Validated-Scenario-CMS-Moisturizer-Formulation.md#required-files) for sizes and checksums, and [reference papers](Validated-Scenario-CMS-Moisturizer-Formulation.md#reference-papers) for the reading list. **Validation status:** a complete 15/15 run has not yet been recorded for this configuration.