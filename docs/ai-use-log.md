# AI use log

One row per use of AI to produce thesis content (text, code, figures, ideas, translations). This log is the basis for the AI-use disclosure in the thesis and in any paper derived from it.

| Date | Tool / skill | What it produced | Where it went | Human check done |
|---|---|---|---|---|
| 2026-12-10 | Claude Code | Workspace tooling: `CLAUDE.md`, 4 thesis skills, 3 subagents, freeze hook, `paired_test.py`, README; vendoring of 16 third-party skills | `.claude/`, repo root | Hook: 18 test cases pass. `paired_test.py`: p-values match exact McNemar on binary data; type-I error ≈ 0.05 under a true null. Skill content not yet reviewed by the user |
| 2026-12-11 | Claude Code | Agent versioning: `VERSION`, `CHANGELOG.md`, `RELEASING.md`, `scripts/install_agent.py`, "Agent version" section in `CLAUDE.md`, README section | repo root, `scripts/` | Installer tried on scratch repos: fresh install, idempotent second run, settings merge, conflict kept without `--force`, stale managed file removed. Not yet reviewed by the user |
