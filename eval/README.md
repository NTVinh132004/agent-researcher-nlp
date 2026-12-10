# eval/

Evaluation code: metrics, scorers, judge prompts. Build and test it before tuning anything. When it is final, create an empty file `eval/FROZEN`. From then on the PreToolUse hook blocks edits here. To change it later, the user removes `FROZEN` and records why in `docs/decisions.md`.
