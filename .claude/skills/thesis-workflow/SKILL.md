---
name: thesis-workflow
description: The phase-by-phase workflow for this NLP/LLM/RAG master's thesis — topic selection, literature review, proposal, experiments, writing, review, defence — with the gate each phase must pass and the skills to use in it. Use this whenever the user asks what to do next, starts or resumes thesis work, wants to move to a new phase, asks "mình đang ở đâu", plans the week, or is about to skip a step; also use it before starting experiments or writing a chapter, even if the user does not mention the workflow.
license: MIT
---

# Thesis workflow

This workflow exists so that every claim in the final thesis can be traced back to a decision, a source or a run. The phases are based on the Design Science Research Methodology: problem → objectives → design and development → demonstration → evaluation → communication. Each phase ends with a gate. A gate is a short list of conditions to meet before moving on.

## First: find where the user is

Read the workspace state before advising. The files tell you the phase better than memory does.

| Evidence in the repo | Phase |
|---|---|
| No `docs/topic-memo.md` | 1. Topic |
| Topic memo exists, `lit/notes/` has few notes, no Chapter 2 draft | 2. Literature |
| No `docs/proposal.md`, or no frozen `eval/` | 3. Proposal |
| `eval/FROZEN` exists, `exp/runs/` filling up | 4. Experiments |
| `thesis/` chapters being written | 5. Writing |
| Full draft exists | 6. Review |
| Defence date set | 7. Defence |

Also read `docs/decisions.md`, which records the decisions already made and any gate overrides, and `docs/progress.md`, which records the tasks of each phase and which are done (`thesis-plan`). Then tell the user, in Vietnamese: the current phase, what is done, what blocks the gate, and the next 1–3 concrete actions.

## Planning and checkpoints

Every phase is run as tasks in `docs/progress.md`, kept by the `thesis-plan` skill:
- When a phase starts and has no tasks yet, make its plan with `thesis-plan`: the gate below becomes tasks, each with an output and a "done when" line.
- Tick a task `[~]` when work on it starts and `[x]` only when its output exists. Never tick in a batch afterwards.
- The checkpoints marked **Checkpoint** below stop and wait for the user: show what was found, ask the question, and end the turn. Do not choose for the user and continue.

## The phases

