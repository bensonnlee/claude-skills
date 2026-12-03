# Implement a plan folder

Read [format.md](format.md) first. Plan edits follow [update.md](update.md).

The folder is the contract. You dispatch subagents, run checks and keep the folder current; you write no implementation code. This mode is the user's ask to commit. Never push.

The user hears from you twice: one question batch before the run, one report after. Front-load every question you can see; back-load every one you can't.

Keep your own context small. You hold the README, CONTEXT.md and short replies; subagents hold phase files, diffs and review output. You read `git diff --stat`, never the full diff. Every subagent reply is 10 lines at most unless a step says otherwise.

Per phase: build, verify, commit. Simplify, review, and docs run once at the end over the whole feature; a plan that wants them sooner writes a checkpoint phase.

## Preflight

1. Read README.md and CONTEXT.md. Up to 8 unchecked phases → read them too. More → one subagent reads them and returns, per phase, its **Needs first** and anything on step 3's list, nothing else.
2. Fresh session: if this one wrote the plan or holds other work, open step 4's batch by recommending `/clear`, then `/phasify implement <slug>`.
   Ground check: tree clean (`git status`) — dirty stops here, say what's in it; note the branch and start commit (`git rev-parse HEAD`); run the repo's tests once on the untouched tree to record pre-existing failures. Name those failures in every brief, so no subagent investigates or re-reports them.
3. Collect everything that would make an unattended run stop. The plan already had its "Ask before writing" pass, so look for what changed since and what only a run reveals:
   - CONTEXT.md `## Open questions`.
   - A step that names a choice without making it; a "Done when" no command or code read can check.
   - Anything outside this repo or machine: other repo, credential, running service, device, data only the user has.
   - Commands the run needs (tests, migrations, `git commit`, subagents) that the permission mode would prompt for.
4. One numbered batch: questions (closed, recommend one), then assumptions, then what the user must provide or allow. State the branch and "one unpushed commit per phase, plus one wrap-up commit". Stop and wait. Nothing found → one line, start.
5. Fold answers into the files (update.md). Subagents read files, not chat.

## Per phase

Re-read the README; take the first unchecked phase (hand-ticked boxes skip; interrupted runs resume).

1. **Build** — builder subagent, briefed per the `implement` skill's steps 2–3 (caliber, brief contents, drift protocol, status line). Caliber: sonnet unless the phase has 5+ non-trivial files or concurrency; `implement`'s "when in doubt, go up a tier" does not apply. The phase file is the approved scope, CONTEXT.md the conventions: give both paths, the builder reads them; paste neither. No user questions; a non-mechanical plan change is `BLOCKED`. Tests while building: the phase's "Done when" and those covering the files it touches, not the full suite. Reply replaces the `implement` skill's report: status line, files changed, checks run, what it did not try, deviations; anything longer goes in CONTEXT.md `## Notes`. Every file in `git diff --stat` belongs to the phase.
2. **Verify** — a fresh opus subagent, not the builder, per the `implement` skill's step 4: read the diff against the phase file, run every "Done when", re-run the builder's claimed checks, and where the phase changes behaviour use the product on the paths the builder said it did not try and the edge states. Tests: the phase's "Done when" and those covering the files it touched; the full suite runs at preflight and wrap-up only.
   When using the product is the slow part (a simulator or device, a walk through several screens), split it into two fresh opus subagents at once: a **Reader** that only reads the diff against the phase file (no build, no tests, no running the product) and a **Runner** that does the rest.

   A verifier replies `PASS` or every failure in one list, any length, each marked `BLOCKER` (the product behaves wrongly, a "Done when" fails, a required test is missing or can't fail) or `NIT` (docs, comments, naming, evidence to retake: nothing in how the product behaves). Spot-check the cheapest "Done when" yourself, reading only that section of the phase file.
   - Blockers → the same builder (SendMessage) fixes every item, nits included. Then the verifier that raised each blocker (SendMessage) re-checks its own items and the repair's diff, nothing else. Max 2 rounds, still blocked → stop.
   - Only nits → the same builder fixes them; no re-check.
3. **Review** — only when the phase is a checkpoint that asks for one; otherwise it waits for the wrap-up. Subagent: load `code-review --fix` on the uncommitted diff: `low` if the build ran at haiku/sonnet caliber on ≤4 files, else `medium`. Reply: level, finding count, files touched. Note level and finding count. Re-run every "Done when"; failure → one repair round, fresh subagent, failing output pasted. Still failing → stop.
4. **Record** — tick README, update `## Next up`. Follow-ups → CONTEXT.md `## Notes`, named to a phase. A deviation later phases must know → dated `## Decisions` line, affected phase files edited as if always planned. Then prune CONTEXT.md to format.md's limits: delete `## Decisions` and `## Notes` lines no unbuilt phase needs. Keep follow-ups that are not done: the report lists them.
5. **Commit** — stage the phase's files and plan-folder edits by explicit path. One Conventional Commits message in `finalize`'s format, no trailer. No sync-docs here. Confirm `git log -1 --stat`.

## Wrap-up

Runs once after the last phase, over everything since the start commit. Skip if the run stopped or built nothing.

1. **Simplify** — subagent: load `simplify` on `git diff <start>..HEAD`; the tests covering what it changes must still pass; report the files changed.
2. **Review** — subagent: load `code-review --fix` on `<start>..HEAD` plus the uncommitted simplify changes, `medium`. Reply: finding count, files touched. Note finding count.
3. **Check** — run the full test suite and compare with the preflight failures; re-run the "Done when" only of phases whose files simplify or review changed. Failure → one repair round, fresh subagent, failing output pasted. Still failing → stop.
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

**Needs you**
- <each back-loaded question, blocked phase, sync-docs choice, open ◆ in CONTEXT.md Assumptions>

| Phase | Commit | Review | Notes |
|---|---|---|---|
| 00 — <name> | <hash> <subject> | low, 0 findings | — |
| 01 — <name> | <hash> <subject> | wrap-up | renamed `x`→`y`, phase 03 updated |
| 02 — <name> | skipped | — | needs: <question> |
| Wrap-up | <hash> <subject> | medium, 2 fixed | simplify: <what changed> |

**Follow-ups** (omit if none)
- <in CONTEXT.md Notes, not done>
```

Then the README `## Next up` line.

If the user then asks to push: push to `feat/<slug>`, or `fix/<slug>` when the plan is a bug fix, never the worktree's own branch name.
