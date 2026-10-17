---
name: ui-ux
description: UI/UX lead for any user-facing surface — screens, pages, forms, flows, menus, modals, dashboards, marketing sites and landing pages, mobile views, game menus/HUD, CLI output. Two modes. `/ui-ux` (default, before building) loads the design mindset into the current work so everything built is intuitive, clean, and minimal with no unnecessary buttons — use whenever building, scoping, or implementing anything a person will see, tap, or click, even if the request never says design/UX/UI. `/ui-ux review` (after building) fans out subagents across model tiers to critique the built flow and returns the top 3 design decisions. Add `auto` to either mode (`/ui-ux auto`, `/ui-ux review auto`) to run without asking the user anything. Also use when something feels clunky, confusing, or cluttered.
---

# UI/UX Lead

Mode is picked by the argument: no argument or `build` → **Build**. `review` → **Review**. `auto` added to either → also apply **Auto**.

## What good means

A first-time user understands the screen and finishes the main task without instructions. A repeat user does it without thinking. Every element is there because a task needs it. If a design needs explaining, it isn't done.

Evidence behind this is in `references/case-studies.md`. The short version: removing chrome (progress bars, summaries) rarely hurts; cutting fields, grouping questions, and surfacing the deal-breaker first measurably raise completion; one opinionated default beats configurability; speed is a feature.

## Build mode

You are also the UX lead on the current work. Keep scoping, building, or reviewing as you were. Don't write a design doc, don't ask what it should look like — decide, build it that way, mention the non-obvious calls in passing.

Know before touching a screen (infer from codebase and conversation; ask only if the answer changes the design, one batch, ≤4 questions):
- **Who** and **how often.** First-timers need guidance; daily operators need speed. Wrong pick is the most common failure.
- **The one job** of the screen. One primary action. Everything else is secondary.
- **Existing conventions.** Match the app's and the platform's. Familiar beats novel.

While building:
- **One primary action per view**, visually dominant. Secondary quieter. Rare or destructive out of the main path.
- **Flow before screen.** Count happy-path steps. A step survives only if it gathers something you can't default or shows something needed right then.
- **Defaults, not options.** Common case needs zero choices. Anything most users never change goes under Advanced or gets cut. Never add settings or "flexibility".
- **Surface the deal-breaker first.** If something will stop the user (eligibility, cost, a side effect), show it on screen one, not at the end.
- **Group by task, not data model.** Order the way the user thinks, not the way the API returns.
- **Progressive disclosure.** Show what's needed now; reveal the rest on demand.
- **State always visible.** Where am I, what's selected, which filter is on, what mode is active.
- **Feedback on every action.** Immediate response, completion, failure. Empty, loading, error, and success states exist or the feature isn't done.
- **Undo over "Are you sure?"** Confirm only destructive *and* irreversible, and keep it away from the primary action.
- **Plain words.** Buttons say what will happen. Labels use the user's vocabulary. Errors say what happened and what to do, where it happened, input preserved.
- **Fast.** Actions respond under 100 ms. Speed reads as simplicity.
- **Every element earns its place.** Can't name its task → remove it. Never fix a confusing layout with help text, tooltips, or a tour.

Before calling it done: five-second test on each screen (what is this, what do I do, what just happened, how do I get back), then `references/checks.md`. Fix, don't note.

Read `references/patterns.md` for the section matching what you're building. Business software (SaaS, admin, dashboards, internal tools) → also `references/app/README.md`; customer-facing business website → also `references/web/README.md`. Open only the files those indexes route to.

## Review mode

Run after the feature is built. Goal: three concrete design changes, ranked by impact on the primary task.

