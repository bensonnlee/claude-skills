# Patterns — defaults for common UI

Use these unless a specific reason says otherwise. If you deviate, say why in passing.

Forms · Lists and tables · Navigation · Search and filters · Settings · Destructive actions · Empty, loading, error · Notifications · Modals · Mobile · Game menus and HUD · CLI

## Forms
- Single column.
- Label above the field, always visible. Placeholder is not a label.
- Required by default; mark the optional ones "(optional)".
- Group under short headings, ordered how the user thinks, not how the schema is.
- Validate on blur, not every keystroke, not only on submit.
- One primary button at the end, labeled with the outcome ("Create project"). Cancel as a text link beside it.
- Defaults: today, the user's name, last-used value, the only option if there's one.
- Over ~7 fields: cut fields first; split into steps second (with a step indicator — it won't hurt, but it won't help either).
- Hide questions until they apply. Ask about X only when the answer to Y makes X relevant.
- Guidance goes inside the form next to the field, never in a separate doc.
- Never clear the form on error. Never make the user re-enter anything.

## Lists and tables
- Show the fields needed to identify and pick an item. Details live on the item page.
- Row click opens the item. Row actions in a trailing "⋯" or on hover, not a column of buttons.
- Default sort = what users want first (recent, alphabetical, status); show which column.
- Paginate when users return to a place; infinite scroll for feeds.
- Bulk actions appear only on selection, as a bar near the selection.
- Under ~5 items: no search or filters. Under ~50: search only. Filters only for large lists with known slicing needs.
- The empty state is part of the list.

## Navigation
- ≤5 top-level destinations for tabs, ≤7 for a sidebar. More means the structure is wrong, not the nav.
- Current location always visible: highlighted item, page title, breadcrumb when deep.
- Back goes where the user came from and keeps scroll, filters, drafts.
- No hamburger on desktop. Bottom tabs on mobile for 3–5 destinations.
- Open to the last thing used, not a dashboard.
- Name destinations with nouns the user knows ("Orders"), not features ("Fulfillment Center").
- One Create / New button, same place everywhere.

## Search and filters
- Search box visible when search is a primary way to find things.
- Search as you type, short debounce, results in place.
- Applied filters as removable chips with "Clear all" and a result count.
- Remember filters within a session; reset on explicit action, not navigation.
- No results: say what was searched, offer the next step ("No orders match 'ABC' · Clear filters").

## Settings
- Grouped list, short headings. Label + current value visible. One-line description only if the label can't carry it.
- Toggle for on/off. Segmented or radio for 2–4 options. Dropdown for 5+.
- Auto-save per setting, or one Save for interdependent pages. Never both on one page.
- Dangerous settings at the bottom, visually separated.
- A setting that needs a paragraph shouldn't exist. Under-build settings on purpose.

## Destructive actions
- Reversible (archive, remove, delete-to-trash): do it, show "Undo" 5–8 s.
- Irreversible: dialog whose primary button names the action ("Delete 12 files") in the destructive color; highest stakes require typing the name.
- Keep destructive away from primary: not adjacent, not same size, not same color.
- Afterward, land on the parent list, not an empty page.

## Empty, loading, error
- **Empty (nothing yet):** what would be here + the one action to create it. "No projects yet · Create your first project".
- **Empty (filtered):** different message; offer to clear the filter.
- **Loading:** under ~300 ms show nothing; over that, a skeleton shaped like the content; long jobs get progress, estimate, cancel.
- **Error (page):** plain words, Retry, a way out; nav keeps working.
- **Error (field):** inline, under the field, specific, with the fix.

## Notifications
- Toast for confirming the user's own action ("Saved", "Sent to 3 people"); brief, auto-dismiss, Undo if applicable.
- Inline for anything requiring action. Toasts vanish; instructions shouldn't.
- Don't notify about what the user can already see.
- Badges only for things needing attention; clear when seen. Prefer none.
- Collapse parallel streams (mentions, DMs, system) into one inbox.

## Modals
- Only for a short task that must finish or cancel before continuing. >4 fields or needs reference to other content → page or side panel.
- Title = the task ("Rename project"). Primary = the outcome ("Rename"). Cancel = text button. Esc and outside click close (ask if unsaved input).
- Never stack modals.
- Prefill everything you already know (email, name, amount).
- Merge actions that always happen together (cancel + refund = one step). Many buttons → one Actions menu.

## Mobile
- Primary action in thumb reach: bottom of screen or bottom bar.
- Targets ≥44 pt, spaced so a miss doesn't hit something destructive.
- One task per screen; drill in, don't cram.
- Platform components and gestures (back swipe, pull to refresh, share sheet).
- Keyboard type matches the field. Autofill on.
- State changes explicit; there's no hover.

## Game menus and HUD
- HUD shows only what's needed to decide the next action right now. Fade what hasn't changed.
- Menus: one column, same confirm/back mapping everywhere, cursor starts on the likely choice (Resume, not Quit).
- Inventory: sort by what matters (value, newest, type), show count and capacity, one-button common actions (take all, equip).
- Co-op: each player's state readable by the other at a glance. Shared objectives shown once.
- Teach through play with prompts at the moment of need, not a text wall. A mechanic that needs a paragraph needs simplifying.
- Pause/settings/quit follow platform conventions.

## CLI
- Default output for humans: short, aligned, color where it helps. Machine output behind `--json`.
- Success quiet; errors loud and say what to do next.
- Progress for anything over ~2 s.
- Common invocation needs no flags. `--help` shows examples.
- Destructive commands need a flag or prompt and support `--dry-run`.