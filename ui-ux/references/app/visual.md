# Visual system, a11y, anti-patterns

## Tokens
- Semantic roles `{bg,text,border,icon}-{neutral,brand,success,warning,danger,info}`; light/dark swapped at root. No raw hex or arbitrary values in components. Don't pick a token because the color happens to match.
- Status = color + icon + text, always.
- Contrast: 4.5:1 text, 3:1 UI boundaries/states/focus rings. Re-verify in dark mode.

## Scale
- Spacing, 4 px base: 4/8/12/16/24/32/48/64. 2–4 within component, 8 related, 16 unrelated, 24 sub-sections, 32 sections.
- Type: 14/20 body, 12/16 caption, headings 16/20/24/28/32 at 600. Sentence case. 40–80 char measure. Hierarchy via weight/color before size.
- Controls 32–40 px tall desktop, ≥24×24 minimum, 44 px touch. Icon-only buttons: tooltip + accessible label.
- One filled primary per view; secondary outlined; tertiary text.
- Prefer spacing/background shifts over borders; kept borders 1 px light gray. One light source; layered hue-tinted shadows, 3–5 tiers. No gray text on colored backgrounds.

## Dark mode
Second token set, not inverted colors. ~#121212 base, elevation via lighter surfaces (no shadows), desaturated accents, `color-scheme: dark`, blocking inline theme script in `<head>`.

## Motion
70–150 ms hover/toggle/fade, 240 ms dropdowns/toasts, ≤400 ms panels, 700 ms backdrop only. Easing `cubic-bezier(0.2, 0, 0.38, 0.9)`. Animate `transform`/`opacity` only. Honor `prefers-reduced-motion` (spinners exempt).

## A11y
- 2 px `:focus-visible` ring at 3:1, never clipped; `scroll-margin-top` under sticky headers.
- Drag needs a single-pointer alternative. No cognitive-test logins.
- Native `<button>`, `<select>`, `<dialog>` first. React Aria for complex widgets (grids, date pickers) or contractual WCAG; Radix/shadcn fine for common components.
- Semantic HTML; `aria-live` for async status.

## Forbidden
Gradient heroes/buttons, glassmorphism, Inter-by-default without reason, equal-weight card grids, card-in-card, bento grids, oversized centered headlines in app screens, hover bounce, fade-up on scroll, emoji as icons, off-scale spacing/colors, confirm dialogs on routine actions.
