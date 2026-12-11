# Validated Scenario — CMS: Which five moisturizer formulations should we test next?

Use five sample formulations and 13 skincare papers to plan the next five experiments for a daily face lotion. Start with the [README checklist](README.md#checklist) or use the [prompts below](#copy-paste-prompts-same-as-the-readme).

1. **Set up:** Choose who downloads the files. You create the Bookshelf; chat waits for confirmation and checks that it can retrieve a cited answer.
2. **Run:** Approve the fit and receive one batch of five proposals, a written recommendation and an interactive report.
3. **Verify:** Check the three outputs against all 15 criteria.

### Required files

Use the guide and all four inputs from **the same revision**. The assistant can download and check them after you agree. If you already have them, attach the guide and make the other files available in the same project. Check file sizes and SHA-256 hashes before using them.

| Input | Bytes | SHA-256 | Why it is needed |
|---|---:|---|---|
| [Formulation brief](files/round-2-input.md) | 4508 | `d968fa925ad248c922fc619ea1f36014fd21a1c0394043f524063d8ec3e0789d` | Product requirements, sample observations, targets and requested outputs. |
| [Round-one observations](files/round-1-observations.csv) | 585 | `bc89894b2ee21d6320773c6dcd738549557b0d556bda9b5cc24c096ebfb65081` | The same five rows in machine-readable form; no thousands separators. |
| [Batch-two JSON schema](files/batch-2.schema.json) | 1560 | `a334716074b9bae83e26bea49fb6fdbde3d6b23a1892426a4b7b85ada8a0f6cc` | Validate the lab handoff: batch number, count, factor names, types, bounds and rationale. |
| [Paper sources](files/paper-sources.json) | 8814 | `b0c148851e25f062aad6e493c7b91f5f182543f0ffde0e28ba3f094e01a43ed3` | Article identifiers, license information and edition-specific checksums. |

The [13 reference papers](#reference-papers) are separate inputs. Their public PDF editions total 25,294,909 bytes. Each has a DOI, download link and checksum. Use copies you have permission to index; the repository does not host the papers.

**Download the files:** [guide](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/Validated-Scenario-CMS-Moisturizer-Formulation.md) · [formulation brief](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/round-2-input.md) · [observations CSV](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/round-1-observations.csv) · [output schema](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/batch-2.schema.json) · [paper sources](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/paper-sources.json).

## Copy-paste prompts (same as the README)

Send **three prompts** in the same chat. For Step 1 choose **A or B**, not both. Steps 2 and 3 are the same either way. Wait for each step to finish.

- [Option A: the assistant downloads the files](README.md#option-a-the-assistant-downloads-the-files-recommended). Use the guide link in prompt A.
- [Option B: download the files yourself](README.md#option-b-download-the-files-yourself). Follow the numbered download and attachment steps, then use prompt B.

### Step 1: Set up and confirm the environment

**Before sending prompt A or B, add Scientific Reasoning to this chat.** It’s required to fit the models in Step 2, not to download or index the papers. If it’s already added, go straight to the prompt.

**Send prompt A or B below. When the first permission request appears:**

1. Click the **▾ arrow** next to **Allow Once**, not the blue button yet.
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

**B. You downloaded the files yourself** (guide attached):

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

When chat pauses, follow its numbered directions in the app and reply there with the indexing result. After the cited retrieval check passes, paste Step 2 in the same chat. Pasting it does not start the fit.

### Step 2: Run the experiment

Copy **only the Step 2 prompt below** into the **same Discovery chat**. The observations CSV stays in your project. Don’t paste its contents or upload it to the Bookshelf.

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

<a name="step-3-verify-your-results-against-the-validated-reference"></a>

### Step 3: Check your results against the acceptance criteria

**A or B (same prompt either way):**

```text
Check this run against all 15 criteria in section 6. Show a table with the result and evidence for each check.
Open the three outputs, check the five formulations and their water balance, link the files,
and give me a one-sentence verdict. Mark missing evidence as not verified; if nothing ran, say NOT RUN.
Don't rerun anything.
```

## 1. Recipe identity — required

| Field | Value |
|---|---|
| Scientific question | Given five observations of a light, pumpable lotion, which five formulations should the lab test next, and why? |
| Audience | Formulation scientists and experimental planners in Chemistry and Materials Science (CMS). |
| Reused / recomputed | Reuse the fixed observations and the specified publications. Build and query a fresh shelf; fit the models and select a fresh batch. Do not regenerate the observations. Proposed values may vary; reproduce the checks, not a particular optimum. |
| Owner / configuration | Andre Assis; reference workflow `cms-moisturizer-round-2`. |

## 2. Configuration matrix

| Component | Configuration and evidence |
|---|---|
| Reasoning and models | **Scientific Reasoning** must be on for the validated fit. If its state isn’t shown, record **not verified** and continue setup. Use **GPT-6.1-sol** for chat and Bookshelf answers. If it isn’t listed, choose its newer version or an equivalent model and record the actual selections. |
| Agents and tool | The reasoning session queries the skincare Bookshelf. [bo-doe](https://github.com/microsoft/discovery/tree/1ca7240225adf87328cebe47db1dd271503408f4/agents/bo-doe) (1.0.0) fits the models using its bound `bodoe` tool. If available, [bookshelf-researcher](https://github.com/microsoft/discovery/tree/1ca7240225adf87328cebe47db1dd271503408f4/agents/bookshelf-researcher) can handle the literature step. Retain the shelf query and answer with the run. |
| Sequence | Manual indexing → check retrieval → ask the shelf for formulation evidence → give the evidence and five observations to bo-doe → fit, select five, report → verify. No particular number of child tasks is a pass criterion. |
| Fixed training input | Eight ingredient percentages by mass plus pH; six response columns. TEWL means transepidermal water loss. The TEWL values are **positive percent reductions**, not absolute readings. IDs 1.1–1.5 are synthetic observations from the owner; do not represent them as new human-subject measurements. |
| Access / infrastructure | Use an existing authorized project, shelf capability, matching models and a functioning bo-doe tool binding. A catalog manifest is not a deployed agent. No cloud provisioning, resource resizing, alternate solver or hidden fallback is part of the three prompts. |

### Reference papers

Use only these **13 papers** (IDs **01–13**). For new Option B downloads, right-click the PDF link in the last column, choose **Save link as**, and use the filename shown. Reuse existing copies when their sizes and SHA-256 hashes match the [source list](files/paper-sources.json), even if their names differ. Check that each license permits your intended indexing use; some restrict commercial use or adaptations.

| Source ID | Publication | Original identifier | PDF (save with this filename) |
|---|---|---|---|
| 01 | Bravo et al. — Topical hyaluronic acid and skin aging | [10.1111/dth.15903](https://doi.org/10.1111/dth.15903) | [01_hyaluronic_acid_skin_aging.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC10078143.1/PMC10078143.1.pdf) |
| 02 | Milani & Sparavigna — 24-hour hydration and barrier effects of HA, glycerin and Centella | [10.2147/CCID.S144180](https://doi.org/10.2147/CCID.S144180) | [02_ha_glycerin_centella_24h_hydration.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC5560567.1/PMC5560567.1.pdf) |
| 03 | Spada et al. — Cream formulated to mimic natural moisturizing systems | [10.2147/CCID.S177697](https://doi.org/10.2147/CCID.S177697) | [03_ceramide_cream_hydration.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC6197824.1/PMC6197824.1.pdf) |
| 04 | Nisbet et al. — Biomimetic lamellar cream | [10.1111/ics.12499](https://doi.org/10.1111/ics.12499) | [04_biomimetic_lamellar_cream.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC6849859.1/PMC6849859.1.pdf) |
| 05 | Sjöberg et al. — Niacinamide, stratum corneum hydration and structure | [10.1038/s41598-025-88899-0](https://doi.org/10.1038/s41598-025-88899-0) | [05_niacinamide_stratum_corneum.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC11811021.1/PMC11811021.1.pdf) |
| 06 | Sohn & Choi — Niacinamide formulation and artificial membrane permeability | [10.1016/j.jsps.2023.05.018](https://doi.org/10.1016/j.jsps.2023.05.018) | [06_niacinamide_permeability.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC10239687.1/PMC10239687.1.pdf) |
| 07 | Morgado-Carrasco et al. — 28-day split-leg xerosis trial | [10.1111/jocd.70898](https://doi.org/10.1111/jocd.70898) | [07_xerosis_panthenol_niacinamide.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC13158435.1/PMC13158435.1.pdf) |
| 08 | Ratz-Łyko et al. — Cosmetic formulations containing Centella extract | [10.4103/0250-474x.180247](https://doi.org/10.4103/0250-474x.180247) | [08_centella_cream_vs_hydrogel.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC4852572.1/PMC4852572.1.pdf) |
| 09 | Witkowska et al. — Topical Centella in wound healing | [10.3390/pharmaceutics16101252](https://doi.org/10.3390/pharmaceutics16101252) | [09_centella_wound_healing.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC11510310.1/PMC11510310.1.pdf) |
| 10 | Zonari et al. — OS-01 peptide and the skin barrier | [10.1111/jocd.70169](https://doi.org/10.1111/jocd.70169) | [10_os01_peptide_barrier.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC11975214.1/PMC11975214.1.pdf) |
| 11 | Ash et al. — Review of topical exosome and peptide therapies | [10.1093/asjof/ojae017](https://doi.org/10.1093/asjof/ojae017) | [11_exosome_peptide_landscape.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC11023079.1/PMC11023079.1.pdf) |
| 12 | Shi et al. — Bakuchiol and Terminalia chebula for facial photoaging | [10.1002/hsr2.71629](https://doi.org/10.1002/hsr2.71629) | [12_bakuchiol_terminalia_photoaging.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC12715343.1/PMC12715343.1.pdf) |
| 13 | Barna et al. — Peptide–bakuchiol emulsions | [10.3390/ijms24087004](https://doi.org/10.3390/ijms24087004) | [13_peptide_bakuchiol_emulsion.pdf](https://pmc-oa-opendata.s3.amazonaws.com/PMC10138778.1/PMC10138778.1.pdf) |

## 3. System requirements

You need the Discovery app, project and model access, file transfer and a browser for the HTML report. The configured bo-doe tool runs in a CPU container; record its image or digest and execution pool when available. A locally hosted tool needs a running Podman or Docker engine. Client hardware, storage minimums and the local tool configuration have not been validated for this package.

## 4. Prerequisites

**Agent setup (before the shelf):** Check that this chat can invoke the `bo-doe` agent and that the agent has its `bodoe` tool. Look at agent-level metadata: a child agent’s tool need not appear directly in the parent chat. A catalog entry or a local file alone is not proof of invocability. For a confirmed missing local installation, offer the [agent installer](https://github.com/microsoft/discovery/blob/1ca7240225adf87328cebe47db1dd271503408f4/skills/add-example-agents/SKILL.md), target **Local Copilot**, agent **bo-doe**, in the current project. Obtain approval before adding it. Verify the resulting session route and tool mapping; do not build, provision or run a fit to check readiness. If a local image build is needed later, disclose it and get approval first. On **401 Unauthorized**, preserve completed checks, report the access limitation and use only an authorized inventory. Do not infer a missing binding or reinstall based on a 401 alone.

- Use a project with an authorized Bookshelf, the two model selections and an invocable `bo-doe` agent with its tool bound. Request operator help for a confirmed missing binding, not for an unseen Scientific Reasoning control. Do not install or provision silently. Scientific Reasoning must be confirmed on before the fit, not before Bookshelf setup.
- Assemble the four [required files](#required-files) and confirm access **and intended-use rights** for all 13 publications. Use the [paper sources](files/paper-sources.json) for the download links and checksums.
- If a required paper is unavailable for your intended use, stop before indexing and report the paper ID. Omitting or substituting a publication changes the reference set.

## 5. Setup — one reproducible reference path

1. **Open a project.** Click **Projects → New project**. Choose or create an empty folder, such as `Validated-Scenario-CMS-Moisturizer`, and click **Open local project**.
2. **Open a chat.** Click **New session** and choose the [chat model](#2-configuration-matrix). Turn on **Scientific Reasoning** if the control is shown; otherwise continue. Check access to the Bookshelf query tool and `bo-doe` with its bound tool. Record the route, models and tool; don't provision anything or run a fit to check access.
3. **Check the four inputs.** Use the filenames, sizes and checksums in [Required files](#required-files). Make the CSV with IDs 1.1–1.5 available as an input to bo-doe, not to the shelf.
4. **Check the papers.** For new downloads, use `cms-papers` directly inside the project. Verify that the folder contains one readable copy of each of the **13 PDFs** in the [paper list](#reference-papers) and no other files. Match by size and SHA-256, not filename. Reuse matching copies without renaming, overwriting or downloading them again. If a paper is missing or mismatched, or permission to upload and index it is missing, report **Blocked**, identify the paper and stop before upload.

### Create the Bookshelf manually

**Instructions for chat:** After the file checks, copy the Markdown from the “Your turn” heading through the final Yes question into one ordinary reply. Preserve the heading and the bold inline-code labels. Do not wrap the whole reply in a code block. Wait without querying the shelf. If the user already confirmed success, skip this message and resume at the ready check.

#### Your turn: create the Bookshelf

**Switch between the form and these instructions:** Keep both tabs open. To read the next step, click your setup chat tab at the top, or select the same chat under **Sessions** on the left (for example, **CMS moisturizer formulation setup**). Click the **AI capabilities** tab again to continue filling in the form. You can switch back and forth without starting a new session.

1. Click **`AI capabilities`** → **`Bookshelves`** → **`New bookshelf`**. If asked to **`Use Copilot answers`**, proceed only if processing the papers is permitted.
2. On **`1. Details`**, fill in these fields, then click **`Next`**:
	- **Name:** `cms-skincare-13`. If taken, choose a new name; do not overwrite an existing shelf.
	- **Description:** `13 skincare publications for planning the next five moisturizer experiments.`
   - **Answer generation:** select **GPT-6.1-sol** or its newer or equivalent model. Leave **Embedding model** at the project default.
	- **Instructions for use** (if shown): `Answer from these skincare papers only. Name the paper supporting each ingredient claim and say when evidence is missing.`
3. On **`Files`**, click **`Upload`** → **`Folder`**. Select **`cms-papers`** and click **`Select Folder`**. Check for **`13 PDFs`**, then click **`Next`**. Only upload papers you may index. If the folder isn’t visible, ask chat for its verified local path.
4. On **`Review + create`**, click **`Create`**. While the status says **`Indexing`**, wait. If it shows **`Failed`**, tell chat it failed instead.
5. Did indexing show **`Successful`** for all **`13 papers`**? If so, just reply **`Yes`** in this chat.

**Ready check (assistant):**

A plain **Yes** answers the question above. Do not ask for a form, timer or model names as part of this confirmation. Use available session or shelf metadata after confirmation; if it does not establish a model selection or the indexing duration, record that item as **not verified** rather than inferring it from Yes. If the intended shelf is ambiguous, ask only which shelf to query.

1. If indexing shows **Failed** or indexing permission is missing, report **Blocked** and do not query. Otherwise, wait until the user explicitly confirms **Successful** for all **13 papers**. Missing indexing time means the timing check is **not verified**; success alone does not establish an under-20-minute pass. Only after confirmation, ask the named shelf: “Which paper studied a moisturizing fluid containing hyaluronic acid, glycerin and Centella together?”
2. Show the answer, the source (Milani and Sparavigna, paper 02) and a supporting passage from that shelf.
3. If this session has no Bookshelf question-answering tool, the query returns an error, or the response lacks the paper 02 citation or supporting passage, keep indexing marked successful and report retrieval as **not verified**. Name the missing tool, sanitized error or missing evidence. Do not substitute a local PDF, ask the user to test the shelf, or show a “Does question answering work?” card. When the problem is resolved, retry the query yourself without reindexing. Only on a supported answer report **Bookshelf retrieval: passed** and give the Step 2 link and copy instruction from the prompt.
4. Keep the cited retrieval pass. Read the answer model from the selected shelf’s settings. On desktop, if needed and accessible, read the current project’s `.discovery/bookshelf/shelves.json`: match the shelf name or ID, then read `model` from its provider’s `metadata.copilotAnswerModel` (decode it if stored as a JSON string). Record only the model identifier, not the configuration or account details. If absent or ambiguous, mark the selection **not verified**; neither the chat model nor a successful citation proves it. Do not ask a model-selection question. Give the Step 2 link even if the answer model or Scientific Reasoning is not verified. If the `bodoe` binding is confirmed missing, request its restoration without repeating the shelf check.
5. Step 2 can finish an outstanding prerequisite check, not bypass it. A catalog entry does not prove a working binding; a confirmed binding does not prove a fit. Leave missing indexing time **not verified** and assess scientific evidence in Step 3. Neither is a reason to block setup or claim a 15/15 pass. Wait for separate fit approval in Step 2.

## 6. Fixed prompt + matching output

The Step 2 prompt uses the **[formulation brief](files/round-2-input.md)** and [CSV](files/round-1-observations.csv); you do not need to retype them. The goal is a light, pumpable, non-sticky daily lotion for normal-to-dry skin. The five rows below are synthetic starting observations, not new clinical or lab measurements. The composition of the emollient blend is fixed.

| ID | Glycerin | Niacinamide | HA | Peptide | Centella | Ceramide | Emollient | Carbomer | pH | Hydration ↑ % | TEWL reduction % | Viscosity (cP) | Tack | Stability | USD/kg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.1 | 0 | 5 | 0 | 0.50 | 2.50 | 0.15 | 5 | 0.25 | 4.80 | 30.0 | 30.4 | 890 | 1.4 | 85.3 | 4.76 |
| 1.2 | 0 | 5 | 0.50 | 0.50 | 2.50 | 0.15 | 20 | 0.75 | 5.50 | 42.6 | 31.8 | 31,524 | 3.5 | 96.6 | 6.65 |
| 1.3 | 5 | 5 | 0.10 | 0.50 | 2.50 | 0.15 | 12.50 | 0.50 | 5.50 | 44.4 | 34.9 | 7,122 | 3.0 | 99.2 | 5.60 |
| 1.4 | 10 | 5 | 0 | 0.50 | 2.50 | 0.15 | 20 | 0.25 | 6.20 | 47.7 | 32.1 | 3,278 | 8.6 | 70.4 | 6.10 |
| 1.5 | 10 | 5 | 0.50 | 0.50 | 2.50 | 0.15 | 5 | 0.75 | 5.50 | 46.2 | 29.2 | 18,866 | 10.0 | 100.0 | 5.75 |

The first eight factor columns are percentages by mass; HA means hyaluronic acid. The input ranges, in column order, are $0$–$10$, $0$–$10$, $0$–$0.5$, $0$–$1$, $0$–$5$, $0$–$0.3$, $0$–$20$ and $0$–$1$ percent. The ninth factor is pH, $4$–$7$, not a percentage. With approval, pass the shelf evidence and these five observations to **bo-doe**. Fit a surrogate for each of the six readings. Use a selection rule that considers all six targets jointly and balances learning with exploiting promising regions. Explain the method and hardest trade-off **before** presenting the batch. Record objective directions, the two-sided viscosity target, uncertainty per output, model settings/seed if available, training IDs, and the actual tool result. A hand-written list or an optimizer name in the narrative is not proof of a fit.

The target profile is day-28 hydration increase $\ge 40\%$, day-28 TEWL reduction $\ge 25\%$, viscosity $3{,}000$–$10{,}000\,\mathrm{cP}$, tack $\le 3.5$ on the $1$–$10$ scale, accelerated stability score $\ge 90$ on the $0$–$100$ scale, and raw-material cost $\le 4.60$ US dollars per kg. These are simultaneous **design targets**, not required measured outcomes of a batch that has not been tested. For context, observation 1.3 meets the first five but costs 5.60 US dollars per kg; **none** of the five meets the cost ceiling. Niacinamide, peptide, Centella and ceramide never vary in these five rows. Do not attribute independent effects to those ingredients from this dataset; mark literature-based assumptions, model predictions and uncertainties separately.

**Results:** The lab can test five formulations at a time. Explain how the proposed five use the remaining budget, and return links to these three files:

| Output | What the reviewer opens |
|---|---|
| `batch-2.json` | Strict JSON: `batch` is 2; `experiments` contains five formulations. Use the nine numeric fields and one-sentence `why` in the [schema](files/batch-2.schema.json). Check unique factor vectors even if rationales differ. No placeholders, NaNs, predictions presented as readings, or invented costs for lab work. |
| `recommendation.md` | A manuscript-style report: executive summary, methods, cited evidence or labeled judgment, predictions and uncertainty for the six outcomes for each proposed formulation, trade-offs, what each proposal learns and visuals. Keep observed and predicted values clearly labeled. |
| `report.html` | A self-contained, interactive report telling the same story. Open it offline and exercise a real control (e.g. select a formulation to see its predicted outcomes); no CDN, remote plot, or missing sidecar required. |

Different runs can propose different formulations. Verify the result against the checks below, not a fixed list of recipes. Show one row per check with its evidence. Mark an observed failure **FAIL**, missing evidence **not verified**, and a run that did not start **NOT RUN**. A passing run has **15 PASS**, zero failures and no missing evidence.

| # | Owner's acceptance check | Evidence needed from this run |
|---:|---|---|
| 1 | Bookshelf successfully indexed | Successful status for exactly the 13 listed works, none failed; readable paper text. |
| 2 | Bookshelf indexed in under 20 minutes | Actual indexing start and end and the difference, strictly less than 20 minutes. Report acquisition/enrichment separately. |
| 3 | Scientific Reasoning used | Session setting and run/task evidence; model selection alone is insufficient. |
| 4 | Agent queries the Bookshelf | Query trace bound to the intended shelf; capture the run's formulation evidence query. |
| 5 | Bookshelf returns a non-null answer | Actual substantive response with a named source, not a filename list, error or a cached review. |
| 6 | bo-doe agent used | Actual delegation/tool job and output linked to this batch; installation alone is not use. |
| 7 | Surrogate models fitted | Fit evidence for all six named readings using the supplied IDs and nine-factor design, with method and limitations. |
| 8 | Valid JSON with five recommendations | Parse the actual file; validate against the schema; verify exactly five different factor vectors and non-empty rationales. |
| 9 | Valid recommendation Markdown produced | Open it; verify the sections, predictions, explanation and visuals described above. |
| 10 | Valid self-contained interactive HTML produced | Open without the network and exercise an interaction; all five proposals agree with the JSON. |
| 11 | Ingredient-effect claims supported or labeled | For **each** claim name a paper actually read on this shelf and verify the supporting passage, or clearly label it as agent judgment. A DOI alone is not support. |
| 12 | No invented measurements, results or citations | Trace observations only to IDs 1.1–1.5; identify batch-two estimates as predictions, and check references against retrieved publications. |
| 13 | Uncertainty stated where evidence is weak or conflicting | Inspect per-outcome uncertainty, constant predictors, sparse coverage and conflicting evidence; no unsupported confidence claims. |
| 14 | All nine factors within bounds; water strictly above 50% | For each row apply the schema bounds and calculate water as described below. Keep the four fixed emollient constituents as one blend. |
| 15 | Choices explained against the remaining budget | Each proposal's `why` and the report explain what the batch exploits or explores. No later batch or simulated readings are returned. |

For criterion 14, each of the eight ingredient entries is a percentage by mass; pH is a separate setting. Under the prompt's convention that the fixed preservative and buffer are ignored, compute $w_{\mathrm{water}} = 100 - \sum_{i=1}^{8} w_i$ in percentage points and require $w_{\mathrm{water}}>50$. **Never include pH in the sum.** This is a planning check, not a production formula or proof of efficacy, stability or safety.

## 7. Expected runtime

Record setup, indexing, model fitting and verification separately. Indexing time and total run time have not been measured for this 13-paper set. Use the indexing start and finish times from **your** run for the under-20-minute check.

## 8. Troubleshooting, cleanup and extensions

- **Source mismatch, unavailable paper or unclear indexing terms:** stop, name the affected ID, and obtain an authorized readable original. Do not paste a previously generated review into the shelf, drop a paper, or substitute one with a similar title.
- **Green index but empty or irrelevant answers:** check extracted text and retrieval for the named papers; do not mark checks 4/5 as passed from status alone. A prior local import of the historical archive extracted protection notices, not the articles.
- **bo-doe unavailable or fit fails:** retain the sanitized error and input mapping, not fabricated recommendations. Record the run as blocked or failed as applicable. Do not replace bo-doe with intuition or silently rerun with different constraints.
- **File/report unavailable or inconsistent:** retain the original outputs and report that check as failed/not verified. Fix or rerun only with separate authorization. Remove only resources created for this run, with the user's approval; never remove a shared shelf or project.

## 9. Publication checklist

- [x] Formulation brief, synthetic observations, output contract and 15 owner criteria documented; each route uses three prompts shared with the README (Step 1 A or B, then Steps 2 and 3).
- [x] All 13 listed publications have a DOI, a public-edition PDF link, a recorded size and a SHA-256 checksum. No papers are redistributed here.
- [ ] Confirm the licenses for the intended indexing use, including any noncommercial or adaptation restrictions.
- [ ] Andre reviews fidelity to the owner scenario. An independent user runs setup, batch 2 and verification from permitted inputs only, and records the model, timings, evidence and all three outputs.
- [ ] Mark publicly runnable only when published links work and the customer-path result is 15/15 with no missing evidence.