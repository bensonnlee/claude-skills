# Feedback, loading, timing

| Wait | Do |
|---|---|
| ≤100 ms | Hover, select, toggle, client sort — instant |
| ≤400 ms | Target for all feedback |
| ≤1 s | CRUD limit; past it, show busy indicator |
| 2–10 s | Spinner |
| >10 s | Percent or "n of N" + cancel; background job list with retry/cancel |

- Skeletons: first loads of tables/cards/lists only, sized to final layout, slow left→right shimmer. Never for buttons, toasts, menus, modals.
- Spinners: user-initiated actions. Show any loader only after ~1 s.
- Refresh: keep stale data visible, show last-updated time.
- Web vitals: LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1. Reserve dimensions; never insert above existing content.

## Toasts

- Success/neutral only. **Never errors.**
- One fixed corner, ≤3 lines, 4–7 s, pause on hover, `role="status"`, never steals focus.
- Errors needing action → persistent inline alert or banner. Never auto-dismiss.
- `role="alert"` only for urgent.

## Optimistic UI

Only for reversible, high-success mutations (toggle, reorder, archive) with rollback + persistent error. Never destructive or financial.
