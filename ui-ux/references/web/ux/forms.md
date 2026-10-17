# Forms

## Fields
- Contact: 3–5 fields. Remove low-value fields; keep ones that qualify the lead and say why they're asked.
- Single "Full name" field.
- Phone optional unless a callback is the point.
- Hide rarely used fields (address line 2, promo code) behind a link.
- Never ask for the same info twice.

## Layout
- One column. Visible label above each field; placeholder is never the label. No all-caps labels.
- Group short related fields on one row (City / State / ZIP).
- 2–3 options → radio buttons, not a dropdown.
- Mark required in text plus `required`. Narrow width (400–480px).
- `autocomplete` tokens (name, email, tel, organization, street-address, postal-code) and correct `inputmode`/`type`.

## Validation
- Inline on blur, never while typing (except fixed-length fields once complete).
- Clear the error on the keystroke that fixes it; checkmark on valid.
- Still validate on submit. Error text names the field and the fix, linked via `aria-describedby`, announced (`aria-live="polite"` or focus to summary).
- No CAPTCHA puzzles without an alternative. Allow paste.

## After submit
- Confirmation with what happens next and a timeframe ("We reply within 1 business day").
- Submit label = outcome ("Send inquiry", "Request samples").
