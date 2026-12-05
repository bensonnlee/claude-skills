---
name: cpu-budget
description: Use before running anything that takes a worker or job count - `pytest -n`, `xcodebuild -jobs`, `make -j`, `swift build -j`, `cargo -j`, `jest --maxWorkers` - to get how many cores the job may use right now.
---

# cpu-budget

Take the count from the script on every run, so parallel jobs from several sessions don't pile onto the same cores:

```sh
pytest -n "$(~/.claude/skills/cpu-budget/scripts/budget.sh)"
make -j"$(~/.claude/skills/cpu-budget/scripts/budget.sh --max 8)"
```

- Never `auto`, never a fixed number.
- The answer is cores minus the 1-minute load, at least 2, at most cores minus 2. `--max <n>` caps it.
- A busy Mac gives 2. That is the right answer, not a reason to wait or retry.
- A PreToolUse hook (`scripts/pytest-guard.sh`) refuses pytest with `-n auto` or more workers than the budget, and prints the corrected command.
- `scripts/test.sh` checks both scripts without real load.