### 1. Topic: survey first, widen with AI, narrow with pilots and the advisor
- **Do**, in this order. Keep everything in `docs/topic-candidates.md` (template: `templates/topic-candidates.md` in this skill's folder), including dropped candidates with the reason.
  1. **Landscape survey.** Ask the user for the broad area and any constraints (advisor's field, data they can access, language). Run a light search with the `thesis-lit-scout` subagent (log every query in `lit/search-log.md`) and `anthropic-skills:deep-research` for background. Summarise sub-directions, open problems the papers state, and available datasets in §1 of the candidates file. **Checkpoint:** does the scope match what the user wants, or should it be narrowed?
  2. **Generate** 10–20 candidates with `thesis-orc-brainstorming`, grounded in the landscape. One research question per candidate, plus data and compute needs (§2).
  3. **Shortlist and check prior work.** For the top 3–5, run targeted searches through `thesis-lit-scout` and record the closest work found (§3). Drop a candidate for lack of novelty only when a named paper already does it. Then stress-test the top 3 with `research-desk:llm-council` (§4). **Checkpoint:** which candidates go to a pilot?
  4. **Pilot** 1–2 candidates on a small slice of data. Each pilot is a run in `exp/runs/` with seed 42 (§5). A candidate that cannot be piloted gets a written reason.
  5. **Choose** with `research-desk:decision-matrix`, using criteria the user sets: fit with the advisor, data availability, compute, novelty risk, and the timeline (§6). **Checkpoint:** the user picks; then write `docs/topic-memo.md` from `templates/topic-memo.md` in this skill's folder.
- **Why pilots decide:** in published studies, LLM-rated "novel" ideas lost to human ideas once they were actually executed. Rank ideas by a small pilot, not by an LLM's opinion.
- **Gate:**
  - A 1–2 page `docs/topic-memo.md` with the problem, motivation, the research question, and why it is feasible.
  - A novelty statement that lists the searches run (see `research-integrity:research-integrity`).
  - A pilot for 1–2 candidates, or a reason why none is possible.
  - The advisor's agreement, recorded in `docs/decisions.md`.

### 2. Literature: metadata from databases, every entry checked twice
- **Do:**
  - Run searches through the `thesis-lit-scout` subagent and log them in `lit/search-log.md`.
  - Note papers with `research-desk:research-litnote` and compare candidate baselines with `research-desk:paper-compare`.
  - Draft Chapter 2 with `research-desk:related-work`, using only sources already in `refs/refs.bib`.
- **Gate:**
  - The search protocol is logged: queries, dates, counts, and what failed to load.
  - Every `refs/refs.bib` entry has been verified by `research-desk:citation-check` plus one independent lookup.
  - Baselines are chosen, each with a reason.

### 3. Proposal: fix the hypothesis and the evaluation before running anything
- **Do:**
  - Write `docs/proposal.md` in the faculty's template.
  - Record design decisions with `engineering:architecture`.
  - Build the evaluation first: metrics, scorers, judge prompts (`thesis-evals-*`). Then freeze the splits.
- **Gate:**
  - A falsifiable hypothesis.
  - Declared up front: baselines, ablations, number of seeds (3–5), the significance test (`thesis-significance`), and the compute budget.
  - Planned answers for ACL checklist items C1–C4 (`thesis-checklist`).
  - `eval/FROZEN` and `data/splits/FROZEN` created.
- **Why freeze:** once results start coming in, every change to the evaluation is suspect. The hook in `.claude/settings.json` enforces the freeze, so changing it takes a deliberate, logged decision by the user.

### 4. Experiments: tables come from logs
- **Do:**
  - Implement with the `thesis-orc-*` skills (FAISS, Sentence Transformers, DSPy, lm-eval) and `thesis-vi-nlp` for Vietnamese data.
  - Each run writes `exp/runs/<run-id>/` containing config, seed, git SHA, metrics JSON and logs.
  - Heavy jobs go to Kaggle or another GPU.
  - Analyse errors with `thesis-evals-error-discovery`.
  - If an LLM judge is used, validate it with `thesis-evals-validate-evaluator`.
- **Gate:**
  - 3–5 seeds per configuration, reported as mean ± std.
  - Paired significance tests for the main comparisons.
  - The `thesis-exp-auditor` subagent returns "ready to report".
  - Tables are generated by script from `exp/runs/`.

### 5. Writing: ML-paper structure per chapter, AI use disclosed
- **Do:**
  - Use `thesis-orc-ml-paper-writing` for structure.
  - Write in LaTeX under `thesis/`. Use `thesis-latex-rescue` for build errors, `thesis-latex-polish` for prose and `thesis-latex-fmt` for layout.
  - Run `research-desk:citation-check` on every chapter.
- **Gate:**
  - Each chapter passes citation-check.
  - The thesis has a Limitations section.
  - The AI-use statement is drafted from `docs/ai-use-log.md`.

### 6. Review: AI catches only part of the problems
- **Do:**
  - Run the `thesis-chapter-reviewer` subagent on each chapter, then `research-desk:paper-critique`.
  - Pass novelty and "best result" claims through `research-integrity:research-integrity`.
  - Get feedback from the advisor and from peers. A reviewer from the same model family misses errors that a person catches.
- **Gate:**
  - The claim–evidence table has no "unsupported" rows.
  - Every issue raised is closed or answered in writing.

### 7. Defence: slides that argue, plus a reproducibility package
- **Do:**
  - Build slides with `anthropic-skills:pptx`, one claim per slide.
  - Rehearse the five likely committee questions from the reviewer output.
  - Package code, configs, run logs and instructions.
- **Gate:**
  - Final citation check.
  - Final AI-use statement.
  - The reproducibility package has been tested from a clean clone.

## When the user wants to skip a gate

The user decides; this is their thesis. Do not block them. Name the gate condition being skipped, add a row to `docs/decisions.md` with the reason, and continue. A logged override is fine. A silent skip is what this workflow exists to prevent.

## Phases loop back

New reading can change the hypothesis (2 ↔ 3). A gap found while writing can need one more experiment (4 ↔ 5). Going back is normal. Record the reason in `docs/decisions.md`.
