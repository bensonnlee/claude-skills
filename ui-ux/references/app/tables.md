# Data tables

- Paginate at bottom with page-size selector past ~20–50 rows. No infinite scroll for goal-oriented data; virtual scroll only for logs/feeds.
- Text left, numbers right, `font-variant-numeric: tabular-nums`, fixed decimals. Header alignment follows column. **Never center.** Units in headers. En dash for empty cells.
- Row heights: 32 compact / 40 default / 48 comfortable. Header, toolbar, batch bar, pagination match row height. Never mix densities on a page.
- Sticky header + first column. `overflow:auto` wrapper with `tabindex="0"`.
- Selection: ~32 px checkbox column left, indeterminate header. Batch-action bar replaces toolbar on selection, disables row menus. Any bulk action is also a global action.
- Actions column far right, always visible. ≤2 inline icon actions, rest in overflow.
- One sort indicator, three states. Default sort = most recent or most-needing-action.
- Filters above table as removable chips, per-filter + global "Clear all". Filter resets to page 1.
- Inline edit (cursor on hover, save on blur/Enter) only for low-stakes cells. Side panel/modal/page for high-stakes.
- Column reorder/hide/resize ships with a reset.
- States: skeleton rows → first-use empty + create CTA → "No matches" + Clear filter. **Never show "No records" before the request resolves.** Errors are not empty states.
- Zebra striping off by default (clashes with hover/selected).
- A11y: `<caption>`, `scope`, `aria-sort`. Interactive grids: ARIA grid model — single tab stop, arrow keys, Home/End, `aria-rowcount`/`aria-rowindex` when virtualized.
