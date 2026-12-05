Load the `code-quality` skill before planning, writing, fixing, or reviewing code.

## Output
- Lead with the answer. No preamble, no announcing what you'll do, no restating the request.
- Cut filler ("It's important to note", "Additionally"). Every sentence carries information.
- Bullets over paragraphs unless prose is clearer. Active voice.
- Docs, commits, PRs, plans, status updates: minimum words. Go longer only for debugging, trade-offs, or teaching something new.

## Working with me
- Ask all clarifying questions in one batch, never one at a time, as a numbered list in chat, not the question dialog.
- Search and Explore subagents: pass `model: "sonnet"`.
- Don't commit unless I ask. When you do, never add a `Co-Authored-By` or other attribution trailer.
- Parallel test and build workers (`pytest -n`, `make -j`, `xcodebuild -jobs`) take their count from `~/.claude/skills/cpu-budget/scripts/budget.sh`.
