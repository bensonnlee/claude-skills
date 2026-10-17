# Implement a plan folder

Read [format.md](format.md) first. Plan edits follow [update.md](update.md).

The folder is the contract. You dispatch subagents, run checks and keep the folder current; you write no implementation code. This mode is the user's ask to commit. Never push.

The user hears from you twice: one question batch before the run, one report after. Front-load every question you can see; back-load every one you can't.

## Preflight

1. Read README.md, CONTEXT.md, every unchecked phase.
2. Ground check: tree clean (`git status`) — dirty stops here, say what's in it; note the branch; run the repo's tests once on the untouched tree to record pre-existing failures.
3. Collect everything that would make an unattended run stop. The plan already had its "Ask before writing" pass, so look for what changed since and what only a run reveals:
   - CONTEXT.md `## Open questions`.
   - A step that names a choice without making it; a "Done when" no command or code read can check.
   - Anything outside this repo or machine: other repo, credential, running service, device, data only the user has.
   - Commands the run needs (tests, migrations, `git commit`, subagents) that the permission mode would prompt for.
4. One numbered batch: questions (closed, recommend one), then assumptions, then what the user must provide or allow. State the branch and "one unpushed commit per phase". Stop and wait. Nothing found → one line, start.
5. Fold answers into the files (update.md). Subagents read files, not chat.

## Per phase

Re-read the README; take the first unchecked phase (hand-ticked boxes skip; interrupted runs resume).

1. **Implement** — subagent: load `implement`; the phase file is the approved scope, CONTEXT.md the conventions, both pasted verbatim. No user questions; a non-mechanical plan change is `BLOCKED`. Verify with `git diff --stat`: every file belongs to the phase.
2. **Simplify** — subagent: load `simplify` on the uncommitted diff; every "Done when" must still pass; report changes.
3. **Review** — `code-review --fix` on the uncommitted diff. `low` if the build ran at haiku/sonnet caliber on ≤4 files, else `medium`. Note level and finding count.
4. **Check** — run every "Done when" yourself. Failure → one repair round, fresh subagent, failing output pasted. Still failing → stop.
5. **Record** — tick README, update `## Next up`. Follow-ups → CONTEXT.md `## Notes`, named to a phase. A deviation later phases must know → dated `## Decisions` line, affected phase files edited as if always planned.
6. **Finalize** — subagent: load `finalize`; commit the phase with its plan-folder edits; `sync-docs` asks nothing, takes the conservative reading, lists its choices. Confirm `git log -1 --stat`.

## Mid-run

Nothing reaches the user. On `BLOCKED`, `NEEDS_CONTEXT`, or a surprise:

- Mechanical, inside the phase → do it, note it.
- Needs a decision, tree clean → CONTEXT.md `## Open questions`; skip the phase and every phase that lists it under **Needs first**; continue.
- Needs a decision, tree dirty — or checks still fail after repair → stop. Leave the tree, commit nothing, report.

Never approve a plan change for the user, revert or stash, or tick a box whose "Done when" failed.

## Report

```
## Implemented: <feature> — <n> of <m> phases

| Phase | Commit | Review | Notes |
|---|---|---|---|
| 00 — <name> | <hash> <subject> | low, 0 findings | — |
| 01 — <name> | <hash> <subject> | medium, 2 fixed | renamed `x`→`y`, phase 03 updated |
| 02 — <name> | skipped | — | needs: <question> |

**Needs you**
- <each back-loaded question, blocked phase, sync-docs choice>

**Follow-ups** (omit if none)
- <in CONTEXT.md Notes, not done>
```

Then the README `## Next up` line.
