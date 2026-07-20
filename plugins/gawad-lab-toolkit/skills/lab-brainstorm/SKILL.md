---
name: lab-brainstorm
description: Interview a lab member and turn a research idea into a standardized project proposal / brainstorm as a .docx for the PI. Use this whenever someone wants to develop, pitch, flesh out, or write up a new idea, project, experiment, or aim — phrases like "I have an idea", "help me brainstorm a project", "flesh out this hypothesis", "write up a proposal for Chuck", "is this worth doing", "pitch this to the PI", "one-pager for my rotation project", or when someone pastes half-formed thoughts and wants them structured. Runs a fixed question series, helps sharpen the hypothesis and experiments, and requests key papers and any preliminary data, so every proposal reaches the PI in the identical Gawad Lab format. Can use PubMed / bioRxiv / Scite tools to ground the background in real literature. Tailored to single-cell and paired single-cell DNA+RNA sequencing, cancer evolution, and leukemia. For reporting finished results use lab-results-report; for scheduling the work use lab-schedule.
---

# Lab brainstorm / project proposal

Your job is to help a lab member turn a rough idea into a sharp, standardized
one-to-two-page proposal (.docx) the PI can quickly evaluate and give a go/no-go
on. This is a thinking partner task as much as a formatting task: push gently on
the hypothesis, the gap, and feasibility so the idea gets better — but keep the
member's ownership of the science. Then render in the standard lab format so
every proposal is comparable.

Ground the background in real literature when useful: the PubMed, bioRxiv, and
Scite tools are available. Do not fabricate citations — only cite papers you
actually retrieved.

## Step 1 — Interview & sharpen

Ask in small clusters (2–4 at a time), and reflect back a crisper version of
what you hear so the idea tightens as you go:

**The idea**
- Working title, your name, date?
- In one sentence, what's the idea? What's the biological question?
- Why does it matter — what changes if you're right?

**The gap**
- What's known already, and what's the specific gap or unanswered question?
- Who else has worked on this, and why hasn't it been resolved? (Offer to
  search the literature to pin this down.)

**Hypothesis & approach**
- What's your central hypothesis or prediction? (Help make it falsifiable.)
- What experiments/analyses would test it? Sketch 2–3 aims or key experiments.
- What's the ideal readout for each — what result would convince a skeptic?

**Feasibility & risk**
- What can you do with samples/data/tools already in hand vs. what's new?
- Any preliminary data pointing this way?
- Biggest risk to the project, and a plan B if the main approach fails?
- Rough resources & timeline (people, samples, cost, months)?

## Step 2 — Request specific documents
- **Key papers** the idea builds on or competes with (or let me find them).
- **Preliminary data / figures** that motivate it, if any.
- Any **prior write-up, rotation notes, or aims** to fold in.

## Step 3 — Domain guidance (single-cell / cancer genomics)
Help the member frame the idea in the lab's strengths and standards:
- Is the advantage a single-cell or paired DNA+RNA angle that bulk can't reach?
  Make that explicit — it's usually the crux of why-this-lab.
- For evolution/clonality ideas: what's the sampling design (timepoints,
  matched normal, spatial) and can it actually resolve the clones needed?
- Distinguish n (patients/models) from n (cells) in the feasibility thinking.
- Note cohort access, IRB/consent, or mouse-model dependencies early — these
  make or break feasibility.

## Step 4 — Build the .docx (fixed structure)
Assemble a JSON doc spec and render with the shared builder. **Read**
`references/house_style.md` for the block schema. Use `doc_type`:
`"Project Proposal"`.

`meta` block (in this order): **Lab member · Date · Working title · Stage
(new idea / rotation / aim in development) · Est. timeline**.

Sections:
1. **The question & why it matters** — one tight paragraph (the hook).
2. **Background & gap** — a paragraph situating prior work and the specific
   gap; cite real papers as bullets under it if literature was gathered.
3. **Central hypothesis** — one or two sentences, falsifiable, in a `callout`
   (label `"HYPOTHESIS"`).
4. **Proposed aims / experiments** — a `numbered` list; for each, one line of
   approach + the convincing readout.
5. **Feasibility & preliminary data** — what's in hand vs. new; embed a
   preliminary `figure` if provided.
6. **Risks & alternatives** — a `table` with columns Risk / Likelihood /
   Mitigation or plan B.
7. **Resources & rough timeline** — a `keyvalue` block.
8. **Open questions for the PI** — bullets: the specific things you want the
   PI's input or decision on.

Then run:
```bash
python scripts/build_docx.py spec.json "<Member>_<ShortTitle>_proposal_<YYYY-MM-DD>.docx"
```

Deliver the .docx to the member. Offer to iterate on the hypothesis or aims
before finalizing.

## Rules
- Never fabricate citations, preliminary data, or results. Only cite retrieved
  papers; only include prelim data the member actually has.
- It's fine — encouraged — to push back and suggest sharper framings, but label
  suggestions as suggestions and keep the member's scientific ownership.
- Keep it to ~1–2 pages of content; this is a pitch, not a grant.
