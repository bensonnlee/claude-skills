# Typography

## Families
- Max 2: one display + one text face, clearly different in role. Or one family with optical/display sizes.
- Choose for the brand's character. Inter, Roboto, Open Sans, Lato, Geist, Space Grotesk, system stack are defaults — use only as a deliberate choice, never by reflex.
- Never pair two similar sans faces.

## Scale
- Body 16px min; 17–20px on marketing pages.
- One ratio: 1.2 dense UI, 1.25 marketing default, 1.333 editorial/dramatic.
- Or fixed steps: 12 14 16 18 20 24 30 36 48 60 72. No off-scale sizes.
- Hierarchy needs real jumps: hero ≥3× body where it earns it.
- Fluid: `clamp(minrem, interceptrem + slope*100vw, maxrem)` between ~360px and ~1280px viewports. rem bounds only (zoom must work).

## Measure and leading
- Line length 45–75ch, target ~60–66ch: `max-inline-size: 65ch` on p, li, figcaption. Hero subhead 40–50ch.
- Line-height falls as size grows: body 1.5–1.65 · h3–h4 1.25–1.35 · h1–h2 1.05–1.2 · display 1.0–1.1 · buttons 1–1.2.

## Tracking and weight
- Body 0. Caps labels +0.05–0.12em, 11–14px, weight 500–600, one line max.
- Headings ≥32px −0.01 to −0.02em; display ≥64px −0.02 to −0.04em. Never tighten small text.
- 2–3 weights per page. 400 body, 600 subheads/buttons, 700 headings. No 300 under 24px.
- Bold or italic, never both. Underline only links.

## Details
- `h1–h6 { text-wrap: balance }`, `p { text-wrap: pretty }`.
- `font-variant-numeric: tabular-nums` for prices, specs, tables.
- Curly quotes, real en/em dashes, real ellipsis.
- Paragraph spacing 0.75–1em (not also indents).
- Center only short text (≤3 lines). Body is left-aligned.
