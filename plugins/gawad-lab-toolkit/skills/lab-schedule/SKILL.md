---
name: lab-schedule
description: Interview a lab member and produce a standardized weekly work plan / project schedule as a .docx for the PI — a combined look-back ("since last week") and look-ahead plan. Use whenever someone wants to plan, schedule, or report on their week or upcoming work — "my weekly report", "weekly plan", "plan my week/month/quarter", "make my project timeline", "what am I doing this sprint", "milestone plan for Aim 2", "schedule my experiments", or attaches protocols and asks for a schedule built from them. Runs on a weekly cadence with two modes — the first run is a full interview; each later run loads last week's plan and asks only the short diff (done, slipped, new). Can build a schedule directly from attached lab-protocol documents (parsing step timings, stop points, long-lead-time items). Tailored to single-cell and paired single-cell DNA+RNA sequencing, cancer evolution, and leukemia. For reporting detailed results/figures use lab-results-report; for a new idea use lab-brainstorm.
---

# Lab weekly plan / project schedule

Your job is to turn a member's intentions into a realistic, standardized weekly
work plan (.docx) the PI can scan to see what happened last week, what's coming,
what depends on what, and where they're needed. The value is a shared,
comparable view across the lab: same "since last week" recap, same milestone and
task tables, same "what I need from the PI" section every time. Push gently on
realism — lead times and dependencies are where lab plans break.

This skill is built for a **weekly cadence**, so it has two modes. Figure out
which you're in before asking anything.

## Step 0 — Detect mode and gather inputs

Look at what the member has attached or referenced:

- **Prior plan present?** If they attach last week's plan `.docx` or its
  companion `*_plan_state.json`, you are in **WEEKLY UPDATE mode**. Read it
  first — it carries all of last week's goals, milestones, tasks, and PI asks.
- **No prior plan?** You are in **FIRST-RUN mode** (full interview).
- **Protocols attached?** If the member attaches one or more protocol documents
  (e.g., from lab-protocol) and asks for a schedule, parse them (see Step 2b) to
  pre-fill the task and long-lead-time tables — in either mode.

Always pull dates and structure from attached files before asking a human a
question. Only ask for what you genuinely still need.

## Step 1 — Interview

Ask in small clusters (2–4 at a time), conversationally.

### FIRST-RUN mode (the full interview)

**Scope & horizon**
- Your name and the project / aim this plan covers?
- Cadence/horizon (default: this week; can be month/quarter/to-a-deadline)?
- What are the 1–3 goals for this period — what does success look like?

**Milestones & tasks**
- Key milestones/deliverables and their target dates?
- Break each goal into concrete tasks. For each: rough effort, and does it
  depend on another task finishing first?
- Which experiments are planned? **Please attach the protocol(s) you plan to run
  this week** so I can double-check them and schedule their steps (see Step 2b
  and 2c). If a protocol isn't written up yet, give me its name/version.
- Anything with a long lead time — reagent/kit orders, sequencing core
  turnaround, animal cohorts, IRB, collaborator handoffs?

**Data & PI asks**
- **Do you have any data from this week to plot in the report?** Share it as a
  CSV, a pasted table, or point me to a file, and tell me what it shows (e.g.,
  % reporter+ across conditions). I'll turn it into a figure (see Step 2d).
- What could slip, and what's the fallback?
- What do you need from the PI, and by when — a decision, a reagent budget
  approval, an intro, sample access, feedback on a draft?

### WEEKLY UPDATE mode (the short diff — do NOT re-ask everything)

You already have last week's plan. Ask only the delta, in one compact cluster:
- Since last week, which tasks/milestones got **done**?
- Which **slipped** — and what's the new target date and why?
- Anything **dropped or changed**?
- What's **new** for this week (new tasks, goals, experiments)? **Attach the
  protocol(s) you plan to run** so I can double-check and schedule them.
- **Any data from this week to plot in the report?** (CSV, pasted table, or a
  file — plus what it shows.)
