# Releasing a new agent version

The agent is everything `scripts/install_agent.py` copies into other repos: `CLAUDE.md`, `.claude/skills/`, `.claude/agents/`, `.claude/hooks/`, `.claude/settings.json`, and the scaffold files listed in the script. Any pull request that changes one of them also does the following, in the same pull request:

1. Bump `VERSION` (SemVer, see the top of `CHANGELOG.md`).
2. Add a `CHANGELOG.md` entry at the top: `## [x.y.z] - YYYY-MM-DD`, then Thêm / Đổi / Bỏ / Sửa lỗi, then **Ảnh hưởng tới repo dùng agent** (what a session in a repo that uses the agent must do after updating; "Không" if nothing).
3. Try the installer on a scratch repo: `python3 scripts/install_agent.py /tmp/scratch --dry-run`, then without `--dry-run`, then run it a second time and check that it reports "nothing to change".

Changes that touch only the agent repo's own content (`docs/`, `lit/`, `reports/`, `research_notes/`, README) do not need a new version.

Repos that use the agent pick the new version up at their next session: Claude compares versions, summarises the new CHANGELOG entries and asks before running the installer.