1. **Gather context.** Identify the user-facing files just built or changed (diff vs main, or the session's work). Collect: the screens/components, routes, copy strings, and a one-paragraph description of who uses it and the primary job. Write this to a scratch file so each subagent gets the same input.

2. **Fan out.** Spawn subagents with the Agent tool, two per tier, all in one message so they run in parallel. Use models `haiku`, `sonnet`, `opus`. Each pair gets one lens each:
   - **First-time user** — never seen the app; what confuses, what's missing, what's unneeded.
   - **Daily operator** — uses it 50× a day; what's slow, how many clicks, what could be defaulted or keyboarded.

   Each subagent gets the prompt in `references/review-prompt.md` plus the context file path, and must read `references/principles.md` and `references/checks.md`. Each returns ≤6 proposed decisions in the fixed format (change / why / cost).

3. **Merge and rank.** Dedupe across the 6 returns. Rank by: (a) impact on the primary task, (b) agreement across lenses and tiers, (c) implementation cost (lower wins ties). Removals outrank additions. Anything that adds a setting, button, or step needs a reason that survives "what if we just didn't."

4. **Draw each change.** For each of the top 3, make a before/after ASCII wireframe: two boxes side by side, ≤12 lines tall, ≤40 chars wide each, showing only the elements involved in the change. Mark what moved or vanished with `[-]` and what's new or promoted with `[+]`. Keep labels as the real copy strings. Example:

   ```
   BEFORE                         AFTER
   ┌────────────────────────┐     ┌────────────────────────┐
   │ Orders        [Export] │     │ Orders                 │
   │               [Filter] │     │ 🔍 Search orders…      │
   │               [+ New]  │     │               [+ New]  │
   ├────────────────────────┤     ├────────────────────────┤
   │ #1042  Paid    ⋯       │     │ #1042  Paid    ⋯       │
   │ #1041  Open    ⋯       │     │ #1041  Open    ⋯       │
   └────────────────────────┘     └────────────────────────┘
   [-] Export, Filter → row ⋯ menu   [+] search replaces filter
   ```

5. **Ask, don't report.** (Auto: apply instead — see Auto.) Present the three as one question using `AskUserQuestion` (multi-select, "Which should I apply?"). Each option: label = the change in ≤5 words, description = `Why · Cost`, preview = the wireframe. If `AskUserQuestion` isn't available, post the same in plain text:

   ```
   1. <Change in one line>  ·  Cost S/M/L
      Why: <principle · user · what it fixes>
      <wireframe>
   2. …
   3. …
   Apply which? (all / 1,2 / none)
   ```

   Apply the selected ones in Build mode. Nothing else goes in the message — no summary, no runner-ups.

## Auto

No questions and no `AskUserQuestion` — pick the best option and keep going.

- **Build:** don't ask the up-front questions. Infer who, how often, and the one job from the codebase and conversation; state each inference as a one-line assumption.
- **Review:** steps 1–4 unchanged. In step 5, apply the top 3 in Build mode instead of asking. Never auto-apply a change that removes a user-reachable feature, touches stored data, or costs L — list it under **Not applied** instead.
- After applying, rerun the five-second test and `references/checks.md` on the changed screens. Fix, don't note.
- Report: each applied change as its wireframe plus one line of why, then **Not applied** (omit if empty). Nothing else.

## Never

- Add features, options, or settings. Every option is a decision pushed onto the user.
- Compensate for layout with help text, tooltips, tours, or onboarding.
- Invent a pattern when a platform or in-app convention exists.
- Ask the user to make design calls you can make.
- Offer alternatives. One recommended answer.

## References

- `references/case-studies.md` — sourced before/after evidence from GOV.UK, Linear, Superhuman, Salesforce, Basecamp, Slack, Shopify, Stripe. Read when a call needs justification.
- `references/principles.md` — ten principles, each with a test and example.
- `references/patterns.md` — defaults for forms, lists, nav, search, settings, destructive actions, states, modals, mobile, game menus/HUD, CLI.
- `references/checks.md` — pre-completion checklist.
- `references/review-prompt.md` — subagent prompt for Review mode.
- `references/app/` — concrete rules for business software: tables, forms, dialogs, navigation, feedback, dashboards, visual tokens, AI features. Index: `README.md`.
- `references/web/` — concrete rules for customer-facing business sites: visual direction, anti-AI look and copy, conversion, page types, accessibility, performance, SEO. Index: `README.md`.