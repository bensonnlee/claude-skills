# claude-skills

My [Claude Code](https://claude.com/claude-code) skills.

## Install

All of them, if `~/.claude/skills` doesn't exist yet:

```sh
git clone https://github.com/bensonnlee/claude-skills ~/.claude/skills
```

Or copy single skill folders into `~/.claude/skills/` (personal) or `.claude/skills/` (one project).

`global/CLAUDE.md` is my global instructions file. Claude Code reads it through a symlink:

```sh
ln -s skills/global/CLAUDE.md ~/.claude/CLAUDE.md
```

## Skills

Plan and build:

| Skill | What it does |
|---|---|
| `brainstorm` | Turns a fuzzy idea into a clear, minimal definition of what to build. |
| `clarify` | Turns a vague ticket into one batch of plain-language questions for its author. |
| `scope` | Resolves ambiguities, then writes a scope report with no open questions. Writes no code. |
| `implement` | Builds an approved scope with a subagent and reviews the result against it. |
| `phasify` | Writes a plan folder (one file per phase) for a big feature, updates it, or builds it phase by phase. |
| `parallel-plans` | Readies several unbuilt plan folders to be built at once: finds where they'd break each other and moves or edits phases so the merge is plain rebasing. |
| `retire-plan` | Moves what's still true from a finished plan folder into the real docs, then deletes it. |
| `merge-plans` | Puts several finished branches onto main one at a time: picks the order, rebases, resolves conflicts, tests, then the next. |
| `finalize` | Syncs docs, stages the finished work, and commits it with a Conventional Commits message. |

Quality:

| Skill | What it does |
|---|---|
| `code-quality` | Simplicity and quality rules for planning, writing, fixing, and reviewing code. |
| `perf` | Performance checklist: queries, caching, concurrency, network calls, rendering, hot loops. |
| `ui-ux` | Design mindset before building a user-facing surface, or a review of it after. |
| `session-audit` | Audits recent sessions for token waste, slow cycles, and skills that need updating. |
| `cpu-budget` | Gives the worker count a parallel job may use now (pytest `-n`, `make -j`), and a hook that refuses `pytest -n auto`. |

Docs and communication:

| Skill | What it does |
|---|---|
| `sync-docs` | Updates the docs to match the code changes. |
| `explain-changes` | Summarizes changes for the non-technical people who use the software. |
| `dumbify` | Rewrites the last message in plain English without dropping anything. |
| `diagram-design` | Draws a software diagram as self-contained HTML+SVG or PNG. |

A common path: `/brainstorm` → `/scope` → `/implement` → `/finalize`. For a big feature, `/phasify` replaces the middle two.

## License

[MIT](LICENSE)
