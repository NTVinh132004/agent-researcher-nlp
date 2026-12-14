---
name: thesis-plan
description: Plan and track thesis work as tasks with checkpoints in docs/progress.md — break the current phase's gate into tasks, plan the week, tick a task when it starts and when it is done (with evidence), and resume from the ledger at the start of a session. Use this whenever the user asks for a plan, a weekly plan, "lập kế hoạch", "tuần này làm gì", "tiến độ", "đã xong gì", starts or finishes a piece of thesis work, or opens a new session on thesis work; also use it right after thesis-workflow names the current phase.
license: MIT
---

# Thesis plan and progress ledger

`thesis-workflow` says which phase the thesis is in and what its gate needs. This skill turns that gate into tasks, and keeps one file, `docs/progress.md`, as the record of what was started, finished, blocked or dropped. The record is for the user and for the next session: after a break or a context reset, trust `docs/progress.md` and `git log` over memory.

Claude Code's own todo list (TaskCreate, TodoWrite) is a live view for the current session only. `docs/progress.md` is the record. When both exist, update both, and the file wins.

## At the start of a session

1. Read `docs/progress.md`. If it is missing, create it from the layout below.
2. Run `python3 .claude/skills/thesis-plan/scripts/check_progress.py docs/progress.md`. It lists tasks marked done whose output file is missing, and tasks in progress.
3. Tell the user, in Vietnamese and in a few lines: the current phase, tasks in progress, tasks done since the last entry in the log, anything blocked, and the next task.

## Making a plan for a phase

Do this when a phase starts, when the user asks for a plan, or when `docs/progress.md` has no tasks for the current phase.

1. Read the phase and its gate in `.claude/skills/thesis-workflow/SKILL.md`, and any overrides in `docs/decisions.md`.
2. Ask for what only the user knows, once: deadlines (advisor meeting, faculty submission, defence), hours per week, and anything already done outside the repo. Without an answer, plan without dates and say so.
3. Break the gate into tasks. A task:
   - produces one output that can be checked: a file path, a run folder in `exp/runs/`, a row in `docs/decisions.md`, or a named meeting outcome;
   - is small enough to finish in one to three working sessions;
   - has a "done when" line that a different person could verify by looking at the repo.
   Fold small steps (creating a folder, a quick search) into the task whose output needs them. Split only where the user could accept one part and reject the other.
4. Every gate condition maps to at least one task. A task that serves no gate condition needs a reason, or it goes.
5. Write the tasks into `docs/progress.md` under the phase heading, then show the user the list and ask whether it matches what they want before starting the first task.

Self-review before showing the plan:
- Every gate condition has a task; every task has an output and a "done when".
- No line decides nothing ("TBD", "research more", "handle edge cases").
- Dependencies point to earlier tasks only.

## Weekly plan

When the user asks what to do this week, pick from the open tasks of the current phase in dependency order, within the hours they give. Write it under `## Tuần này` in `docs/progress.md`, replacing the previous week, and move unfinished tasks forward without deleting them.

## Checkpoints: ticking tasks

Tick at two moments, never later in a batch:

- **Start:** before the first tool call that works on a task, change its box to `[~]` and add a log row `start`.
- **Done:** only after its output exists and meets the "done when" line. Change the box to `[x]`, add the output path if it changed, and add a log row `done` with the evidence (path, run id, commit, or "user confirmed in chat" for a meeting).

Other states:
- `[!]` blocked: add a log row with what blocks it and who can unblock it.
- `[-]` dropped: only with the user's agreement. If dropping it skips a gate condition, also add a row to `docs/decisions.md` (the override rule of `thesis-workflow`).

Never mark a task done because the work "should" be finished, because a subagent said so without the file, or to make a gate look passed. A missing output means the task stays open. A task that needed the user (advisor agreement, a choice) is done only when the user said so in this conversation or a file records it.

When the work shows the plan was wrong (a task is not needed, a new task is), change the plan and add a log row `ruling: <what changed> — <why>`. If the change alters the research design, it also goes in `docs/decisions.md`.

## A phase is done when

Every task of the phase is `[x]`, or `[-]` with a matching row in `docs/decisions.md`, and the gate check (`thesis-checklist` where it applies) is saved. Then mark the phase heading `(done YYYY-MM-DD)` and make the plan for the next phase.

## Layout of docs/progress.md

```markdown
# Thesis progress

Current phase: 1. Topic
Updated: 2026-12-14

Legend: [ ] not started · [~] in progress · [x] done · [!] blocked · [-] dropped (see docs/decisions.md)

## Tuần này (2026-12-14 → 2026-12-20)
- P1-T01, P1-T02

## Phase 1. Topic
- [x] **P1-T01** Landscape survey of the chosen area — Output: `lit/search-log.md` — Done when: at least 3 logged queries and a 1-page landscape summary in `docs/topic-candidates.md` §1
- [~] **P1-T02** Generate 10–20 candidate topics — Output: `docs/topic-candidates.md` — Done when: §2 lists ≥10 candidates, each with a one-line research question — Needs: P1-T01
- [ ] **P1-T03** Pilot for the top 1–2 candidates — Output: `exp/runs/<run-id>/` — Done when: a saved run per pilot, or a written reason why no pilot is possible — Needs: P1-T02

## Log
| Date | Task | Event | Evidence or reason |
|---|---|---|---|
| 2026-12-14 | P1-T01 | start | |
| 2026-12-14 | P1-T01 | done | lit/search-log.md (4 queries), docs/topic-candidates.md §1 |
```

Rules for the file:
- Task IDs are `P<phase>-T<nn>` and never reused, so log rows stay valid.
- `Output:` is a repo path in backticks when the output is a file; the check script reads it. Write `Output: —` (no backticks) for a meeting or a choice that lives only in chat; the log row then carries the evidence.
- The log only grows. Fix a wrong row by adding a new one.

## Where this comes from

The plan shape (small tasks with checkable outputs, self-review before showing the plan, a ledger that survives context loss, rulings recorded instead of silent deviations) is adapted from `writing-plans` and `executing-plans` in obra/superpowers (MIT). The rule that a stage is done only when its artifact exists, and that checkpoints wait for the user, is adapted from `idea-discovery` in wanshuiyin/Auto-claude-code-research-in-sleep (ARIS, MIT), run as with `AUTO_PROCEED=false`. No code was copied; see `docs/agent-sources.md`.
