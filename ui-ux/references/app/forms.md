# Forms

- **Cut fields first.** Only what the task needs. Optional fields behind expand link. Single "Full name". Prefill known data; never re-ask.
- Labels above, plain weight, sentence case, no colon. Helper text below label. Placeholder ≠ label.
- Single column. Side-by-side only for tightly related short fields. Widths from a ladder sized to content (80/160/240/320/560 px). Inputs 40 px tall, 24–32 px apart. >5 inputs → side panel or page, not dialog.
- Required: asterisk + legend, or "(optional)" on the minority. One convention per product.

## Validation

Enterprise:
- On blur after first interaction. At full length for fixed-length fields.
- Never while a first entry is being typed.
- Once in error: re-validate per keystroke, clear immediately when valid.
- Validate linked fields together. Always re-validate on submit + server.

Public/occasional: submit only.

Both:
- Never disable submit to signal errors (only post-submit to block duplicates).
- Parse leniently (strip spaces, hyphens, symbols; accept common date formats), output canonically. No restrictive masks.

## Errors

- Beside field: icon + text + red border, `aria-invalid`, `aria-describedby`.
- On submit: focused error summary at top, all values preserved, focus first invalid field.
- Message = what happened + how to fix ("Name must be 35 characters or less"). No "please/sorry/invalid/oops", no generic "required".
- Same error 3+ times in one attempt = design bug.

## Buttons & flow

- Primary left on full-page forms, right in dialogs/wizards. Task-specific label, never "Submit".
- Enter submits single-line; Cmd/Ctrl+Enter from anywhere.
- Wizards only for infrequent setup: step count visible, buttons named after destinations, save-and-resume, interdependent fields on one screen.
