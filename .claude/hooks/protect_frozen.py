#!/usr/bin/env python3
"""PreToolUse hook: block changes to frozen evaluation code and test splits.

A folder is frozen once it contains a file named FROZEN (for example
eval/FROZEN or data/splits/FROZEN). Before that, files can be created
freely. To change a frozen folder on purpose, the user deletes FROZEN
themselves and records the reason in docs/decisions.md.

Exit code 2 blocks the tool call and shows the message to Claude.
"""
import json
import os
import re
import shlex
import sys

PROTECTED = ("eval", os.path.join("data", "splits"))
WRITE_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
# Shell writes are detected heuristically: redirections, tee, and commands that
# modify their arguments. A script that writes files from inside Python is not
# caught; the hook guards against slips, not against deliberate bypasses.
REDIRECT = re.compile(r"\d*>>?\s*([^\s;&|<>]+)")
TEE = re.compile(r"\btee\s+(?:-a\s+)?([^\s;&|]+)")
MODIFYING = {"rm", "mv", "truncate", "chmod", "chown", "touch", "unlink", "rmdir"}
SEGMENT_SPLIT = re.compile(r"&&|\|\||[;|\n]")


def project_dir(payload):
    return os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or os.getcwd()


def frozen_roots(root):
    return [p for p in PROTECTED if os.path.exists(os.path.join(root, p, "FROZEN"))]


def inside(path, root, folder):
    full = os.path.realpath(os.path.join(root, path))
    base = os.path.realpath(os.path.join(root, folder))
    return full == base or full.startswith(base + os.sep)


def shell_targets(cmd, cwd):
    """Absolute paths a shell command is likely to modify. Follows `cd`."""
    targets = []
    for seg in SEGMENT_SPLIT.split(cmd):
        found = REDIRECT.findall(seg) + TEE.findall(seg)
        try:
            words = shlex.split(seg)
        except ValueError:
            words = seg.split()
        while words and (words[0] in ("sudo", "env", "command") or "=" in words[0]):
            words = words[1:]
        if words:
            prog, args = os.path.basename(words[0]), [w for w in words[1:] if not w.startswith("-")]
            if prog in ("cd", "pushd") and args:
                cwd = os.path.join(cwd, os.path.expanduser(args[0]))
            elif prog in MODIFYING:
                found += args
            elif prog in ("sed", "perl") and any(w.startswith("-i") or w.startswith("-pi") for w in words[1:]):
                found += args
            elif prog in ("cp", "install", "rsync", "ln") and args:
                found.append(args[-1])  # only the destination changes
            elif prog == "git" and args and args[0] in ("checkout", "restore", "rm", "mv", "clean"):
                found += args[1:] or ["."]
        targets += [os.path.join(cwd, t) for t in found]
    return targets


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0  # never break the session on malformed input
    root = project_dir(payload)
    frozen = frozen_roots(root)
    if not frozen:
        return 0
    tool = payload.get("tool_name", "")
    args = payload.get("tool_input") or {}

    hits = []
    if tool in WRITE_TOOLS:
        path = args.get("file_path") or args.get("notebook_path") or ""
        hits = [f for f in frozen if path and inside(path, root, f)]
    elif tool == "Bash":
        targets = shell_targets(args.get("command", ""), payload.get("cwd") or root)
        hits = sorted({f for f in frozen for t in targets if inside(t, root, f)})

    if hits:
        print(
            f"Blocked: {', '.join(h + '/' for h in hits)} is frozen (a FROZEN file exists). "
            "Evaluation code and test splits must not change after tuning starts. "
            "If a change is truly needed, ask the user: they remove FROZEN themselves "
            "and log the reason in docs/decisions.md.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
