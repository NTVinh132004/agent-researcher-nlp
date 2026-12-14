# Vendored skills

Skills in this folder whose names start with `thesis-orc-`, `thesis-evals-` or `thesis-latex-` are copies of third-party skills. Each is pinned to one upstream commit. Skills named `thesis-workflow`, `thesis-checklist`, `thesis-significance` and `thesis-vi-nlp` are written for this workspace and are not vendored.

Machine-readable manifest: `.vendored.json` (upstream repo, commit, path, license, removed files).

## Sources

| Prefix | Upstream | Commit | License | Skills taken |
|---|---|---|---|---|
| `thesis-orc-` | [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | `773a52944ba4747a18bd4ae9ade53fff041adcbc` (2026-06-15) | MIT | brainstorming-research-ideas, ml-paper-writing, faiss, chroma, qdrant, sentence-transformers, lm-evaluation-harness, dspy |
| `thesis-evals-` | [ai-evals-course/evals-skills](https://github.com/ai-evals-course/evals-skills) | `80d5f7b0127c7572ed9e9339937adbfd7240ffeb` (2026-09-24) | Apache-2.0 | evaluate-rag, error-discovery, validate-evaluator, eval-audit, write-judge-prompt |
| `thesis-latex-` | [Calix-L/awesome-latex-skills](https://github.com/Calix-L/awesome-latex-skills) | `7c29d3cd47d58aee62a271625eb7a79940030732` (2026-10-08) | MIT | latex-rescue, latex-polish, latex-fmt |

Vendored on 2026-12-10. Each skill folder holds the upstream `LICENSE`.

## Changes made to every vendored skill

- The skill was renamed with a `thesis-` prefix, so it cannot be shadowed by a personal or enterprise skill with the same name.
- Frontmatter was reduced to the Agent Skills standard fields (`name`, `description`, `license`, `metadata`). Upstream fields such as `version`, `author`, `tags` and `dependencies` now sit under `metadata`, next to `upstream`, `upstream_name` and `vendored`.
- The `agents/` folder (metadata for other agent platforms, unused by Claude Code) was removed.
- A notice at the end of each `SKILL.md` records the upstream commit and these changes.

Extra changes:

- `thesis-orc-ml-paper-writing`: kept only `templates/acl` and `templates/README.md`. The aaai2026, colm2025, iclr2026, icml2026 and neurips2025 templates were removed; fetch them from upstream if needed.
- `thesis-latex-rescue`: line 106 now points to `thesis-latex-polish` and `thesis-latex-fmt`.
- `thesis-orc-brainstorming` (2026-12-14): the "Do NOT use" list pointed to `scientific-skills:literature-review`, a skill that is not installed here; it now points to the `thesis-lit-scout` subagent.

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
