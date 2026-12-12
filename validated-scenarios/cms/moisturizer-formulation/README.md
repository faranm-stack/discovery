# Validated Scenario CMS — Which five moisturizer formulations should we test next?

## Checklist

1. **[Set up the Bookshelf](#step-1-set-up-and-confirm-the-environment).** Open a [new project chat](#before-you-start-open-a-project-and-a-chat) and send prompt **A** (or **B** if you have the files). Create the shelf when chat asks. Reply **Yes** when all **13 papers** show **Successful**. Chat then checks one citation.
2. **[Run the experiment](#step-2-run-the-experiment).** When chat shows the cited answer, keep **Discovery** selected and reply **“Run the experiment”**. Review the plan before you switch agents or approve the batch.
3. **[Verify the results](#step-3-check-your-results-against-the-acceptance-criteria).** When chat links the three result files, reply **Verify results**. Chat checks all 15 criteria, gives a final verdict and stops.

## What this Validated Scenario does

Which five formulations should a lab test next for a light, pumpable daily lotion? Of the five examples supplied, one meets the hydration, water-loss, viscosity, tack and stability targets, but costs **USD 5.60/kg** against a **USD 4.60/kg** limit.

You build a **Bookshelf**, a searchable library of 13 skincare papers. Discovery queries it and uses **bo-doe** (Bayesian optimization and design of experiments) to plan the next five tests. The five starting observations are synthetic. The report explains why each new formulation is worth testing and where its predictions are uncertain; those predictions are not measurements.

## What you need

| Requirement | Details |
|---|---|
| Discovery app | [Download](../../../README.md) · [Install guide](../../../docs/discovery-app/install.md). Your chat needs access to Bookshelves and [bo-doe](https://github.com/microsoft/discovery/tree/1ca7240225adf87328cebe47db1dd271503408f4/agents/bo-doe) with its tool. |
| Models | Use **GPT-6.1-sol** for both chat and Bookshelf answers. If it isn’t listed, choose its newer version or an equivalent model and record what you used. |
| Papers | The [13 reference PDFs](Validated-Scenario-CMS-Moisturizer-Formulation.md#reference-papers) total about 25 MB. Confirm you may upload and index each edition for your intended use. |
| Local experiment | No container engine is needed for Step 1. Step 2 uses a running **Podman or Docker** engine to fit the models. You don’t need both or a preinstalled agent. If neither engine is installed, chat should offer local Podman setup before the fit. |
| Computer / disk | No client OS, architecture or storage minimum has been validated for this package. The project needs space for the approved papers, their index and the output files. |

## How long it takes

| Stage | Time |
|---|---|
| 1. Set up and index | Not measured for this set. Time indexing separately from downloads and enrichment; indexing must take **under 20 minutes** to pass. |
| 2. Recommend five formulations | Not measured. Record the time to produce the batch and reports. |
| 3. Verify the outputs | Not measured. Record the time to check the three files. |

## What's in the files

- [Formulation brief](files/round-2-input.md) and [five observations](files/round-1-observations.csv): nine formulation settings and six outcomes for each experiment.
- [Lab JSON schema](files/batch-2.schema.json): the format and bounds for the next five experiments. It contains no example results.
- [Paper sources](files/paper-sources.json): titles, article links, use terms and checksums for identifying the correct editions. The papers stay with their publishers and archives.

## Before you start: open a project and a chat

1. **Open Discovery.** Click **Projects → New project**.
2. **Choose a folder.** Under **Downloads**, choose or create an empty folder such as `Validated-Scenario-CMS-Moisturizer`. Select it and click **Open local project**.
3. **Open a chat.** Click **New session**. In the model menu, choose **GPT-6.1-sol** (or its newer version or an equivalent). Use this chat for all three steps.

## Run it in three steps

Choose **one** way to get the files: Step 1 **A or B**. For Steps 2 and 3, reply to the next prompt in chat. You don’t have to come back to this page.

### Option A: the assistant downloads the files (recommended)

Go straight to [Step 1](#step-1-set-up-and-confirm-the-environment) and paste **A**. The guide link is in the prompt. Chat asks before downloading the four input files and the 13 permitted PDFs.

### Option B: download the files yourself

1. **Save the guide.** Under [Supporting files](#supporting-files), right-click **Download the guide**, choose **Save link as**, and save the Markdown file in your project folder.
2. **Save the four inputs.** Create a `files` folder beside the guide. Save each **Download** link in the [supporting-files table](#supporting-files) there, using the filename shown. Get the guide and inputs from the same revision.
3. **Save the papers.** Create an empty `cms-papers` folder beside `files`. Open the [paper table](Validated-Scenario-CMS-Moisturizer-Formulation.md#reference-papers). For each edition you may index, right-click its PDF link, choose **Save link as**, and use the filename shown, not the browser’s suggested name.
4. **Check the folder.** You need **13 PDFs**, numbered **01–13** for new downloads. Older filenames are fine if the files match the recorded sizes and checksums. Keep the guide, CSV and JSON files out of `cms-papers`.
5. **Attach the guide.** Use the attachment button in the same chat to select the saved guide. Keep the four inputs in the project's `files` folder.
6. Go to [Step 1](#step-1-set-up-and-confirm-the-environment) and paste **B**. Chat checks your copies; it does not download replacements.

### Step 1: Set up and confirm the environment

**Send prompt A or B below. If a tool permission request appears:**

If the blue button already says **Allow all for this session**, click it once. Otherwise use the **▾ arrow** next to **Allow Once**, choose the **session** option, and confirm if the card stays open. Use this only for tools you trust. It applies to that session and scope, not every future chat or the experiment itself.

**A. The assistant downloads the files:**

```text
Help me create a new moisturizer Bookshelf in this project using this guide:
https://github.com/faranm-stack/discovery/blob/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/Validated-Scenario-CMS-Moisturizer-Formulation.md
Ask once before downloading the four inputs and 13 PDFs. Save new PDFs in cms-papers in my project.
Verify sizes and SHA-256; reuse matching files without overwriting them. Report counts, not file cards.
Show the guide’s formatted “Your turn: create the Bookshelf” instructions in chat and wait for my Yes.
Then query the shelf yourself. Show the paper 02 citation and supporting passage from its answer.
If they match, say “Your Bookshelf is ready. Next: Step 2 — Run the experiment.” Link that step,
then show these two lines in chat:
Agent for this reply: **Discovery**. Select **Scientific Reasoning** only after Discovery shows the plan.
Reply: “Run the experiment”
Then wait.
Otherwise say what failed and how to resume. Leave the experiment tools and model fit for Step 2.
```

**B. You downloaded the files yourself** (guide attached; [Option B instructions](#option-b-download-the-files-yourself)):

```text
Help me create a new moisturizer Bookshelf in this project using the attached guide.
Use the four inputs in files and the 13 PDFs in cms-papers. Don’t download anything.
Verify sizes and SHA-256, regardless of PDF filename. Report counts, not file cards.
Show the guide’s formatted “Your turn: create the Bookshelf” instructions in chat and wait for my Yes.
Then query the shelf yourself. Show the paper 02 citation and supporting passage from its answer.
If they match, say “Your Bookshelf is ready. Next: Step 2 — Run the experiment.” Link that step,
then show these two lines in chat:
Agent for this reply: **Discovery**. Select **Scientific Reasoning** only after Discovery shows the plan.
Reply: “Run the experiment”
Then wait.
Otherwise say what failed and how to resume. Leave the experiment tools and model fit for Step 2.
```

**While Step 1 runs:**

- **A:** Approve the listed downloads together. **B:** If chat cannot read a saved file, make it available rather than downloading it again.
- **Both:** Wait for chat to verify all **13 PDFs** before creating the Bookshelf.

#### Your turn: create the Bookshelf

When all **13 papers** show **`Successful`**, reply **Yes**. Discovery checks the citation and links to **Step 2**. Keep **Discovery** selected for **“Run the experiment”**. **Yes** confirms indexing; it does not start the experiment.

### Step 2: Run the experiment

1. With **Discovery** selected, reply **“Run the experiment”** in the same chat. Discovery checks the local setup, asks about anything it needs to install, and shows the plan for one batch of five.
2. **When that turn finishes**, open **Select an agent** (the menu showing **Discovery**) and choose **Scientific Reasoning**. If it’s already selected, leave it selected. If you approve the plan, send **“Approve one batch. Assess the trade-offs.”** Selecting the agent alone does not start it or approve a fit.
3. After the assessment, follow chat’s instruction to send **“Fit the approved batch”** to the agent it names in this conversation. That uses the approval you just gave; it is not a second fit.

**A or B (same prompt either way):**

```text
I will select Scientific Reasoning for this experiment. Prepare one batch of five from the brief and
five observations verified in Step 1. Discovery: check the engine, bo-doe and its image. Reuse what
works; ask once for only the setup actions still needed.
Use the Step 1 record to show the plan and main trade-off in this chat.
Do not start Scientific Reasoning from Discovery. End your turn by asking me to select Scientific
Reasoning in the agent picker and reply “Approve one batch. Assess the trade-offs.” if I agree.
Wait for my reply. After approval, the selected reasoning agent queries my shelf for formulation
evidence and assesses the trade-offs; it does not dispatch a fit.
On success, return the assessment and name the agent to select for “Fit the approved batch”.
Only bo-doe fits the six outcomes. Report predictions and uncertainty for each of the five proposals.
Keep this run’s approval. If reasoning access is denied, stop before fitting; don’t retry in a loop.
Link batch-2.json, recommendation.md and the self-contained interactive report.html. Stop after this batch.
When all three files are ready, link “Next: Step 3 — Verify results” and invite me to reply
“Verify results” to use that prompt in this chat. Then wait. If blocked, say why instead.
```

**Done when:** Chat links the batch, recommendation and interactive report. Under **Next: Step 3 — Verify results**, reply **Verify results**.

<a name="step-3-verify-your-results-against-the-validated-reference"></a>

### Step 3: Check your results against the acceptance criteria

Reply **Verify results** in the same chat, or paste the full prompt below. This checks the existing run; it doesn’t start another one.

**A or B (same prompt either way):**

```text
Verify this run against all 15 criteria in section 6. Open and link the three outputs, check the five
formulations and their water balance, and show one row of evidence per criterion. Don’t rerun anything.
Finish with “Verification complete” and a one-sentence verdict: PASS only for 15/15, FAIL for an
observed failure, NOT VERIFIED for missing evidence without a failure, or NOT RUN if nothing ran. Stop.
```

**What you'll see:** A 15-row table with evidence, links to all three outputs and a one-sentence verdict. An observed failure is **FAIL**; missing evidence is **not verified**. If nothing ran, the verdict is **NOT RUN**.

**Done when:** You have a verdict for this run. A pass requires **15/15** with evidence. It means the workflow produced a supported plan, not that the lab targets have been met.

**Something went wrong?** Record the step, model, elapsed time and exact error. Remove personal paths, project details and licensed paper text before sharing.

## Supporting files

[Download the guide](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/Validated-Scenario-CMS-Moisturizer-Formulation.md). Save these four inputs in `files`. The [13 paper downloads](Validated-Scenario-CMS-Moisturizer-Formulation.md#reference-papers) go in `cms-papers` instead.

| Original filename | Bytes | SHA-256 | Purpose | Download |
| --- | ---: | --- | --- | --- |
| `round-2-input.md` | 4508 | `d968fa925ad248c922fc619ea1f36014fd21a1c0394043f524063d8ec3e0789d` | Formulation brief and targets | [Download](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/round-2-input.md) |
| `round-1-observations.csv` | 585 | `bc89894b2ee21d6320773c6dcd738549557b0d556bda9b5cc24c096ebfb65081` | Five synthetic starting observations | [Download](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/round-1-observations.csv) |
| `batch-2.schema.json` | 1560 | `a334716074b9bae83e26bea49fb6fdbde3d6b23a1892426a4b7b85ada8a0f6cc` | Format and bounds for batch 2 | [Download](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/batch-2.schema.json) |
| `paper-sources.json` | 8814 | `b0c148851e25f062aad6e493c7b91f5f182543f0ffde0e28ba3f094e01a43ed3` | Paper filenames, editions, licenses and checksums | [Download](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/paper-sources.json) |

## Status and next steps

- **Inputs checked:** All 13 papers have recorded editions and checksums. The PDFs are linked, not redistributed.
- **End-to-end test pending:** No complete 15/15 run or indexing time has been recorded for this 13-paper set.
