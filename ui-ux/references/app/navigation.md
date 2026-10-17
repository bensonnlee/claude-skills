# Navigation, filters, power users

## Shell
- Top header: brand, global search, user menu. Left sidebar: collapsible, **two levels max**, 1–2 word items, overlay below ~1200 px, state persisted.
- Page header: breadcrumbs → sentence-case H1 → right-aligned actions. Breadcrumbs only for ≥3 levels, hierarchy not history, `<nav aria-label="Breadcrumb">` + `aria-current="page"`.
- Chunk long menus into labeled groups; no hard cap at 7.

## Filters
- Placement: sidebar for page-wide, bar above a section, inline per component.
- Applied filters as chips with counts, visible even when collapsed. Per-filter + global Clear all. Filter state in URL.
- Live filter only if results return <1 s; else "Apply" button.
- Prevent zero results with per-option counts. On zero: "No matches" + Clear filter. No marketing CTA.
- Labels unambiguous alone ("High risk", not "High"). Search fields scoped ("Filter orders").

## Shortcuts & palette
- Shortcuts only for frequent actions; shown in menus/tooltips; Cmd↔Ctrl consistent; never bind C/V/A/P/Z/S; every shortcut action undoable. "?" opens cheat sheet. One-line "Tip: press X" after the slow path.
- Cmd/Ctrl+K: one input for actions, nav, records. Fuzzy match, grouped results, top-match row, scope pills, shortcut per row, stays open to chain, Esc closes. Complements visible nav.

## Empty states
- Heading states the condition, positive phrasing ("Start by adding…"), one primary action matching the create button, decorative image `alt=""`.
- Errors never styled as empty states.

## Multi-tenant
- Tenant name + distinct color/avatar on every screen. Switcher top-left, separate from profile. Identity, data, landing switch atomically.
- Permission denial → explanatory page naming who can grant access.
