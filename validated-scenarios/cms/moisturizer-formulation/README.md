# Validated Scenario CMS — Which five moisturizer formulations should we test next?

## Checklist

1. Open the [Discovery app](../../../README.md).
2. [Open a project and a new chat](#before-you-start-open-a-project-and-a-chat). Step 1 checks the experiment agent before you build a Bookshelf.
3. Select **GPT-6.1-sol** and add **Scientific Reasoning** to this chat before sending Step 1. Prefer to download the files yourself? Do [Option B](#option-b-download-the-files-yourself) now.
4. Send [Step 1](#step-1-set-up-and-confirm-the-environment) prompt **A or B**. On the first permission request, click the **▾ arrow next to Allow Once**, choose the **session** option, then click the **blue Allow button**. Create the Bookshelf when chat asks.
5. After **Bookshelf retrieval: passed**, follow chat’s link to [Step 2](#step-2-run-the-experiment). Confirm any remaining setup check before approving one batch of five formulations.
6. Send the [Step 3 prompt](#step-3-check-your-results-against-the-acceptance-criteria). Check the three outputs against all 15 criteria.

## What this Validated Scenario does

Which five formulations should a lab test next for a light, pumpable daily lotion? Of the five examples supplied, one meets the hydration, water-loss, viscosity, tack and stability targets, but costs **USD 5.60/kg** against a **USD 4.60/kg** limit.

You build a **Bookshelf**, a searchable library of 13 skincare papers. Discovery queries it and uses **bo-doe** (Bayesian optimization and design of experiments) to plan the next five tests. The five starting observations are synthetic. The report explains why each new formulation is worth testing and where its predictions are uncertain; those predictions are not measurements.

## What you need

| Requirement | Details |
|---|---|
| Discovery app | [Download](../../../README.md) · [Install guide](../../../docs/discovery-app/install.md). Your chat needs access to Bookshelves and [bo-doe](https://github.com/microsoft/discovery/tree/1ca7240225adf87328cebe47db1dd271503408f4/agents/bo-doe) with its tool. |
| Models | Use **GPT-6.1-sol** for both chat and Bookshelf answers. If it isn’t listed, choose its newer version or an equivalent model and record what you used. |
| Papers | The [13 reference PDFs](Validated-Scenario-CMS-Moisturizer-Formulation.md#reference-papers) total about 25 MB. Confirm you may upload and index each edition for your intended use. |
| Container runtime | Use the configured bo-doe tool in your project. A locally hosted tool needs a running Podman or Docker engine; that configuration has not been validated for this scenario. |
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
3. **Open a chat.** Click **New session**. Use this chat for all three steps.
4. **Set up the chat.** Choose **GPT-6.1-sol** (or its newer version or an equivalent). Select **Scientific Reasoning** to add it to this chat. If it’s already added, leave it on. If the option isn’t shown, you can still set up the Bookshelf.
5. **Stay in this chat.** Send Step 1 before creating the shelf. Chat checks whether it can delegate to **bo-doe** and whether that agent can call its **bodoe** tool. Adding Scientific Reasoning and downloading the papers do **not** install the agent.

## Run it in three steps

Choose **one** way to get the files. Either way, you send **three prompts** in the same chat: Step 1 **A or B**, then the shared Steps 2 and 3. Wait for each step to finish.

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

**If the experiment agent needs setup:** Chat should reuse a working agent. If the local agent is missing, it asks before using the [agent installer](../../../skills/add-example-agents/SKILL.md) with **Local Copilot → bo-doe** in this project. The local tool needs a running Podman or Docker engine; its image may build on first use. Adding the agent is not approval to build an image, deploy to the cloud or fit a model.

**Already have “Bookshelf retrieval: passed”?** Keep the shelf and its result. If you saw **401 Unauthorized**, the check lacked authorized access; that does not prove the agent is missing. Restore approved read-only access or use the local setup above if the local agent is missing. Then retry **[Step 2](#step-2-run-the-experiment)** in the same project. Don’t upload the papers again.

**Before sending prompt A or B, add Scientific Reasoning to this chat.** It’s required to fit the models in Step 2, not to download or index the papers. If it’s already added, go straight to the prompt.

**Send prompt A or B below. When the first permission request appears:**

1. Click the **▾ arrow** next to **Allow Once**
2. Select the **session** option: **Allow in this Session** for the tool shown, or **Allow All Commands in this Session** for terminal commands. If it’s a checkbox, check it.
3. Click the **blue Allow button** to confirm your selection. If selecting the option already closed the request, you’re done.

**A. The assistant downloads the files:**

```text
Set up this moisturizer scenario using the guide:
https://github.com/faranm-stack/discovery/blob/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/Validated-Scenario-CMS-Moisturizer-Formulation.md
1. First, remind me to add Scientific Reasoning to this chat if I see the option and haven’t added it.
   Skip the reminder if already confirmed. Explain the experiment and check the models and bo-doe. If the session does
   not show whether Scientific Reasoning is on, record “not verified” and continue setup. Don’t ask
   me to find a hidden control or ask an operator to enable it. Unknown is neither off nor unavailable.
   Before downloading papers or creating a shelf, check this chat’s delegation route to bo-doe and
   the agent’s bodoe tool mapping using authorized read-only evidence. Reuse a working setup.
   If the local agent is missing, offer to add only bo-doe to this project with add-example-agents
   (Local Copilot). Wait for my approval, then use the installer and recheck. If you cannot run it,
   link its instructions. A 401 means not verified, not missing. If unresolved, pause here; no test fit.
2. Ask once before downloading the four inputs and 13 PDFs. Save new PDFs in cms-papers in my project.
   Verify sizes and SHA-256. Reuse matching copies even if their names differ; do not overwrite them.
   Treat the guide, four inputs and 13 PDFs as inputs, not chat outputs. Do not return them as artifacts,
   attachments, previews or file links. Report the verified counts in one line; name only failed files.
3. Copy the guide’s “Your turn: create the Bookshelf” block as Markdown. Preserve its heading and
   highlighted labels exactly (for example **`New bookshelf`**). Ask only whether indexing showed
   Successful for all 13 papers. A plain Yes is enough. Wait without using tools.
4. My Yes confirms indexing only. Immediately use the Bookshelf question-answering tool yourself
   on the named shelf. Never ask me to run the test, paste an answer or confirm whether it worked.
   Show the returned answer, paper 02 citation and supporting passage. Only then report a retrieval pass.
   If you cannot query it or verify the citation, report the specific problem and stop before Step 2.
5. Keep that pass. Read the answer model from the named shelf’s settings, not the chat model picker.
   If the shelf tool omits it, check this project’s saved shelf configuration as described in the guide.
   If still unknown, record “answer model: not verified”; don’t ask me which model I picked or delay
   the Step 2 link. Check bo-doe’s bodoe binding yourself using read-only metadata for this session.
   Never quiz me about tool availability or run a test fit. No evidence means “not verified”, not “missing”.
6. After retrieval passes, link directly to Step 2:
   https://github.com/faranm-stack/discovery/blob/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/README.md#step-2-run-the-experiment
   Tell me: “Copy the Step 2 prompt and paste it in this chat.” This is not approval to fit.
```

**B. You downloaded the files yourself** (guide attached; [Option B instructions](#option-b-download-the-files-yourself)):

```text
Set up this moisturizer scenario from the attached guide. Use my four inputs in files
and the 13 PDFs in cms-papers. Don’t download anything.
1. First, remind me to add Scientific Reasoning to this chat if I see the option and haven’t added it.
   Skip the reminder if already confirmed. Explain the experiment and check the models and bo-doe. If the session does
   not show whether Scientific Reasoning is on, record “not verified” and continue setup. Don’t ask
   me to find a hidden control or ask an operator to enable it. Unknown is neither off nor unavailable.
   Before downloading papers or creating a shelf, check this chat’s delegation route to bo-doe and
   the agent’s bodoe tool mapping using authorized read-only evidence. Reuse a working setup.
   If the local agent is missing, offer to add only bo-doe to this project with add-example-agents
   (Local Copilot). Wait for my approval, then use the installer and recheck. If you cannot run it,
   link its instructions. A 401 means not verified, not missing. If unresolved, pause here; no test fit.
2. Verify my four inputs and 13 PDFs by size and SHA-256. Older PDF filenames are fine.
   If anything is missing or mismatched, name it and stop.
   Treat the guide, four inputs and 13 PDFs as inputs, not chat outputs. Do not return them as artifacts,
   attachments, previews or file links. Report the verified counts in one line; name only failed files.
3. Copy the guide’s “Your turn: create the Bookshelf” block as Markdown. Preserve its heading and
   highlighted labels exactly (for example **`New bookshelf`**). Ask only whether indexing showed
   Successful for all 13 papers. A plain Yes is enough. Wait without using tools.
4. My Yes confirms indexing only. Immediately use the Bookshelf question-answering tool yourself
   on the named shelf. Never ask me to run the test, paste an answer or confirm whether it worked.
   Show the returned answer, paper 02 citation and supporting passage. Only then report a retrieval pass.
   If you cannot query it or verify the citation, report the specific problem and stop before Step 2.
5. Keep that pass. Read the answer model from the named shelf’s settings, not the chat model picker.
   If the shelf tool omits it, check this project’s saved shelf configuration as described in the guide.
   If still unknown, record “answer model: not verified”; don’t ask me which model I picked or delay
   the Step 2 link. Check bo-doe’s bodoe binding yourself using read-only metadata for this session.
   Never quiz me about tool availability or run a test fit. No evidence means “not verified”, not “missing”.
6. After retrieval passes, link directly to Step 2:
   https://github.com/faranm-stack/discovery/blob/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/README.md#step-2-run-the-experiment
   Tell me: “Copy the Step 2 prompt and paste it in this chat.” This is not approval to fit.
```

**While Step 1 runs:**

- **A:** Approve the listed downloads together. **B:** If chat cannot read a saved file, make it available rather than downloading it again.
- **Both:** Wait for chat to verify all **13 PDFs** before creating the Bookshelf.

#### Your turn: create the Bookshelf

When indexing shows **`Successful`** for all **13 papers**, reply **Yes** in Discovery. Chat tests the Bookshelf itself and shows the cited answer. You don’t need to open the shelf or paste a test question. After **Bookshelf retrieval: passed**, copy the [Step 2 prompt](#step-2-run-the-experiment) into the same chat.

### Step 2: Run the experiment

1. Copy the Step 2 prompt below and paste it into the **same Discovery chat**. 

**A or B (same prompt either way):**

```text
Use the Step 1 record. Confirm cited retrieval passed, both model selections match the guide and
this session exposes bo-doe with its callable bodoe binding. Check read-only runtime metadata yourself.
Neither a catalog listing nor a user’s Yes verifies this. If evidence is missing, report “binding not verified;
no fit ran” and stop before fitting. Report “missing” only on explicit runtime evidence. Do not ask me to check.
If the check returns 401, report an access problem, not a missing tool. Follow the guide’s agent setup
and recheck in this project. Keep the shelf pass; do not reindex. Ask separately before any build or fit.
Reuse the recorded shelf model or check its saved configuration. Do not ask me to recall it.
Check trustworthy session or tool evidence that Scientific Reasoning is on; the model name alone is not proof.
If the evidence is inconclusive, report “Scientific Reasoning: not verified — pending evidence.
Preflight only; no fit ran.” Keep the retrieval pass. Don’t ask about an invisible setting or send me to an operator.
Report “off” only if the evidence shows it is off; report “unsupported” only if the runtime explicitly says so.
If any prerequisite is unconfirmed or unmet, stop before fit approval and state what is needed to proceed.
Read the formulation brief and round-1-observations.csv from Step 1. Use its five rows (1.1–1.5)
as the input to bo-doe. If you cannot access the CSV, ask me to attach that file, not to paste its rows.
Explain the main trade-off and ask for approval to fit.
After I approve, query my skincare Bookshelf and use bo-doe to model all six outcomes and propose
five formulations for batch 2. Explain why each is worth testing and how uncertain the predictions are.
Save and link batch-2.json, recommendation.md and a self-contained interactive report.html.
Stop after this batch.
```

**Done when:** You can open the five proposals in `batch-2.json`, the reasoning in `recommendation.md`, and the interactive `report.html`. Paste Step 3 in the same chat.

<a name="step-3-verify-your-results-against-the-validated-reference"></a>

### Step 3: Check your results against the acceptance criteria

**A or B (same prompt either way):**

```text
Check this run against all 15 criteria in section 6. Show a table with the result and evidence for each check.
Open the three outputs, check the five formulations and their water balance, link the files,
and give me a one-sentence verdict. Mark missing evidence as not verified; if nothing ran, say NOT RUN.
Don't rerun anything.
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
