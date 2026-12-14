# Vendored skills

Skills in this folder whose names start with `thesis-orc-`, `thesis-evals-` or `thesis-latex-`, and the skills `thesis-diary` and `thesis-reflect`, are copies of third-party material. Each is pinned to one upstream commit. Skills named `thesis-workflow`, `thesis-checklist`, `thesis-significance` and `thesis-vi-nlp` are written for this workspace and are not vendored.

Machine-readable manifest: `.vendored.json` (upstream repo, commit, path, license, removed files).

## Sources

| Prefix | Upstream | Commit | License | Skills taken |
|---|---|---|---|---|
| `thesis-orc-` | [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | `773a52944ba4747a18bd4ae9ade53fff041adcbc` (2026-06-15) | MIT | brainstorming-research-ideas, ml-paper-writing, faiss, chroma, qdrant, sentence-transformers, lm-evaluation-harness, dspy |
| `thesis-evals-` | [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) | `80d5f7b0127c7572ed9e9339937adbfd7240ffeb` (2026-09-24) | Apache-2.0 | evaluate-rag, error-discovery, validate-evaluator, eval-audit, write-judge-prompt |
| `thesis-latex-` | [Calix-L/awesome-latex-skills](https://github.com/Calix-L/awesome-latex-skills) | `7c29d3cd47d58aee62a271625eb7a79940030732` (2026-10-08) | MIT | latex-rescue, latex-polish, latex-fmt |
| `thesis-diary`, `thesis-reflect` | [rlancemartin/claude-diary](https://github.com/rlancemartin/claude-diary) | `af5f652a5c66f23354f64b5a55a39428fb695e55` (2025-12-16) | MIT | commands `diary`, `reflect`; hook `pre-compact.sh` → `.claude/hooks/diary_precompact.sh` |

Vendored on 2026-12-10 (claude-diary on 2026-12-14). Each skill folder holds the upstream `LICENSE`.

## Changes made to every vendored skill

- The skill was renamed with a `thesis-` prefix, so it cannot be shadowed by a personal or enterprise skill with the same name.
- Frontmatter was reduced to the Agent Skills standard fields (`name`, `description`, `license`, `metadata`). Upstream fields such as `version`, `author`, `tags` and `dependencies` now sit under `metadata`, next to `upstream`, `upstream_name` and `vendored`.
- The `agents/` folder (metadata for other agent platforms, unused by Claude Code) was removed.
- A notice at the end of each `SKILL.md` records the upstream commit and these changes.

Extra changes:

- `thesis-orc-ml-paper-writing`: kept only `templates/acl` and `templates/README.md`. The aaai2026, colm2025, iclr2026, icml2026 and neurips2025 templates were removed; fetch them from upstream if needed.
- `thesis-latex-rescue`: line 106 now points to `thesis-latex-polish` and `thesis-latex-fmt`.
- `thesis-orc-brainstorming` (2026-12-14): the "Do NOT use" list pointed to `scientific-skills:literature-review`, a skill that is not installed here; it now points to the `thesis-lit-scout` subagent.

### claude-diary (2026-12-14)

Upstream ships slash commands, not skills, so the changes differ from the list above:

- `commands/diary.md` → `thesis-diary/SKILL.md`, `commands/reflect.md` → `thesis-reflect/SKILL.md`, with Agent Skills frontmatter and a short "In this workspace" note at the top. The body is upstream's text.
- Storage moved from `~/.claude/memory/` to `docs/memory/` in the repo: a cloud container loses everything outside the repo.
- `thesis-reflect` writes rules to `docs/memory/learned-rules.md` (imported by the project `CLAUDE.md`), not `~/.claude/CLAUDE.md`, and only after one batch approval; upstream wrote them automatically. It never edits the orchestrator. Rule sections renamed for thesis work.
- Bug fix in `thesis-diary`: the JSONL fallback converted `/` to U+2010 (‐) instead of an ASCII hyphen, so the transcript folder was never found.
- `hooks/pre-compact.sh` → `.claude/hooks/diary_precompact.sh`. Upstream printed `/diary`, but Claude Code uses PreCompact stdout as instructions for the compaction summary, not as a command; the hook now asks the summary to keep diary material and to mention `/thesis-diary` afterwards. Registered in `.claude/settings.json` with matcher `auto`, as upstream's README does.
- `thesis-reflect` is `name-only` in `skillOverrides` to save skill-description budget; `/thesis-reflect` still works.

Review: the files taken were read line by line (2 commands, the hook, `hooks/README.md`, `plugin.json`); the top-level README was read in part. All upstream files were also grepped for network and exec patterns. No network commands, no credential paths, no `eval`/`exec`, no hidden Unicode. The only paths outside the repo are read-only: the diary's JSONL fallback reads the session transcript under `~/.claude/projects/`.

## Not taken, on purpose

- Orchestra `0-autoresearch-skill`: an autonomous research loop, rated "Critical" by a Snyk scan listed on Tessl.
- Anthropic `docx`/`pdf`/`pptx`/`xlsx`: source-available, so they are not redistributed. They already arrive synced as `anthropic-skills:*`.
- Imbad0202/academic-research-skills (CC BY-NC 4.0) and the full K-Dense suite: they overlap with what is here and would exceed the skill-description budget.

## Review done before vendoring (2026-12-10)

This was a security scan, not a line-by-line read of every reference file.

- Every `SKILL.md` frontmatter was checked: no `allowed-tools`, `hooks`, `context: fork` or `` !`cmd` `` injection.
- All files were scanned for network commands, credential paths (`~/.ssh`, `.env`), `eval`/`exec`/`subprocess`/`os.system`, hidden HTML comments, and "do not tell the user" style phrasing.
  - **Hits:** `curl`/`os.system`/`eval(` appear only inside documentation examples (localhost health checks, a NeurIPS Makefile, DSPy calculator examples).
  - **Only executable script:** `thesis-latex-rescue/scripts/check_build.py`. It runs `pdflatex`/`xelatex`/`lualatex` with `-no-shell-escape` and a timeout.
- No invisible Unicode or bidirectional control characters were found.
- No skill ships hooks, MCP servers or package installers.

## Updating a vendored skill

1. Clone the upstream repo at the new commit.
2. Diff the upstream skill folder against the old commit. Read every changed line before accepting it, to catch a "rug pull".
3. Re-run the copy with the same renaming, then update this file and `.vendored.json`.
