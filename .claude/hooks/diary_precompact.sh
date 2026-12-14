#!/bin/bash
# Adapted from rlancemartin/claude-diary hooks/pre-compact.sh
# (commit af5f652a5c66f23354f64b5a55a39428fb695e55, MIT; see .claude/skills/thesis-diary/LICENSE).
#
# Upstream printed "/diary", expecting Claude Code to run the command before compaction.
# Claude Code uses PreCompact stdout as instructions for the compaction summary instead,
# so the text below asks the summary to keep what /thesis-diary needs, and reminds
# Claude to offer /thesis-diary after compaction. It runs no command and writes no file.

echo "Diary (thesis-diary): in the summary, keep a short 'Diary notes' section with the user's corrections, stated preferences, decisions and their reasons, errors and how they were fixed, and files changed. After compaction, if no diary entry was written in this session, mention /thesis-diary to the user in one line."
