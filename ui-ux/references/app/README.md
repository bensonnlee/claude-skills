# Business UI/UX

Business UI is judged on task speed, error rate, and preserved user habits — not whitespace. Lower density, more clicks, removed shortcuts, and no revert path are bugs.

**First decide the audience.** Trained daily operator → dense, 14 px body, on-blur validation, keyboard-complete. Occasional/public user → one thing per page, larger type, submit-only validation.

## Always

- Compact, keyboard-complete, undo-first, token-locked.
- Follow platform conventions: search top-right, primary button right in dialogs, Esc closes, Cmd/Ctrl+K palette.
- Recognition over recall: searchable selects, autocomplete, recents — no free-text IDs.
- Persist per user: filters, sort, columns, density, sidebar state, last-used params. Role presets before free customization.
- Never remove a shortcut or action path without a replacement. Feature-flag UI changes; keep a revert path.
- Sentence case everywhere. Buttons = verb + noun ("Create project"). No "please/sorry/oops/successfully". Error = what happened + how to fix.

## Load only what applies (paths relative to this folder)

| Working on | Read |
|---|---|
| Loading, async, toasts, errors, timing | `feedback.md` |
| Data tables, lists, grids | `tables.md` |
| Forms, inputs, validation | `forms.md` |
| Delete/confirm, modals, undo | `dialogs.md` |
| App shell, nav, filters, search, shortcuts, empty states, multi-tenant | `navigation.md` |
| Dashboards, charts, KPIs | `dashboards.md` |
| Tokens, color, spacing, type, dark mode, motion, a11y, anti-patterns | `visual.md` |
| AI/copilot features | `ai-features.md` |
