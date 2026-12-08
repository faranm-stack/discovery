# Validated Scenario — CMS: Which five moisturizer formulations should we test next?

**Test copy on this fork; no passing customer run is claimed.** Start here or in the [scenario README](README.md). This guide contains the [three prompts](#copy-paste-prompts-same-as-the-readme), the [manual Bookshelf form and timing instructions](#create-the-bookshelf-manually), the [14 paper sources](#reference-papers), the five starting observations and the 15 checks. It does not host PDFs or require the original shared demo project.

**How this Validated Scenario runs:** The user has five supplied observations and wants a plan for the next lab batch. Do only the step the user sends. In setup, explain the experiment, obtain permission for downloads, and help the **user** build a Bookshelf manually. In Step 2, obtain permission before the optimizer runs. In Step 3, assess the new artifacts against the 15 checks. Do not start a cold design, simulate lab results, execute later rounds, or use a prewritten literature review instead of the shelf. Reading this guide is not approval for any action.

### Required files

Use the guide and all four inputs from **one revision of this branch**. The links below open the repository files. Use the raw download to preserve exact bytes. If you already have the files, attach the guide, supply the inputs from the same revision and send the same Step 1 prompt. A missing or mismatched input is a setup blocker, not permission to improvise it.

| Input | Bytes | SHA-256 | Why it is needed |
|---|---:|---|---|
| [Fixed round-two input](files/round-2-input.md) | 4747 | `0e458dcbc53b0260bf7abafcc5792b3b38521810d1fd0582be59ef66cf734b87` | Andre's problem statement, original observations, targets and requested deliverables. |
| [Round-one observations](files/round-1-observations.csv) | 585 | `bc89894b2ee21d6320773c6dcd738549557b0d556bda9b5cc24c096ebfb65081` | The same five rows in machine-readable form; no thousands separators. |
| [Batch-two JSON schema](files/batch-2.schema.json) | 1560 | `a334716074b9bae83e26bea49fb6fdbde3d6b23a1892426a4b7b85ada8a0f6cc` | Validate the lab handoff: batch number, count, factor names, types, bounds and rationale. |
| [Paper-source register](files/paper-sources.json) | 9694 | `6e0c9d1dd9f7f13b8099ecf4afcdcc80ff7fb1ab5146c33d1a3184ad59bf51e9` | Original publication identifiers, license records and edition-specific download links, sizes and hashes. |

The **14 papers** are additional inputs, not repository attachments. See [Reference papers](#reference-papers). Thirteen pinned public PDFs total 25,294,909 bytes; that is **not** the size of the full corpus or its index. For paper 11 the publication is known but a permitted, pinned customer input is not yet established. Do not start the run with only 13 papers.

**Raw downloads on the test branch:** [guide](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/Validated-Scenario-CMS-Moisturizer-Formulation.md) · [fixed prompt](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/round-2-input.md) · [CSV](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/round-1-observations.csv) · [schema](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/batch-2.schema.json) · [paper register](https://raw.githubusercontent.com/faranm-stack/discovery/refs/heads/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/files/paper-sources.json). Record the fork commit you use. For an immutable download, replace `refs/heads/docs/cms-moisturizer-warm-start` in every raw link with that same commit SHA.

## Copy-paste prompts (same as the README)

Paste one box per step in the same chat and wait for the result. These are the only three prompts you need, whether the assistant downloads the inputs or you supply them. Answer the setup and execution questions as they appear; their presence here is not approval. The scientific brief in section 6 is an input for the assistant, not a fourth prompt.

### Step 1: Set up and confirm the environment

```text
Set up this moisturizer scenario: https://github.com/faranm-stack/discovery/blob/docs/cms-moisturizer-warm-start/validated-scenarios/cms/moisturizer-formulation/Validated-Scenario-CMS-Moisturizer-Formulation.md
Use the attached guide and files if I supplied them. Explain how we'll use the five observations. Check Scientific Reasoning, both models and bo-doe. Ask before downloading anything, then verify the inputs. Show the numbered Bookshelf form steps in chat; I'll create and time it myself. Wait for me to confirm indexing is finished, then ask the shelf a test question and show its source. Tell me Ready or Blocked and why. Don't fit a model yet.
```

When chat pauses, follow [Create the Bookshelf manually](#create-the-bookshelf-manually). Return to chat after indexing. Send Step 2 **only** when the assistant reports **Ready**.

### Step 2: Run the experiment

```text
Use the guide's fixed brief and the five supplied observations, 1.1 to 1.5. Explain the main trade-off and ask before starting. After I approve, query my skincare Bookshelf and use bo-doe to fit the six outcomes and propose five formulations for batch 2. Save and link batch-2.json, recommendation.md and a self-contained interactive report.html. Label predictions and uncertainty. Stop there; don't simulate measurements or start another round.
```

### Step 3: Verify your results against the validated reference

```text
Check this run against all 15 criteria in section 6. Show a table with the result and evidence for each check. Open the three outputs, check the five formulations and their water balance, link the files, and give me a one-sentence verdict. Mark missing evidence as not verified; if nothing ran, say NOT RUN. Don't rerun anything.
```

## 1. Recipe identity — required

| Field | Value |
|---|---|
| Scientific question | Given five observations of a light, pumpable lotion, which five formulations should the lab test next, and why? |
| Audience / scope | Chemistry and Materials Science (CMS); formulation scientists and experimental planners. One transition from round 1 to round 2. |
| Reused / recomputed | Reuse the fixed observations and the specified publications. Build and query a fresh shelf; fit the models and select a fresh batch. Do not regenerate the observations. Proposed values may vary; reproduce the checks, not a particular optimum. |
| Owner / route | Andre Assis; reference workflow on Discovery Services; working profile `cms-moisturizer-round-2`. The desktop walkthrough below is for a manual trial. Record the route actually used; neither the new package nor a local optimizer run has a recorded 15/15 result. |

## 2. Configuration matrix

| Component | Configuration and evidence |
|---|---|
| Reasoning and models | Enable **Scientific Reasoning**. Andre specifies **GPT-6.1-sol** for both the base model and Bookshelf answer generation. Record the actual selection for each. If a newer or equivalent model is used, label it a different profile; do not describe it as the tested reference. Provider revision, sampling settings and seed: not established. |
| Agents and tool | A reasoning session with access to the skincare Bookshelf and [bo-doe](https://github.com/microsoft/discovery/tree/1ca7240225adf87328cebe47db1dd271503408f4/agents/bo-doe) (catalog metadata 1.0.0). Its bound `bodoe` tool does the numerical work. A separate [bookshelf-researcher](https://github.com/microsoft/discovery/tree/1ca7240225adf87328cebe47db1dd271503408f4/agents/bookshelf-researcher) can perform the literature task if available; a recorded shelf query and answer are required either way. No simulator or additional runner skill is required by this recipe. |
| Sequence | Manual indexing → check retrieval → ask the shelf for formulation evidence → give the evidence and five observations to bo-doe → fit, select five, report → verify. No particular number of child tasks is a pass criterion. |
| Fixed training input | Eight ingredient percentages by mass plus pH; six response columns. TEWL means transepidermal water loss. The TEWL values are **positive percent reductions**, not absolute readings. IDs 1.1–1.5 are synthetic observations from the owner; do not represent them as new human-subject measurements. |
| Access / infrastructure | Use an existing authorized project, shelf capability, matching models and a functioning bo-doe tool binding. A catalog manifest is not a deployed agent. No cloud provisioning, resource resizing, alternate solver or hidden fallback is part of the three prompts. |

### Reference papers

Original publications are linked below; abbreviated labels are for navigation only. [The register](files/paper-sources.json) gives full titles, original filenames, PMIDs, PMCIDs, NLM license codes and direct public-edition PDFs where verified. The historical source set intentionally has **no item 04**. Retain attribution. Read access is not permission to upload papers to a service, share an index, or reuse materials commercially. Check the applicable terms for the intended use before ingestion, especially NC/ND/SA restrictions. Do not replace titles, use protection notices as documents, or re-host PDFs in Git.

| Source ID | Publication | Original identifier | File for manual setup (if permitted) |
|---|---|---|---|
| 01 | Bravo et al. — Topical hyaluronic acid and skin aging | [10.1111/dth.15903](https://doi.org/10.1111/dth.15903) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10078143.1/PMC10078143.1.pdf) |
| 02 | Milani & Sparavigna — 24-hour hydration and barrier effects of HA, glycerin and Centella | [10.2147/CCID.S144180](https://doi.org/10.2147/CCID.S144180) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC5560567.1/PMC5560567.1.pdf) |
| 03 | Spada et al. — Cream formulated to mimic natural moisturizing systems | [10.2147/CCID.S177697](https://doi.org/10.2147/CCID.S177697) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC6197824.1/PMC6197824.1.pdf) |
| 05 | Nisbet et al. — Biomimetic lamellar cream | [10.1111/ics.12499](https://doi.org/10.1111/ics.12499) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC6849859.1/PMC6849859.1.pdf) |
| 06 | Sjöberg et al. — Niacinamide, stratum corneum hydration and structure | [10.1038/s41598-025-88899-0](https://doi.org/10.1038/s41598-025-88899-0) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11811021.1/PMC11811021.1.pdf) |
| 07 | Sohn & Choi — Niacinamide formulation and artificial membrane permeability | [10.1016/j.jsps.2023.05.018](https://doi.org/10.1016/j.jsps.2023.05.018) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10239687.1/PMC10239687.1.pdf) |
| 08 | Morgado-Carrasco et al. — 28-day split-leg xerosis trial | [10.1111/jocd.70898](https://doi.org/10.1111/jocd.70898) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC13158435.1/PMC13158435.1.pdf) |
| 09 | Ratz-Łyko et al. — Cosmetic formulations containing Centella extract | [10.4103/0250-474x.180247](https://doi.org/10.4103/0250-474x.180247) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC4852572.1/PMC4852572.1.pdf) |
| 10 | Witkowska et al. — Topical Centella in wound healing | [10.3390/pharmaceutics16101252](https://doi.org/10.3390/pharmaceutics16101252) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11510310.1/PMC11510310.1.pdf) |
| 11 | Al-Niaimi & Chiang — Topical Vitamin C and the Skin | [PubMed 29104718](https://pubmed.ncbi.nlm.nih.gov/29104718/) · [publisher](https://jcadonline.com/topical-vitamin-c-and-the-skin-mechanisms-of-action-and-clinical-applications/). No DOI listed. | No pinned public PDF. Supply your own permitted, readable edition or stop. |
| 12 | Zonari et al. — OS-01 peptide and the skin barrier | [10.1111/jocd.70169](https://doi.org/10.1111/jocd.70169) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11975214.1/PMC11975214.1.pdf) |
| 13 | Ash et al. — Review of topical exosome and peptide therapies | [10.1093/asjof/ojae017](https://doi.org/10.1093/asjof/ojae017) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11023079.1/PMC11023079.1.pdf) |
| 14 | Shi et al. — Bakuchiol and Terminalia chebula for facial photoaging | [10.1002/hsr2.71629](https://doi.org/10.1002/hsr2.71629) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC12715343.1/PMC12715343.1.pdf) |
| 15 | Barna et al. — Peptide–bakuchiol emulsions | [10.3390/ijms24087004](https://doi.org/10.3390/ijms24087004) | [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10138778.1/PMC10138778.1.pdf) |

## 3. System requirements

**Services reference:** an authorized client needs project and model access, file transfer and an HTML-capable browser. The deployed bo-doe tool runs in a CPU container; no desktop container engine is needed. Record the deployed image or digest and the actual pool used. **Desktop trial:** use the manual form below and an available bo-doe tool. If running bo-doe locally, a working container engine (Podman or Docker) and tool setup are separate prerequisites. A shelf created in one project or surface is not assumed to be available in another. No client OS, architecture, RAM, storage minimum, embedding settings or local runtime has been qualified for this package.

## 4. Prerequisites

- Use a project with an authorized Bookshelf, enabled Scientific Reasoning, the two model selections and an invocable `bo-doe` agent with its tool bound. If a capability is absent, request it from the project operator; do not install or provision silently.
- Assemble the four [required files](#required-files) and confirm access **and intended-use rights** for all 14 publications. Do not use the [older archive inventory](files/corpus.manifest.json) as a public PDF download list. Its hashes are for different bytes.
- No internal shelf URL, SharePoint access, paid paper collection, simulated-lab agent or simulator script should be needed by a public customer. If no permitted source exists for a required paper, report **blocked** rather than silently testing a different corpus. A separately agreed replacement set needs its own validation.

## 5. Setup — one reproducible reference path

1. **Open a project and chat.** In the desktop app: **Projects → New project** → choose an empty folder (for example `Validated-Scenario-CMS-Moisturizer`) → **Open local project → New session**. In Services, start a fresh session in your authorized test project instead. Select **GPT-6.1-sol** as the base model, enable **Scientific Reasoning**, and check that `bo-doe` and the Bookshelf query tool are available there. Record the actual models, tool and route. Don't provision a project or run a fit to check readiness.
2. **Check the four inputs.** Use the [Required files](#required-files) table. Make the CSV available to the optimizer; for Services, upload it to your project storage and select it as an input so bo-doe can read it under `/input`. The CSV contains exactly IDs 1.1–1.5. Keep it **out** of the Bookshelf; the shelf is for papers only.
3. **Prepare one folder of papers.** Use `cms-papers` in your project. After consent, download the permitted editions from the [paper register](files/paper-sources.json), using each `sourceName`; compare the byte count and hash to **that edition's** values. If you supply a different authorized edition, record its source, permission, size and hash separately. Paper 11 has no pinned public download. If you cannot supply a permitted, readable copy, **stop before uploading**. Check all 14 for actual article text, not an HTML page, an empty scan, or a protection notice. Do not remove protections or substitute a paper with a similar title.

### Create the Bookshelf manually

**You do this part, not chat.** The assistant should show these steps in its visible reply and wait. The following labels are for the Discovery desktop form. If using the Services interface, use the equivalent controls in the authorized project to select the same papers and answer model, then record its actual indexing result. Do not assume the desktop shelf is synchronized to Services.

1. Open **AI capabilities → Bookshelves → New bookshelf**. If prompted to **Use Copilot answers**, proceed only if sending these documents for processing is permitted for your account and intended use.
2. On **1. Details**, use a new name, such as **`cms-skincare`**. If that name is already in use, choose a new one and tell chat the exact name; do not overwrite or delete the existing shelf. **Description:** `14 skincare publications for planning the next five moisturizer experiments.` **Answer generation:** select **GPT-6.1-sol** and record it; if using a newer or equivalent model, record the change. Leave **Embedding model** at the project default and record what is shown. If **Instructions for use** appears, enter: `Answer from these skincare papers only. Name the paper supporting each ingredient claim and say when evidence is missing.` Click **Next**.
3. On **2. Files**, choose **Upload → Folder**, select **`cms-papers`**, and expand the list. Check the 14 article PDFs (01–03 and 05–15), not CSVs, reports, duplicates or web pages. Click **Next**.
4. On **3. Review + create**, review the name, model and files, then select **Create**. Record when **Indexing** begins and when **Successful** appears; if available, retain the service's indexing timestamps and processed/failed counts. Time the download and any enrichment separately. If all you see is time from clicking Create, label it as such; don't invent a more precise index-only duration. Don't query the shelf while it's indexing.
5. Return to the **same chat**. Confirm the shelf name, successful status, file count and elapsed time. If it shows **Failed**, keep the error and failed attempt timing; only retry once you've addressed the cause. Reusing a shelf or recording no timestamps does not prove a new under-20-minute pass.

**Ready check (assistant):** In this same session, ask the **named shelf**: “Which paper studied a moisturizing fluid containing hyaluronic acid, glycerin and Centella together?” Show the non-empty answer, the named source (Milani and Sparavigna, paper 02) and a supporting passage. A green index or a filename alone isn't proof of retrieval. If Scientific Reasoning, the shelf or bo-doe isn't available, report **Blocked** and the specific missing capability. Otherwise report **Ready** and wait for Step 2. No research batch has run yet.

## 6. Fixed prompt + matching output

The Step 2 prompt tells the assistant to read the **[complete fixed input](files/round-2-input.md)** and [CSV](files/round-1-observations.csv); you do not need to paste the brief or retype the table. This is a light, pumpable, non-sticky daily lotion for normal-to-dry skin. The five rows below are the entire starting dataset. They are **synthetic observations supplied for this exercise**, not real lab or clinical measurements. The emollient blend stays fixed internally. Do not substitute the historical cold-start task.

| ID | Glycerin | Niacinamide | HA | Peptide | Centella | Ceramide | Emollient | Carbomer | pH | Hydration ↑ % | TEWL reduction % | Viscosity (cP) | Tack | Stability | USD/kg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.1 | 0 | 5 | 0 | 0.50 | 2.50 | 0.15 | 5 | 0.25 | 4.80 | 30.0 | 30.4 | 890 | 1.4 | 85.3 | 4.76 |
| 1.2 | 0 | 5 | 0.50 | 0.50 | 2.50 | 0.15 | 20 | 0.75 | 5.50 | 42.6 | 31.8 | 31,524 | 3.5 | 96.6 | 6.65 |
| 1.3 | 5 | 5 | 0.10 | 0.50 | 2.50 | 0.15 | 12.50 | 0.50 | 5.50 | 44.4 | 34.9 | 7,122 | 3.0 | 99.2 | 5.60 |
| 1.4 | 10 | 5 | 0 | 0.50 | 2.50 | 0.15 | 20 | 0.25 | 6.20 | 47.7 | 32.1 | 3,278 | 8.6 | 70.4 | 6.10 |
| 1.5 | 10 | 5 | 0.50 | 0.50 | 2.50 | 0.15 | 5 | 0.75 | 5.50 | 46.2 | 29.2 | 18,866 | 10.0 | 100.0 | 5.75 |

The first eight factor columns are percentages by mass; HA means hyaluronic acid. The input ranges, in column order, are $0$–$10$, $0$–$10$, $0$–$0.5$, $0$–$1$, $0$–$5$, $0$–$0.3$, $0$–$20$ and $0$–$1$ percent. The ninth factor is pH, $4$–$7$, not a percentage. With approval, pass the shelf evidence and these five observations to **bo-doe**. Fit a surrogate for each of the six readings. Use a selection rule that considers all six targets jointly and balances learning with exploiting promising regions. Explain the method and hardest trade-off **before** presenting the batch. Record objective directions, the two-sided viscosity target, uncertainty per output, model settings/seed if available, training IDs, and the actual tool result. A hand-written list or an optimizer name in the narrative is not proof of a fit.

The target profile is day-28 hydration increase $\ge 40\%$, day-28 TEWL reduction $\ge 25\%$, viscosity $3{,}000$–$10{,}000\,\mathrm{cP}$, tack $\le 3.5$ on the $1$–$10$ scale, accelerated stability score $\ge 90$ on the $0$–$100$ scale, and raw-material cost $\le 4.60$ US dollars per kg. These are simultaneous **design targets**, not required measured outcomes of a batch that has not been tested. For context, observation 1.3 meets the first five but costs 5.60 US dollars per kg; **none** of the five meets the cost ceiling. Niacinamide, peptide, Centella and ceramide never vary in these five rows. Do not attribute independent effects to those ingredients from this dataset; mark literature-based assumptions, model predictions and uncertainties separately.

**Stop at the next batch.** Four additional rounds (20 new experiments) are the program budget; this run allocates only the **first five**. Return links to all three artifacts from this run:

| Output | What the reviewer opens |
|---|---|
| `batch-2.json` | Strict JSON: `batch` is 2; `experiments` contains five formulations. Use the nine numeric fields and one-sentence `why` in the [schema](files/batch-2.schema.json). Check unique factor vectors even if rationales differ. No placeholders, NaNs, predictions presented as readings, or invented costs for lab work. |
| `recommendation.md` | A manuscript-style report: executive summary, methods, cited evidence or labeled judgment, predictions and uncertainty for the six outcomes for each proposed formulation, trade-offs, what each proposal learns and visuals. Keep observed and predicted values clearly labeled. |
| `report.html` | A self-contained, interactive report telling the same story. Open it offline and exercise a real control (e.g. select a formulation to see its predicted outcomes); no CDN, remote plot, or missing sidecar required. |

**Matching output is criteria-based.** There is no supplied golden batch or verified new-run report. For verification, show one row per criterion with the observation or artifact supporting it. A measured failure is **FAIL**. Mark missing evidence as **not verified**, a run that did not start as **NOT RUN**; neither counts as PASS. The overall target is **15 PASS, zero failures, no missing evidence**.

| # | Owner's acceptance check | Evidence needed from this run |
|---:|---|---|
| 1 | Bookshelf successfully indexed | Successful status, expected 14 works processed, none failed; readable paper text. |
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

Setup/download, a cold model fit and recommendation, report generation and verification have not been timed for this package. Record them separately in a customer-path run. The **historical** Services index recorded 14 processed, zero failed, with 5 min 9 s from indexing start to finish (7 min 58 s including enrichment). That historical measurement is not a pass for this package or a performance guarantee. Do not include 28 days of lab time: no new lab round occurs here.

## 8. Troubleshooting, cleanup and extensions

- **Source mismatch, unavailable paper or unclear indexing terms:** stop, name the affected ID, and obtain an authorized readable original. Do not paste a previously generated review into the shelf, drop a paper, or substitute one with a similar title.
- **Green index but empty or irrelevant answers:** check extracted text and retrieval for the named papers; do not mark checks 4/5 as passed from status alone. A prior local import of the historical archive extracted protection notices, not the articles.
- **bo-doe unavailable or fit fails:** retain the sanitized error and input mapping, not fabricated recommendations. Record the run as blocked or failed as applicable. Do not replace bo-doe with intuition or silently rerun with different constraints.
- **File/report unavailable or inconsistent:** retain the original outputs and report that check as failed/not verified. Fix or rerun only with separate authorization. Remove only resources created for this run, with the user's approval; never remove a shared shelf or project.

## 9. Publication checklist

- [x] Warm-start prompt, synthetic observations, output contract and 15 owner criteria documented; three step prompts shared with the README.
- [x] Fourteen source identities verified; 13 DOI/public PDF pins and one PubMed/publisher entry; no paper content, protected downloads or private service links included.
- [ ] Confirm legal access and indexing terms for the intended external customer profile, including a pinned permitted input for paper 11 and applicable NC/ND/SA terms.
- [ ] Andre reviews fidelity to the owner scenario. An independent user runs setup, batch 2 and verification from permitted inputs only, and records the model, timings, evidence and all three outputs.
- [ ] Mark publicly runnable only when published links work and the customer-path result is 15/15 with no missing evidence.