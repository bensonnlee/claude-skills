# Implement a plan folder

Read [format.md](format.md) first. Plan edits follow [update.md](update.md).

The folder is the contract. You dispatch subagents, run checks and keep the folder current; you write no implementation code. This mode is the user's ask to commit. Never push.

The user hears from you twice: one question batch before the run, one report after. Front-load every question you can see; back-load every one you can't.

Per phase: build, verify, commit. Simplify, most review, and docs run once at the end over the whole feature. Phases that later phases build on get reviewed right away, since a mistake there spreads.

## Preflight

1. Read README.md, CONTEXT.md, every unchecked phase.
2. Ground check: tree clean (`git status`) — dirty stops here, say what's in it; note the branch and start commit (`git rev-parse HEAD`); run the repo's tests once on the untouched tree to record pre-existing failures.
3. Collect everything that would make an unattended run stop. The plan already had its "Ask before writing" pass, so look for what changed since and what only a run reveals:
   - CONTEXT.md `## Open questions`.
   - A step that names a choice without making it; a "Done when" no command or code read can check.
   - Anything outside this repo or machine: other repo, credential, running service, device, data only the user has.
   - Commands the run needs (tests, migrations, `git commit`, subagents) that the permission mode would prompt for.
4. One numbered batch: questions (closed, recommend one), then assumptions, then what the user must provide or allow. State the branch and "one unpushed commit per phase, plus one wrap-up commit". Stop and wait. Nothing found → one line, start.
5. Fold answers into the files (update.md). Subagents read files, not chat.

## Per phase

Re-read the README; take the first unchecked phase (hand-ticked boxes skip; interrupted runs resume).

1. **Build** — builder subagent, briefed per the `implement` skill's steps 2–3 (caliber, brief contents, drift protocol, status line). The phase file is the approved scope, CONTEXT.md the conventions, both pasted verbatim. No user questions; a non-mechanical plan change is `BLOCKED`. Every file in `git diff --stat` belongs to the phase.
2. **Verify** — fresh subagent, not the builder: per the `implement` skill's step 4, read the diff against the phase file, run every "Done when", re-run the builder's claimed checks. Reply `PASS` or itemized failures, nothing else. Spot-check the cheapest "Done when" yourself. Failure → fresh builder with the corrections, then verify again; max 2 rounds, still failing → stop.
3. **Review** — only if a later phase lists this one under **Needs first**; otherwise it waits for the wrap-up. `code-review --fix` on the uncommitted diff: `low` if the build ran at haiku/sonnet caliber on ≤4 files, else `medium`. Note level and finding count. Re-run every "Done when"; failure → one repair round, fresh subagent, failing output pasted. Still failing → stop.
4. **Record** — tick README, update `## Next up`. Follow-ups → CONTEXT.md `## Notes`, named to a phase. A deviation later phases must know → dated `## Decisions` line, affected phase files edited as if always planned.
5. **Commit** — stage the phase's files and plan-folder edits by explicit path. One Conventional Commits message in `finalize`'s format, no trailer. No sync-docs here. Confirm `git log -1 --stat`.

## Wrap-up

Runs once after the last phase, over everything since the start commit. Skip if the run stopped or built nothing.

1. **Simplify** — subagent: load `simplify` on `git diff <start>..HEAD`; every built phase's "Done when" must still pass; report changes.
2. **Review** — `code-review --fix` on `<start>..HEAD` plus the uncommitted simplify changes, `medium`. Note finding count.
3. **Check** — re-run every built phase's "Done when" and the full test suite; compare with the preflight failures. Failure → one repair round, fresh subagent, failing output pasted. Still failing → stop.
4. **Docs** — `sync-docs` asks nothing, takes the conservative reading, lists its choices.
5. **Commit** — one commit for all wrap-up changes, same rules as a phase commit. Nothing changed → no commit.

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
| 01 — <name> | <hash> <subject> | wrap-up | renamed `x`→`y`, phase 03 updated |
| 02 — <name> | skipped | — | needs: <question> |
| Wrap-up | <hash> <subject> | medium, 2 fixed | simplify: <what changed> |

**Needs you**
- <each back-loaded question, blocked phase, sync-docs choice>

**Follow-ups** (omit if none)
- <in CONTEXT.md Notes, not done>
```

Then the README `## Next up` line.
