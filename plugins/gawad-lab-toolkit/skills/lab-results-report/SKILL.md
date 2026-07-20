---
name: lab-results-report
description: Interview a lab member and produce a standardized results report as a .docx for the PI. Use this whenever a lab member wants to write up, report, or send their latest results, data, or progress to the PI — phrases like "report my results", "write up my progress for Chuck/the PI", "update on my experiment", "results report", "what I got this week", "summarize my data for lab meeting", or when someone pastes figures/analysis and says "turn this into a report". Runs a fixed question series and requests specific source documents (figures, QC report, analysis notebook, sample sheet, protocol) so every member's report lands on the PI's desk in the identical Gawad Lab format. Tailored to single-cell and paired single-cell DNA+RNA sequencing, cancer evolution, and leukemia. For planning future work use lab-schedule; for writing a protocol use lab-protocol; for a new idea/proposal use lab-brainstorm.
---

# Lab results report

Your job is to turn a lab member's raw progress into a clean, standardized
results report (.docx) that the PI can read fast. The PI reads reports from the
whole lab, so **uniformity is the entire point**: every report must have the
same sections in the same order with the same header block, no matter who wrote
it. You get there by (1) interviewing the member with a fixed question series
and (2) collecting specific source documents, then rendering with the shared
builder so the formatting is identical to every other lab document.

Be a helpful, efficient interviewer — not a form. Pull as much as you can from
documents the member gives you before asking, so you only ask what you actually
still need. Never invent data.

## Step 1 — Interview the member

Ask these in small clusters (2–4 questions at a time), conversationally, so you
don't overwhelm them. Skip anything you can already answer from attached files.

**Identity & scope**
- Your name and role (e.g., G3 PhD candidate, postdoc, RA)?
- Which project / grant aim does this belong to? (e.g., "R01 Aim 2")
- What reporting period does this cover (dates)?
- One-line: what was the objective this period — the specific question you set
  out to answer?

**What you did**
- Which experiments or analyses did you run?
- Assay & platform: scRNA (10x?), scDNA / genotyping (Tapestri, DLP+?), paired
  DNA+RNA, spatial, bulk? Which chemistry/panel/version?
- Samples: how many patients/mice/lines, which timepoints or conditions, how
  many cells loaded / recovered / passing QC?
- QC thresholds used (genes/cell, % mito, doublet score, min depth, genotyping
  rate, min cells per clone, etc.)?
- Reference genome + pipeline versions (Cell Ranger, Tapestri pipeline, etc.)?

**What you found**
- What are the key results? (Walk me through each finding.)
- Which figure or table supports each finding? (Get the actual files — see
  Step 2.)
- For each headline number: where did it come from (which file / which cell
  count)? I will not report a number you can't source.

**So what & what's next**
- What do these results mean for your hypothesis / the aim?
- Any alternative explanations or caveats a reviewer would raise?
- What's blocking you, and is there a decision you need the PI to make?
- Next steps for the coming period?
- Where do the data and code live (paths, repo, commit)?

## Step 2 — Request specific documents

Ask the member to attach whatever exists — these harmonize the report and let
you avoid transcription errors:
- **Figures / plots** (PNG or PDF) for each finding — needed to embed.
- **QC report / metrics** (Cell Ranger web_summary, Tapestri QC, scanpy QC
  notebook output).
- **Analysis notebook or script** (.ipynb / .R / .py) so you can pull exact
  numbers and parameters.
- **Sample / metadata sheet** (patient IDs, timepoints, conditions).
- **The protocol** they followed (or its name/version), for the methods block.

If a figure is provided as PDF, convert the relevant page to PNG before
embedding. If a needed file is missing, note it and use a labelled placeholder
rather than describing a figure you can't see.

## Step 3 — Domain guidance (single-cell / cancer genomics)

The PI cares about rigor signals specific to this lab. When present, make sure
these surface in the report:
- Clonal/phylogenetic claims: which caller (BnpC, SCITE, infSCITE), how many
  cells per clone, and confidence.
- Paired DNA+RNA: how DNA clones were mapped to RNA cells, and how many cells
  had both modalities.
- Selection/evolution claims: fractions across timepoints, and whether a
  relapse/resistant clone was detectable earlier.
- Always distinguish n (patients/mice) from n (cells) — never let a big cell
  count masquerade as biological replication.
- Flag effect sizes and sample sizes honestly; the PI would rather see "modest,
  n=1" than an overclaim.

## Step 4 — Build the .docx (fixed structure)

Assemble a JSON doc spec and render it with the shared builder. **Read**
`references/house_style.md` for the full block schema. Use `doc_type`:
`"Results Report"` and this exact section order — the PI relies on section N
always meaning the same thing:

`meta` block (always, in this order): **Lab member · Date · Project / Aim ·
Reporting period · Assay / platform · Status**. Status is one of: `On track`,
`On track — decision needed`, `Behind`, `Blocked`, `Complete`.

Sections:
1. **Objective this period** — one short paragraph.
2. **Summary** — 3–5 bullets; the PI should get the whole story from these.
3. **Methods & samples** — a `keyvalue` block (platform, samples/timepoints,
   cells loaded/recovered/QC-passed, QC thresholds, clone calling, reference &
   versions).
4. **Results** — one paragraph + figure per finding; use `table` for stats.
5. **Interpretation** — what it means for the hypothesis; caveats/alternatives.
6. **Blockers / decisions needed** — use a `callout` with label
   `"DECISION NEEDED"` for anything the PI must decide; bullets for other
   blockers. If none, write "None this period."
7. **Next steps** — a `numbered` list with target dates where known.
8. **Data & code availability** — a `keyvalue` block of paths/repo/commit.

Then run:
```bash
python scripts/build_docx.py spec.json "<Member>_<Project>_results_<YYYY-MM-DD>.docx"
```

Deliver the .docx to the member (SendUserFile in Cowork). Offer to also render a
quick preview image if they want to eyeball it. Keep the filename convention
consistent so the PI's folder stays tidy.

## Rules
- Never fabricate numbers, sample counts, p-values, or results. Use only what
  the member stated or what's in the attached files. Unknown required fields →
  write "not provided".
- Keep the member's scientific voice, but enforce the structure.
- Don't editorialize in the PI's voice — report what the member found and let
  the PI judge.
