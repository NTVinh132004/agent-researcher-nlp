# Thesis research workspace: NLP / LLM / RAG

This repo is the research workspace for a CS master's thesis on NLP, LLM and RAG. This file is the single orchestrator: when a skill or plugin conflicts with it, follow this file. Talk to the user in Vietnamese; keep code, skill names and technical terms in their original form.

## Ground rules (always apply)

1. **The workflow is `/thesis-workflow`.** Do not follow any meta-skill that demands to be invoked before every reply. `research-superpowers`, `learning-framework` and `product-management` are turned off in this repo through `.claude/settings.json`.
2. **Do not cite from memory.** Every reference must come from a lookup: arXiv, OpenAlex, Semantic Scholar or ACL Anthology through a tool, or a file the user supplied. If a lookup failed, say so; do not guess.
3. **Every reported number comes from a saved run.** Tables are generated from `exp/runs/**`, never typed by hand. A number that was not run is written as "chưa chạy" ("not run").
4. **The test set is not for tuning.** Do not tune prompts, hyperparameters or checkpoints on test data. `eval/` and `data/splits/` become read-only once they contain a `FROZEN` file (enforced by a hook). Only the user may unfreeze, and the reason goes in `docs/decisions.md`.
5. **Log AI use.** Whenever AI generates thesis content (text, code, figures, ideas), add a line to `docs/ai-use-log.md`. This feeds the AI-use disclosure that ACL/IEEE/Elsevier policies require.
6. **Claims stay inside their evidence.** Novelty claims, "state of the art", and published numbers go through `research-integrity:research-integrity`.
7. **Work runs from a plan with checkpoints.** Thesis tasks live in `docs/progress.md` (`thesis-plan`). Read it at the start of a session, tick a task when it starts and again only when its output exists, and stop at the checkpoints `thesis-workflow` marks so the user decides.

## Skill routing

| Need | Use |
|---|---|
| Phases, gates, what to do next | `thesis-workflow` |
| Plan a phase or a week, tick task progress, resume after a break | `thesis-plan` |
| Gate checklist (ACL Responsible NLP, NeurIPS, REFORMS, AI disclosure) | `thesis-checklist` |
| Generate and screen topic ideas | `thesis-orc-brainstorming`, then `research-desk:llm-council`, `research-desk:decision-matrix` |
| Broad background research | `anthropic-skills:deep-research` |
| Literature search and screening (subagent) | `thesis-lit-scout` |
| Note one paper / compare 2–5 papers | `research-desk:research-litnote` / `research-desk:paper-compare` |
| Draft Chapter 2 from collected sources | `research-desk:related-work` (no citations beyond `refs/refs.bib`) |
| Check references are real and support the sentence | `research-desk:citation-check` |
| Second, independent check of `refs/refs.bib` (Crossref, OpenAlex, Semantic Scholar, arXiv) | `bibverify check refs/refs.bib -c refs/bibverify.json --dry-run`; "ambiguous" means a human decides, never auto-apply |
| RAG components: FAISS, Chroma, Qdrant, Sentence Transformers | `thesis-orc-faiss`, `thesis-orc-chroma`, `thesis-orc-qdrant`, `thesis-orc-sentence-transformers` |
| Prompt pipelines / LLM benchmarks | `thesis-orc-dspy` / `thesis-orc-lm-eval` |
| Evaluate RAG, error analysis, LLM-as-judge | `thesis-evals-evaluate-rag`, `thesis-evals-error-discovery`, `thesis-evals-write-judge-prompt`, `thesis-evals-validate-evaluator`, `thesis-evals-eval-audit` |
| Significance tests, seeds, mean ± std | `thesis-significance` |
| Vietnamese text: Unicode, word segmentation, PhoBERT limits | `thesis-vi-nlp` |
| Audit experiments before reporting (subagent) | `thesis-exp-auditor` |
| ML/NLP paper structure, ACL template | `thesis-orc-ml-paper-writing` |
| LaTeX build errors / prose polish / formatting | `thesis-latex-rescue` / `thesis-latex-polish` / `thesis-latex-fmt` |
| Critique a chapter like a reviewer (subagent) | `thesis-chapter-reviewer`, which uses `research-desk:paper-critique` |
| Architecture decisions, tests, debugging | `engineering:architecture`, `engineering:testing-strategy`, `engineering:debug` |
| Word/PDF/slides for the faculty or the defence | `anthropic-skills:docx`, `anthropic-skills:pdf`, `anthropic-skills:pptx` |
| Record a session for later learning / turn diaries into rules | `thesis-diary` (`/thesis-diary`) / `thesis-reflect` (`/thesis-reflect`) |

