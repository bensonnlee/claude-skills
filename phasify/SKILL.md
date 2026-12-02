---
name: phasify
description: Plan folders for one feature — README checklist, one atomic phase file per step (00-, 01-, …), terse CONTEXT.md. Use on /phasify, "write this up", "break this into phases", "make a plan folder", or when a big feature was discussed and nothing durable is written. On "update the plan", "note that", "log this decision" edit the folder instead of starting over. On /phasify implement, "build the plan", "run the phases" build every unchecked phase unattended with subagents, one commit per phase plus a wrap-up commit.
---

# /phasify

Plan folder at `docs/plans/<slug>/`. Each phase is one thing that can be built, reviewed and tested alone. Read only the file for your mode.

| Mode | Trigger | Read |
|---|---|---|
| Create | `/phasify [<feature>]`, "write this up", "break this into phases" | [references/create.md](references/create.md) |
| Update | `/phasify update`, "note that", any change to an existing folder | [references/update.md](references/update.md) |
| Implement | `/phasify implement [<slug>] [<NN> \| <NN>-<NN>]`, "build the plan", "run the phases" | [references/implement.md](references/implement.md) |

- Create, no feature named, several discussed → ask which (one question).
- Implement, no slug → the folder created or edited in this conversation, else the one folder with unchecked phases; several → first preflight question.
- Implement, `<NN>` → that phase only; `<NN>-<NN>` → that range, inclusive. Neither → every unchecked phase.
