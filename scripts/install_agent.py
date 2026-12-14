#!/usr/bin/env python3
"""Install or update the thesis agent in another repository.

The agent is the Claude Code setup of this repo: the orchestrator (CLAUDE.md),
skills, subagents, the freeze hook and the settings that wire them together.
This script copies it into a target repo (for example lvts-research) so that a
Claude Code session opened there works the same way as here.

    python3 scripts/install_agent.py ../lvts-research            # install or update
    python3 scripts/install_agent.py ../lvts-research --dry-run  # show the plan only
    python3 scripts/install_agent.py ../lvts-research --check    # compare versions

What goes where in the target:

- Managed files (overwritten on every update, listed in the manifest):
  .claude/skills/**, .claude/agents/**, .claude/hooks/**, and under
  .claude/agent/: CLAUDE.md (the orchestrator), CHANGELOG.md, VERSION,
  THIRD_PARTY_NOTICES.md and manifest.json.
- Merged: .claude/settings.json (plugins, skill overrides and the hook are added;
  the target's own keys are kept) and .gitignore (missing lines are appended).
- Imported: the target's CLAUDE.md gets the lines `@.claude/agent/CLAUDE.md` and
  `@docs/memory/learned-rules.md`, so the target keeps its own CLAUDE.md for
  project-specific notes and every session loads the rules learned by /thesis-reflect.
- Scaffolded once (created only if missing, never overwritten): docs/, lit/,
  refs/, exp/, eval/, data/splits/, thesis/ starter files.

A file that is managed by the agent is removed from the target when a later
version of the agent no longer ships it, but only if the previous manifest
lists it. A file the target created itself is never overwritten unless
--force is given.

Exit codes for --check: 0 up to date, 10 outdated, 11 not installed.
"""
import argparse
import datetime as dt
import filecmp
import json
import os
import shutil
import subprocess
import sys

SOURCE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGENT_DIR = os.path.join(".claude", "agent")
MANIFEST = os.path.join(AGENT_DIR, "manifest.json")
IMPORT_LINE = "@.claude/agent/CLAUDE.md"
# Rules learned by /thesis-reflect; a project file, imported so every session loads it.
LEARNED_LINE = "@docs/memory/learned-rules.md"

# Folders copied file by file to the same path in the target.
MANAGED_TREES = [os.path.join(".claude", d) for d in ("skills", "agents", "hooks")]
# Single files copied to a different path in the target.
MANAGED_FILES = {
    "CLAUDE.md": os.path.join(AGENT_DIR, "CLAUDE.md"),
    "CHANGELOG.md": os.path.join(AGENT_DIR, "CHANGELOG.md"),
    "VERSION": os.path.join(AGENT_DIR, "VERSION"),
    "THIRD_PARTY_NOTICES.md": os.path.join(AGENT_DIR, "THIRD_PARTY_NOTICES.md"),
}
# Starter files: copied only when the target does not have them yet.
SCAFFOLD = [
    "docs/decisions.md",
    "docs/ai-use-log.md",
    "docs/progress.md",
    "docs/memory/learned-rules.md",
    "docs/memory/diary/.gitkeep",
    "docs/memory/reflections/.gitkeep",
    "lit/search-log.md",
    "lit/notes/.gitkeep",
    "refs/refs.bib",
    "refs/bibverify.json",
    "exp/configs/.gitkeep",
    "exp/runs/.gitkeep",
    "eval/README.md",
    "data/splits/README.md",
    "thesis/.gitkeep",
]
SKIP_PARTS = {"__pycache__", ".DS_Store"}

CLAUDE_MD_TEMPLATE = """# {name}

{import_line}
{learned_line}

The first line above loads the thesis agent (rules, skill routing, experiment defaults);
the second loads the rules learned from past sessions (`/thesis-reflect`).
It is managed by `agent-researcher-nlp/scripts/install_agent.py`; do not edit
`.claude/agent/`. Put notes that belong to this project only below.

## This project

- Topic: (to fill in)
- Advisor and deadlines: (to fill in)
"""


def read_version(root):
    for path in (os.path.join(root, "VERSION"), os.path.join(root, AGENT_DIR, "VERSION")):
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as f:
                return f.read().strip()
    return None


