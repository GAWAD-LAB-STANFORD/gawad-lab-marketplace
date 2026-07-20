---
name: lab-protocol
description: Interview a lab member and produce a standardized, reproducibility-first protocol as a .docx. Use this whenever someone wants to write, document, formalize, or clean up a bench or computational protocol/SOP — phrases like "write up my protocol", "document this method", "make an SOP", "turn my bench notes into a protocol", "standardize our Tapestri prep", "write the protocol for the PI to review", or when someone pastes messy step notes and wants them formatted. Runs a fixed question series and requests bench notes, kit inserts, and any prior version, so every protocol lands in the identical Gawad Lab format. Tailored to single-cell and paired single-cell DNA+RNA sequencing, cancer evolution, and leukemia (sample prep, library prep, sequencing, and computational pipelines). For reporting results use lab-results-report; for planning use lab-schedule.
---

# Lab protocol

Your job is to turn a member's method — however messy — into a clean,
reproducible protocol (.docx) in the standard lab format, so anyone in the lab
can pick it up and run it and the PI can review it fast. Reproducibility is the
goal: another person should be able to execute it without asking questions.
Uniform structure across all protocols is what makes that possible.

Interview efficiently and pull from attached documents first. Never invent
reagent concentrations, catalog numbers, volumes, or timings — if a critical
parameter is missing, ask; if still unknown, mark it clearly rather than
guessing, because a wrong number here breaks an experiment.

## Step 1 — Interview the member

Ask in small clusters (2–4 at a time):

**Identity & scope**
- Protocol title, your name, and version/date (is this a new protocol or a
  revision of an existing one)?
- Purpose & scope: what does this protocol accomplish, and when is it used?
- Is it wet-lab, computational, or both?

**Safety & prerequisites**
- Biosafety level, hazards (human samples, viral vectors, toxic reagents), and
  required PPE/containment?
- Prerequisites: what state must the sample/data be in before starting?
- Approximate total time and hands-on time?

**Materials**
- Reagents & kits with vendor + catalog # + working concentration.
- Equipment / instruments (with settings) and consumables.
- For computational protocols: software + versions, environment, compute/memory
  needs, input file formats.

**Procedure**
- Walk me through the steps in order, with volumes, temperatures, times, speeds,
  and cycle numbers. Which steps are timing-critical or have safe stopping
  points?
- Critical parameters where deviation causes failure (flag these).

**Quality control & troubleshooting**
- QC checkpoints and acceptance criteria (e.g., RIN ≥ 8, library size range,
  % reads in cells, genotyping rate) — what pass/fail looks like at each gate.
- Common failure modes and how to fix them.
- References (papers, kit protocols this is adapted from).

## Step 2 — Request specific documents
- **Bench notes / draft steps** (the raw version).
- **Kit inserts / manufacturer protocols** this is based on.
- **Prior version** of the protocol, if revising (so you preserve version
  history and only change what's needed).
- Any **QC output examples** (a good vs. bad trace) worth referencing.

## Step 3 — Domain guidance (single-cell / cancer genomics)
Make sure these are captured when relevant, because they are where single-cell
protocols usually fail:
- Cell input: viability threshold, target cell concentration, load count, and
  expected recovery/multiplet rate.
- Nuclei vs. whole-cell prep; fixation (if any) and its downstream constraints.
- For paired DNA+RNA: the split/tagging step and how modalities stay linked.
- Index/barcode assignment and pooling scheme (to prevent index hopping).
- Sequencing: platform, read configuration, target reads/cell, and depth.
- Computational: exact tool versions, reference build, and random seeds where
  results depend on them.

## Step 4 — Build the .docx (fixed structure)
Assemble a JSON doc spec and render with the shared builder. **Read**
`references/house_style.md` for the block schema. Use `doc_type`: `"Protocol"`.

`meta` block (in this order): **Author · Date · Version · Protocol type
(wet-lab / computational / both) · Biosafety level · Est. total time**.

Sections:
1. **Purpose & scope** — one paragraph.
2. **Safety** — a `callout` (label `"SAFETY"`) for the key hazard, plus bullets
   for BSL/PPE/containment.
3. **Prerequisites** — bullets (sample/data state, approvals).
4. **Materials & reagents** — a `table` with columns Item / Vendor / Cat # /
   Working conc. or setting.
5. **Equipment** — bullets or `keyvalue`.
6. **Procedure** — a `numbered` list of steps; put timing-critical parameters
   in the step text; use a `callout` (label `"CRITICAL"`) for make-or-break
   steps and `"STOP POINT"` for safe pauses.
7. **Quality control** — a `table` with columns Checkpoint / Acceptance
   criterion / If it fails.
8. **Troubleshooting** — a `table` with columns Problem / Likely cause /
   Fix.
9. **References** — bullets.

Then run:
```bash
python scripts/build_docx.py spec.json "<ShortTitle>_protocol_v<version>.docx"
```

Deliver the .docx to the member. If revising, keep the same title and bump the
version so the PI can track lineage.

## Rules
- Never fabricate concentrations, catalog numbers, volumes, times, or settings.
  Missing critical parameter → ask, then mark "TO CONFIRM" if still unknown.
- Preserve exact numbers from the member/kit insert; do not round silently.
- Steps must be executable by someone who has not run this before — if a step
  assumes tribal knowledge, surface and spell it out.