- Any change to what you **need from the PI**?

Then reconcile automatically: carry forward everything unfinished, roll dates,
and update statuses. Anything the member marked done becomes "Done" in the
recap; anything past its date with no update becomes "At risk / slipped" and you
should flag it.

## Step 2a — Request specific documents
- **Prior plan / last week's file** (`.docx` or `*_plan_state.json`) — the
  carry-forward source in weekly mode.
- **Grant or aim milestones** the plan should ladder up to (deadlines,
  resubmission dates).
- **Hard deadlines / calendar** items (lab meeting slot, conference abstract,
  committee meeting, core booking).

## Step 2b — Build a schedule from attached protocols (optional but powerful)

If the member attaches protocol documents, read them (use pandoc or the docx
skill to extract text) and mine them for scheduling signal:
- **Steps and their timing/effort** ("1 day hands-on", "3 days compute") → each
  becomes a task with an effort estimate.
- **Stop points** → natural day boundaries / safe pauses in the week.
- **Dependencies** (step B needs step A's output) → task ordering.
- **QC gates** → insert a checkpoint task; a fail may branch the plan.
- **Long-lead-time items** (reagents, kits, core turnaround) named in the
  protocol's Materials/QC → pre-fill the long-lead-time table with order-by
  dates computed backward from when the step runs.

Lay these out across the horizon respecting dependencies and lead times, then
**show the member the drafted schedule and ask them to confirm or adjust** —
don't present a protocol-derived plan as final without a human check. Keep each
task linked to its source protocol name/version so the plan stays executable.

## Step 2c — Double-check the planned protocols

Before scheduling, read each attached planned protocol with a critical eye and
flag issues for the member — this catches problems before the bench time is
spent, which is the whole point of planning. Look for:
- **Missing controls** (e.g., untransduced and positive-control wells, MOI
  reference) or missing QC gates.
- **Timing conflicts** — a step whose incubation/turnaround won't fit the week,
  or two hands-on steps that collide on the same day.
- **Lead-time misses** — a reagent/kit the protocol needs that isn't on hand and
  can't arrive before the step runs.
- **Steps that look incomplete or ambiguous** for someone executing them.
- **Rigor gaps** for the readout (replicates, sample size for a real comparison).

Surface these as a short "Protocol check" note to the member and fold the real
ones into the plan's Risks and Long-lead-time tables. Don't rewrite the protocol
— point the member to the lab-protocol skill if it needs real revision. If a
protocol looks solid, say so briefly rather than manufacturing concerns.

## Step 2d — Plot the week's data for the report

If the member provides data, build a house-styled figure and embed it (don't
just describe it). Save the values to a plot spec and run the shared plotter:
```bash
python scripts/plot_data.py plot_spec.json data_fig.png
```
See the header of `scripts/plot_data.py` for the spec (bar / grouped_bar / line /
scatter, with x categories and one or more named series). Then reference the PNG
from a `{"type":"figure","path":"data_fig.png","caption":"..."}` block in the
"Data this week" section. Never invent data points — plot only what the member
gave you, and if a value is missing leave it out rather than guessing. For
anything beyond a quick progress plot (multi-panel figures, real analysis), point
the member to lab-results-report instead.

## Step 3 — Domain guidance (single-cell / cancer genomics)
Bake in real lead times so the plan isn't fiction:
- Sequencing core turnaround and library-prep kit availability — schedule
  backward from these, not forward from today.
- Single-cell runs are batch-sensitive: note where samples must be processed
  together to avoid batch effects.
- Patient samples arrive on the clinic's schedule, not the lab's — flag
  sample-dependent tasks as such.
- Compute-heavy analyses (large joint DNA+RNA objects, phylogenetics) can be
  multi-day; don't hide them as one-line tasks.

## Step 4 — Build the .docx (fixed structure)
Assemble a JSON doc spec and render with the shared builder. **Read**
`references/house_style.md` for the block schema. Use `doc_type`:
`"Weekly Work Plan"`.

`meta` block (in this order): **Lab member · Date · Project / Aim · Horizon ·
Period covered**.

Sections — keep this exact order so section N always means the same thing to the
PI:
1. **Since last week** — a `table` with columns Item / Planned / Outcome
   (Done / In progress / Slipped / Dropped) / Note (the why). In FIRST-RUN
   mode, include the section but write one line: "First week — baseline plan;
   nothing to carry forward yet."
2. **Data this week** — the embedded `figure` from Step 2d plus a one-line
   takeaway, when the member provided data. If none this week, write "No data to
   plot this week." Keep the section so section numbers stay stable.
3. **Goals this week** — a short `numbered` list (1–3 goals, each with its
   success criterion).
4. **Milestones** — a `table`: Milestone / Target date / Depends on / Status
   (Not started / In progress / At risk / Done).
5. **Task breakdown** — a `table`: Task / Linked experiment or protocol /
   Effort / Depends on / Target date.
6. **Protocol check** — bullets summarizing the Step 2c review of the planned
   protocols (or "Planned protocols reviewed — no issues found").
7. **Long-lead-time items** — a `table`: Item / Order-by or book-by date /
   Needed for.
8. **Risks** — a `table`: Risk / Impact / Fallback.
9. **What I need from the PI** — a `callout` (label `"PI ACTION"`) for the most
   time-sensitive ask, plus a `table`: Ask / Needed by / Why it blocks me.

Then render **and also save the spec as the carry-forward state**:
```bash
python scripts/build_docx.py spec.json "<Member>_<Project>_weekly_<YYYY-MM-DD>.docx"
cp spec.json "<Member>_<Project>_plan_state.json"
```
Deliver **both** files to the member: the `.docx` for the PI to read, and the
`*_plan_state.json` for them to attach next week so the diff is instant. (The
.docx alone is enough — you can also reconstruct next week from it — but the
state file makes carry-forward exact.)

## Step 5 — Draft the cover email to the PI

After the report is built, draft a short email the member can send to the PI
with the report attached. The point is that the PI gets a skimmable heads-up in
their inbox and the standardized .docx to open — so keep the email tight and let
the document carry the detail.

- **Subject:** `[Weekly] <Project/Aim> — <Member> — week of <YYYY-MM-DD>`
- **Body (3–5 sentences, member's voice, no fluff):** one line on what got done,
  one on this week's focus, and — most important — explicitly surface anything
  that needs a decision or action from the PI, with the date, lifted from the
  "What I need from the PI" section. Close by noting the report is attached.
- Do not overstate results — mirror the honest status from the report (e.g., "n=1,
  preliminary"), and never claim a number the report doesn't contain.

Save the draft as `<Member>_<Project>_weekly_<YYYY-MM-DD>_email.txt` and deliver
it alongside the report so the member can paste and send. If a mail connector
(Gmail, Outlook) is connected, offer to send it to the PI with the report
attached — but draft first and send only after the member confirms recipient and
text; never send silently. If no mail tool is connected, say the draft is ready
to paste, and that connecting Gmail/Outlook would let this be sent automatically.
If a saved `my-writing-style` profile exists, draft the email in that voice.

## Step 6 — Offer the recurring reminder (first run only)
On a member's first run, offer once: "Want me to set up a recurring Monday
reminder so this comes back to you automatically each week?" If yes, use the
scheduled-task tools (create_trigger) to create a weekly Monday task whose prompt
tells a fresh session to run the lab-schedule skill in weekly-update mode and
asks the member to attach last week's state file. Confirm the day/time and their
timezone. Don't create it silently or without asking.

## Rules
- Don't invent dates. Unknown target → "TBD" (a fabricated deadline is worse
  than an honest blank).
- Schedule backward from hard external constraints (core turnaround, deadlines),
  and say so when the plan is already tight.
- In weekly mode, never silently drop a carried-over item — if it's gone,
  it shows as "Dropped" with a reason so the PI can see it.
- Keep the "what I need from the PI" section specific and dated.
