#!/usr/bin/env python3
"""Check docs/progress.md against the repo.

    python3 .claude/skills/thesis-plan/scripts/check_progress.py docs/progress.md

Reads task lines of the form

    - [x] **P1-T02** Title — Output: `docs/topic-candidates.md` — Done when: ...

and reports, per phase, how many tasks are in each state; tasks in progress or
blocked; and tasks marked done whose output path does not exist. Paths are
resolved from the repo root (the current directory, or --root). An output that
contains "<" (a placeholder such as exp/runs/<run-id>/) is not checked, and
"Output: —" marks a task with no file (a meeting, a choice made in chat).

Exit code: 0 if every done task's output exists, 1 otherwise, 2 if the file is
missing. Standard library only.
"""
import argparse
import os
import re
import sys

TASK = re.compile(r"^\s*-\s*\[(?P<box>[ x~!\-])\]\s*\*\*(?P<id>P\d+-T\d+)\*\*\s*(?P<rest>.*)$")
PHASE = re.compile(r"^##\s+Phase\s+(?P<name>.+?)\s*$")
OUTPUT = re.compile(r"Output:\s*(?:`(?P<path>[^`]+)`|(?P<none>—))")
STATES = {" ": "open", "~": "in progress", "x": "done", "!": "blocked", "-": "dropped"}


def parse(lines):
    phase = None
    for n, line in enumerate(lines, 1):
        m = PHASE.match(line)
        if m:
            phase = m.group("name")
            continue
        m = TASK.match(line)
        if m:
            out = OUTPUT.search(m.group("rest"))
            title = m.group("rest").split(" — ")[0].strip()
            yield {
                "line": n,
                "phase": phase or "(no phase)",
                "id": m.group("id"),
                "state": STATES[m.group("box")],
                "title": title,
                "output": (out.group("path") or out.group("none")).strip() if out else None,
            }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("progress", nargs="?", default="docs/progress.md")
    ap.add_argument("--root", default=".", help="repo root used to resolve output paths")
    args = ap.parse_args()

    if not os.path.isfile(args.progress):
        print(f"{args.progress}: not found. Create it with the layout in thesis-plan/SKILL.md.")
        return 2
    with open(args.progress, encoding="utf-8") as f:
        tasks = list(parse(f.read().splitlines()))

    if not tasks:
        print("No tasks yet. Make a plan for the current phase (thesis-plan).")
        return 0

    seen, problems = {}, []
    for t in tasks:
        if t["id"] in seen:
            problems.append(f"line {t['line']}: {t['id']} also used on line {seen[t['id']]}")
        seen.setdefault(t["id"], t["line"])

    phases = {}
    for t in tasks:
        phases.setdefault(t["phase"], {}).setdefault(t["state"], 0)
        phases[t["phase"]][t["state"]] += 1
    print("Tasks per phase:")
    for name, counts in phases.items():
        parts = ", ".join(f"{counts[s]} {s}" for s in STATES.values() if s in counts)
        print(f"  Phase {name}: {parts}")

    for label in ("in progress", "blocked"):
        rows = [t for t in tasks if t["state"] == label]
        if rows:
            print(f"\n{label.capitalize()}:")
            for t in rows:
                print(f"  {t['id']} {t['title']}")

    for t in tasks:
        if t["state"] != "done":
            continue
        path = t["output"]
        if path is None:
            problems.append(f"line {t['line']}: {t['id']} is done but has no Output: `path`")
        elif "<" in path or path in ("—", "-"):
            continue
        elif not os.path.exists(os.path.join(args.root, path)):
            problems.append(f"line {t['line']}: {t['id']} is done but {path} does not exist")

    if problems:
        print("\nProblems (a done task needs its output in the repo):")
        for p in problems:
            print(f"  {p}")
        return 1
    print("\nEvery done task has its output.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
