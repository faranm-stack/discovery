# Validated Scenario CMS — Which five moisturizer formulations should we test next?

## Checklist

1. Open the [Discovery app](../../../README.md) or your authorized Discovery Services project.
2. [Open a project and a new chat](#before-you-start-open-a-project-and-a-chat) with Bookshelves and **bo-doe**.
3. Select **GPT-6.1-sol** and enable **Scientific Reasoning**. Prefer to download the files yourself? Do [Option B](#option-b-download-the-files-yourself) now.
4. Open [Step 1](#step-1-set-up-and-confirm-the-environment). Choose your chat approval setting **before** pasting prompt A or B. Create the Bookshelf when chat asks.
5. Send the [Step 2 prompt](#step-2-run-the-experiment) after chat says **Ready**. Approve one batch of five formulations.
6. Send the [Step 3 prompt](#step-3-check-your-results-against-the-acceptance-criteria). Check the three outputs against all 15 criteria.

## What this Validated Scenario does

Which five formulations should a lab test next for a light, pumpable daily lotion? Of the five examples supplied, one meets the hydration, water-loss, viscosity, tack and stability targets, but costs **USD 5.60/kg** against a **USD 4.60/kg** limit.

You build a **Bookshelf**, a searchable library of 13 skincare papers. Discovery queries it and uses **bo-doe** (Bayesian optimization and design of experiments) to plan the next five tests. The five starting observations are synthetic. The report explains why each new formulation is worth testing and where its predictions are uncertain; those predictions are not measurements.

## What you need

| Requirement | Details |
|---|---|
| Discovery access | Use an authorized Services project, or the desktop app ([download](../../../README.md) · [install guide](../../../docs/discovery-app/install.md)). The same session must be able to query your shelf and invoke [bo-doe](https://github.com/microsoft/discovery/tree/1ca7240225adf87328cebe47db1dd271503408f4/agents/bo-doe) with its tool. |
| Models | Use **GPT-6.1-sol** for both chat and Bookshelf answers. If it isn’t listed, choose its newer version or an equivalent model and record what you used. |
| Papers | The [13 reference PDFs](Validated-Scenario-CMS-Moisturizer-Formulation.md#reference-papers) total about 25 MB. Confirm you may upload and index each edition for your intended use. |
| Container runtime | None on the desktop if bo-doe runs in Services. For a local bo-doe tool, use an already configured tool and running Podman or Docker engine. The local optimizer route has not been validated for this scenario. |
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

1. **Open Discovery.** On the desktop, go to **Projects → New project**. In Services, open your authorized test project instead and skip to item 3.
2. **Choose a folder.** Under **Downloads**, choose or create an empty folder such as `Validated-Scenario-CMS-Moisturizer`. Select it and click **Open local project**.
3. **Open a chat.** Click **New session**. Keep the same project and chat for all three steps; a desktop shelf is not automatically available in Services.
4. **Set the model.** Choose **GPT-6.1-sol** (or its newer version or an equivalent) and turn on **Scientific Reasoning**.
5. **Check access.** Make sure this session can use Bookshelves and the **bo-doe** agent with its tool. If either is missing, stop and note which one.

## Run it in three steps

Choose **one** way to get the files. Either way, you send **three prompts** in the same chat: Step 1 **A or B**, then the shared Steps 2 and 3. Wait for each step to finish.

### Option A: the assistant downloads the files (recommended)

Go straight to [Step 1](#step-1-set-up-and-confirm-the-environment) and paste **A**. The guide link is in the prompt. Chat asks before downloading the four input files and the 13 permitted PDFs.

### Option B: download the files yourself

1. **Save the guide.** Under [Supporting files](#supporting-files), right-click **Download the guide**, choose **Save link as**, and save the Markdown file in your project folder.
2. **Save the four inputs.** Create a `files` folder beside the guide. Save each **Download** link in the [supporting-files table](#supporting-files) there, using the filename shown. Get the guide and inputs from the same revision.
3. **Save the papers.** Create an empty `cms-papers` folder beside `files`. Open the [paper table](Validated-Scenario-CMS-Moisturizer-Formulation.md#reference-papers). For each edition you may index, right-click its PDF link, choose **Save link as**, and use the filename shown, not the browser’s suggested name.
4. **Check the folder.** You need exactly 13 readable PDFs: **01–03, 05–10 and 12–15**. Keep the guide, CSV and JSON files out of `cms-papers`. If you lack a paper or indexing permission, stop here.
5. **Attach the guide.** In the same chat, use the attachment button to select the saved guide. Make the four inputs available to that session. In Services, use your authorized project storage for files the session cannot read locally.
6. Go to [Step 1](#step-1-set-up-and-confirm-the-environment) and paste **B**. Chat checks your copies; it does not download replacements.

### Step 1: Set up and confirm the environment

**Before you paste A or B: want fewer Allow prompts?** In the desktop chat input, open **Default Approvals → Bypass Approvals** and confirm once, if your policy allows it. This covers **all tools in this chat**, including terminal commands and file edits. Use it only in a project you trust; switch back to **Default Approvals** at any time.

For just one tool, leave the default on and choose **Allow Once ▾ → Allow in this Session** on that tool’s card, if offered. Either way, you still confirm that all 13 papers indexed and separately approve the Step 2 model fit.

**A. The assistant downloads the files:**

```text
Set up this moisturizer scenario using the guide:
https://github.com/faranm-stack/discovery/blob/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/Validated-Scenario-CMS-Moisturizer-Formulation.md
1. Explain the experiment. Check Scientific Reasoning, both model selections and bo-doe with its tool.
2. Ask me once to confirm my indexing rights and approve downloading the four inputs and 13 PDFs.
	Wait for my answer. On desktop, save the PDFs in cms-papers directly inside the project I opened,
	not inside a session folder if the project folder is writable. Reuse an existing verified set;
	don’t overwrite files. Check filenames, sizes and SHA-256 against
	the guide and paper list. If anything is missing or mismatched, stop.
3. End your turn with a normal chat reply headed “Your turn: create the Bookshelf”. Show the folder
	I should select: print the verified full local path on its own line so I can copy it. If only a
	remote path is visible, say so and ask where my local PDFs are. Don’t guess a path. In that reply,
	list the numbered form steps and exact field values, then ask: “Does the new Bookshelf show
	Successful for all 13 papers?” Wait for my typed reply. Don’t use a question tool, a collapsed
	detail or just a link for this handoff. Make no more tool calls until I reply.
4. Only then ask the shelf the guide’s test question. Show its answer, source and supporting
	passage. Say Ready or Blocked and wait. Don’t fit a model yet.
```

**B. You downloaded the files yourself** (guide attached; [Option B instructions](#option-b-download-the-files-yourself)):

```text
Set up this moisturizer scenario from the attached guide. Use my four inputs in files
and the 13 PDFs in cms-papers. Don’t download anything.
1. Explain the experiment. Check Scientific Reasoning, both model selections and bo-doe with its tool.
2. Confirm I may upload and index all 13 papers. Check filenames, sizes and SHA-256
	against the guide and paper list. If anything is missing or mismatched, name it and stop.
3. End your turn with a normal chat reply headed “Your turn: create the Bookshelf”. Show the folder
	I should select: print the verified full local path on its own line so I can copy it. If only a
	remote path is visible, say so and ask where my local PDFs are. Don’t guess a path. In that reply,
	list the numbered form steps and exact field values, then ask: “Does the new Bookshelf show
	Successful for all 13 papers?” Wait for my typed reply. Don’t use a question tool, a collapsed
	detail or just a link for this handoff. Make no more tool calls until I reply.
4. Only then ask the shelf the guide’s test question. Show its answer, source and supporting
	passage. Say Ready or Blocked and wait. Don’t fit a model yet.
```

**While Step 1 runs:**

- **A:** Approve the listed downloads together. **B:** If chat cannot read a saved file, make it available rather than downloading it again.
- **Both:** After the file checks, look for **Folder to select** in chat. This is the folder containing the 13 PDFs on the computer you’ll upload from. If chat can see only remote storage, use your checked local copies or follow [Option B](#option-b-download-the-files-yourself).

#### Your turn: create the Bookshelf

Chat should print these steps in an ordinary reply and stop. **If you see only a question or a collapsed row, use this list directly.** You do not need to open the chevron or restart Step 1.

**Switch between the form and these instructions:** Keep both tabs open. To read the next step, click your setup chat tab at the top, or select the same chat under **Sessions** on the left (for example, **CMS moisturizer formulation setup**). Click the **AI capabilities** tab again to continue filling in the form. You can switch back and forth without starting a new session.

1. Open **AI capabilities → Bookshelves → New bookshelf**. In Services, use the Bookshelf controls in the same project. If asked to **Use Copilot answers**, proceed only if processing the papers is permitted.
2. On **1. Details**, fill in these fields, then click **Next**:
	- **Name:** `cms-skincare-13`. If taken, choose a new name; do not overwrite an existing shelf.
	- **Description:** `13 skincare publications for planning the next five moisturizer experiments.`
	- **Answer generation:** select **GPT-6.1-sol** or its newer or equivalent model. Leave **Embedding model** at the project default. Record both selections.
	- **Instructions for use** (if shown): `Answer from these skincare papers only. Name the paper supporting each ingredient claim and say when evidence is missing.`
3. On **2. Files**, click **Upload → Folder**.
	- **Browse:** Open **Downloads → the project folder you opened in Step 1 → cms-papers**. If your project is elsewhere, start there instead. Select **cms-papers**, not its parent or an individual PDF.
	- **Shortcut on Windows:** Copy the full **Folder to select** path from chat. In the folder picker, press **Ctrl+L**, paste the path, press **Enter**, then click **Select Folder**. Use this shortcut if your papers are under `sessions`; the long name is a session ID, and you don’t need to type it.
	- Back in Discovery, expand the file list. Continue with **Next** only when you see exactly the 13 expected PDFs and no other files.
4. On **3. Review + create**, check the name, model and count, then click **Create**. Record when **Indexing** starts and when **Successful** appears. Don’t query the shelf while it indexes.
5. Return to the **same chat**. Answer **“Does the new Bookshelf show Successful for all 13 papers?”** in one message:
	- **Yes, it shows Successful** — only if all 13 succeeded. Use: `Yes — shelf: …; answer model: …; embedding model: …; indexing: …`. Give the actual start/end or elapsed time and what it measures. If a value wasn't shown or recorded, say so; don't guess.
	- **Not yet — show me the steps** — chat prints the list again and waits.
	- **It shows Failed** — give the error and any elapsed time. Chat stops before the test question.

**Done when:** Chat shows a real answer from your shelf, cites **Milani and Sparavigna (paper 02)** with a supporting passage, and says **Ready**. A green status alone is not enough. No model has been fitted yet.

### Step 2: Run the experiment

1. In Services, select the observations CSV from project storage as an input to **bo-doe**. It does not belong in the Bookshelf.
2. Paste the prompt. Review the proposed approach and approve the fit only when you want to start.

**A or B (same prompt either way):**

```text
Use the formulation brief and observations 1.1–1.5. Explain the main trade-off and ask before starting.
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
| `paper-sources.json` | 8825 | `782e294479fa27770d23c7f29dca6830575ecfbf9d1b92c57ff833444b1435bb` | Paper filenames, editions, licenses and checksums | [Download](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/paper-sources.json) |

## Status and next steps

- **Inputs checked:** All 13 papers have recorded editions and checksums. The PDFs are linked, not redistributed.
- **End-to-end test pending:** No complete 15/15 run or indexing time has been recorded for this 13-paper set.