def source_commit():
    try:
        out = subprocess.run(
            ["git", "-C", SOURCE, "rev-parse", "--short", "HEAD"],
            capture_output=True, text=True, check=True,
        )
        dirty = subprocess.run(
            ["git", "-C", SOURCE, "status", "--porcelain"], capture_output=True, text=True
        ).stdout.strip()
        return out.stdout.strip() + ("-dirty" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def version_key(v):
    try:
        return tuple(int(x) for x in v.split("."))
    except (AttributeError, ValueError):
        return (0,)


def load_manifest(target):
    path = os.path.join(target, MANIFEST)
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def managed_pairs():
    """Yield (source_relpath, target_relpath) for every managed file."""
    for tree in MANAGED_TREES:
        base = os.path.join(SOURCE, tree)
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_PARTS)
            for name in sorted(filenames):
                if name in SKIP_PARTS or name.endswith(".pyc"):
                    continue
                rel = os.path.relpath(os.path.join(dirpath, name), SOURCE)
                yield rel, rel
    for src, dst in MANAGED_FILES.items():
        yield src, dst


def remove_and_prune(path, target):
    """Remove a file, then any folders it leaves empty (up to the target root)."""
    os.remove(path)
    parent = os.path.dirname(path)
    while os.path.realpath(parent) != os.path.realpath(target) and not os.listdir(parent):
        os.rmdir(parent)
        parent = os.path.dirname(parent)


def merge_settings(target_settings, agent_settings):
    """Add the agent's plugins, skill overrides and hooks; keep the target's own keys."""
    merged = dict(target_settings)
    for key in ("enabledPlugins", "skillOverrides"):
        if key in agent_settings:
            merged[key] = {**agent_settings[key], **merged.get(key, {})}
    for event, groups in agent_settings.get("hooks", {}).items():
        existing = merged.setdefault("hooks", {}).setdefault(event, [])
        for group in groups:
            if group not in existing:
                existing.append(group)
    return merged


def check(target):
    src_v = read_version(SOURCE)
    manifest = load_manifest(target)
    if manifest is None:
        print(f"not installed in {target}; agent version available: {src_v}")
        return 11
    inst_v = manifest.get("version")
    print(f"installed: {inst_v} (commit {manifest.get('commit')}, {manifest.get('installed_at')})")
    print(f"available: {src_v} (commit {source_commit()})")
    if version_key(inst_v) < version_key(src_v):
        print("outdated: read CHANGELOG.md in the agent repo, entries after", inst_v)
        return 10
    print("up to date")
    return 0


