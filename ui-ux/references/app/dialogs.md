# Destructive actions & dialogs

Pick the lowest rung that fits:

1. Reversible (archive, toggle, reorder) → **undo, no dialog**. Soft-delete + trash with retention. Undo toast persists until dismissed if consequential.
2. Restorable record → light confirm.
3. Irreversible, not catastrophic → confirm naming object, loss, ripple effects.
4. Permanent + catastrophic (workspace, database, account) → type exact resource name. Keep rare.

- Never confirm routine actions.
- Title names item + action ("Delete 'Q4 Planning'?"). Body: consequence + "can't be undone". Buttons are outcome verbs ("Delete" / "Cancel"). **Never Yes/No/OK.**
- Cancel left, danger primary right. Initial focus on Cancel, title, or first input — **never the destructive button**.
- One modal at a time, never nested. `role="dialog"` + `aria-labelledby`, focus trap, Esc closes, focus returns to trigger. Body scrolls; header/footer fixed.
- Danger styling only for destructive buttons, never primary CTA.
- No success modals. After create, link to the new item.