## Experiment defaults

- **Seed 42, one run per configuration** (decision of 2026-12-10 in `docs/decisions.md`). Set it everywhere randomness enters: Python `random`, NumPy, PyTorch, `transformers.set_seed`, data shuffling, and the LLM sampling seed where the API supports one. Record it in each `exp/runs/<run-id>/` config.
- Single-seed results are allowed under this decision; do not flag them as a gate failure. Still run the paired example-level test for main comparisons, and keep the single-seed limitation in the thesis.

## Learning across sessions

Adapted from [claude-diary](https://github.com/rlancemartin/claude-diary), which follows the observation → reflection → retrieval memory of Generative Agents (Park et al., UIST 2023, arXiv 2304.03442).

- **Retrieval:** `docs/memory/learned-rules.md` holds rules learned from past sessions. Repos with the agent installed import it from their `CLAUDE.md`; if it is not already in context, read it at the start of a session. Ground rules above win over a learned rule.
- **Observation:** `/thesis-diary` writes one entry per session to `docs/memory/diary/` without asking anything. A PreCompact hook asks the compaction summary to keep the diary material.
- **Reflection:** `/thesis-reflect`, every few weeks, finds patterns seen in 2+ entries and proposes rules; the user approves them once as a batch. Never ask about learning during other work. At a checkpoint stop (rule 7), if no diary entry was written in this session, mention `/thesis-diary` in one line.

## Folder layout

| Path | Contents |
|---|---|
| `docs/` | topic memo, `topic-candidates.md`, proposal, `progress.md` (tasks and checkpoints), `decisions.md` (decisions and gate overrides), `ai-use-log.md`, `memory/` (diary, reflections, `learned-rules.md`) |
| `lit/notes/` | one note per paper (`<bibkey>.md`); `lit/search-log.md` holds queries, dates, counts and what failed to load |
| `refs/refs.bib` | the only bibliography; keys come from verified metadata |
| `exp/configs/`, `exp/runs/` | experiment configs; one folder per run with config, seed, git SHA, metrics JSON and logs |
| `eval/`, `data/splits/` | evaluation code and fixed splits; frozen with a `FROZEN` file |
| `thesis/` | LaTeX source of the thesis |
| `reports/`, `research_notes/` | the survey that designed this workspace (background, not thesis content) |

## Environment notes

- Cloud sessions have no GPU. Heavy runs go to Kaggle or another GPU the user names. This environment holds no Kaggle key yet: when a run needs it, ask for the token as a network secret for `api.kaggle.com` (never in chat).
- Network is allowlisted. If a lookup is refused by the proxy, report the blocked host instead of working around it.
- The cloud environment of the repo that runs this agent (`agent-researcher-nlp` for the agent repo itself; StepFinder work lives in its own session and environment) should allow arxiv.org, export.arxiv.org, api.openalex.org, api.semanticscholar.org, and api.crossref.org, and its setup script should install `bibverify`. dblp.org serves a bot challenge, so it is not used. Semantic Scholar without a key often answers 429; treat that as "unchecked", not as "not found".
- Never put API keys in the repo. Credentials live as network secrets of the cloud environment.

## Agent version

This setup is versioned. In the agent repo (`agent-researcher-nlp`) the version is in `VERSION` and the history in `CHANGELOG.md`. In a repo where the agent is installed, the copies are `.claude/agent/VERSION`, `.claude/agent/CHANGELOG.md` and `.claude/agent/manifest.json` (version, commit, install date, managed files); never edit `.claude/agent/`, `.claude/skills/`, `.claude/agents/` or `.claude/hooks/` there by hand.

At the start of a session in an installed repo, compare the installed version with the latest one (`python3 <agent-repo>/scripts/install_agent.py . --check` when the agent repo is in the session, otherwise `curl -fsS https://raw.githubusercontent.com/NTVinh132004/agent-researcher-nlp/main/VERSION`). If it is newer, read the CHANGELOG entries between the two versions, tell the user in a few lines what changed for them, and offer to update with `install_agent.py`. Do not update without the user's go-ahead.