def install(target, dry_run, force):
    actions, conflicts = [], []
    old = load_manifest(target) or {}
    old_files = set(old.get("files", []))
    new_files = []

    def plan(kind, rel, fn=None):
        actions.append((kind, rel, fn))

    for src_rel, dst_rel in managed_pairs():
        src, dst = os.path.join(SOURCE, src_rel), os.path.join(target, dst_rel)
        new_files.append(dst_rel)
        if os.path.exists(dst):
            if filecmp.cmp(src, dst, shallow=False):
                continue
            if dst_rel not in old_files and not force:
                conflicts.append(dst_rel)
                continue
            kind = "update"
        else:
            kind = "add"
        plan(kind, dst_rel, lambda s=src, d=dst: (os.makedirs(os.path.dirname(d), exist_ok=True), shutil.copy2(s, d)))

    for rel in sorted(old_files - set(new_files)):
        path = os.path.join(target, rel)
        if os.path.isfile(path):
            plan("remove", rel, lambda p=path: remove_and_prune(p, target))

    for rel in SCAFFOLD:
        src, dst = os.path.join(SOURCE, rel), os.path.join(target, rel)
        if os.path.exists(src) and not os.path.exists(dst):
            plan("scaffold", rel, lambda s=src, d=dst: (os.makedirs(os.path.dirname(d), exist_ok=True), shutil.copy2(s, d)))

    # .claude/settings.json
    settings_path = os.path.join(target, ".claude", "settings.json")
    with open(os.path.join(SOURCE, ".claude", "settings.json"), encoding="utf-8") as f:
        agent_settings = json.load(f)
    current = {}
    if os.path.isfile(settings_path):
        with open(settings_path, encoding="utf-8") as f:
            current = json.load(f)
    merged = merge_settings(current, agent_settings)
    if merged != current:
        def write_settings(m=merged):
            os.makedirs(os.path.dirname(settings_path), exist_ok=True)
            with open(settings_path, "w", encoding="utf-8") as f:
                json.dump(m, f, indent=2, ensure_ascii=False)
                f.write("\n")
        plan("merge", ".claude/settings.json", write_settings)

    # CLAUDE.md import line
    claude_md = os.path.join(target, "CLAUDE.md")
    if not os.path.isfile(claude_md):
        name = os.path.basename(os.path.abspath(target))
        text = CLAUDE_MD_TEMPLATE.format(name=name, import_line=IMPORT_LINE, learned_line=LEARNED_LINE)
        plan("add", "CLAUDE.md", lambda t=text: open(claude_md, "w", encoding="utf-8").write(t))
    else:
        with open(claude_md, encoding="utf-8") as f:
            body = f.read()
        missing_imports = [l for l in (IMPORT_LINE, LEARNED_LINE) if l not in body.split()]
        if missing_imports:
            text = "\n".join(missing_imports) + f"\n\n{body}"
            plan("merge", f"CLAUDE.md (+{len(missing_imports)} import line)", lambda t=text: open(claude_md, "w", encoding="utf-8").write(t))

    # .gitignore
    gi_target = os.path.join(target, ".gitignore")
    with open(os.path.join(SOURCE, ".gitignore"), encoding="utf-8") as f:
        wanted = [line.rstrip("\n") for line in f]
    have = set()
    if os.path.isfile(gi_target):
        with open(gi_target, encoding="utf-8") as f:
            have = {line.rstrip("\n") for line in f}
    missing = [l for l in wanted if l and not l.startswith("#") and l not in have]
    if missing:
        def write_gitignore(lines=missing):
            with open(gi_target, "a", encoding="utf-8") as f:
                f.write("\n# Added by the thesis agent (install_agent.py)\n" + "\n".join(lines) + "\n")
        plan("merge", f".gitignore (+{len(missing)} lines)", write_gitignore)

    version = read_version(SOURCE)
    print(f"Thesis agent {version} -> {target}")
    for kind, rel, _ in actions:
        print(f"  {kind:8} {rel}")
    for rel in conflicts:
        print(f"  CONFLICT {rel} exists and is not managed by the agent; kept (use --force to overwrite)")
    if not actions:
        print("  nothing to change")
    if dry_run:
        print("dry run: no files written")
        return 1 if conflicts else 0

    commit = source_commit()
    if not actions and old.get("version") == version and old.get("commit") == commit:
        return 1 if conflicts else 0  # keep the manifest as is, so git sees no change
    for _, _, fn in actions:
        fn()
    manifest = {
        "agent": "agent-researcher-nlp",
        "source": "https://github.com/NTVinh132004/agent-researcher-nlp",
        "version": version,
        "commit": commit,
        "installed_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "files": sorted(f for f in new_files if f not in conflicts),
    }
    os.makedirs(os.path.join(target, AGENT_DIR), exist_ok=True)
    with open(os.path.join(target, MANIFEST), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")
    print(f"installed {version} (commit {manifest['commit']}); manifest at {MANIFEST}")
    return 1 if conflicts else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("target", help="path to the repo that will use the agent")
    ap.add_argument("--dry-run", action="store_true", help="print the plan, write nothing")
    ap.add_argument("--check", action="store_true", help="compare installed and available versions")
    ap.add_argument("--force", action="store_true", help="overwrite target files the agent did not create")
    args = ap.parse_args()

    target = os.path.abspath(args.target)
    if not os.path.isdir(target):
        sys.exit(f"target {target} is not a folder")
    if os.path.realpath(target) == os.path.realpath(SOURCE):
        sys.exit("target is the agent repo itself")
    if args.check:
        sys.exit(check(target))
    sys.exit(install(target, args.dry_run, args.force))


if __name__ == "__main__":
    main()
