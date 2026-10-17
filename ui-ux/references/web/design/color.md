# Color

## System
- Build 9–11 shades per hue (50–950) in OKLCH: hue fixed, lightness stepped evenly, chroma reduced at extremes.
- Roles: 50 tint bg · 100 hover bg · 200 borders · 300–400 icons · 500–600 buttons/links · 700 pressed · 800–900 text on tint.
- Need ~8–10 neutrals + primary shades + semantic (success/warn/error). Never pick colors ad hoc.
- Proportion 60/30/10: neutral surface / secondary (text, bands, cards) / accent. Saturated brand color only on actions, links, active, status.

## Neutrals
- Never pure gray, #000, or #FFF surfaces. Tint neutrals toward brand hue, chroma 0.005–0.02 (warm for food/lifestyle, cool for tech).
- Body text near-black, ~L 20–25%.

## Hierarchy
- De-emphasize with color/weight before size: primary ~gray-900, secondary gray-600, meta gray-500.
- On colored backgrounds, secondary text = same hue at lower contrast, never gray.

## Contrast
- Text 4.5:1; large text (≥24px or ≥18.66px bold) and UI borders/icons 3:1.
- On white: gray-600+ for text. White text on primary-600+, not 400.
- Shades ≥5 steps apart ≈ 4.5:1 in a uniform OKLCH scale — still verify.
- Never color alone for meaning.

## Dark mode (only if wanted)
- Base #121212–#1C1C1E tinted 2–5% to brand. Elevation by lightening (+3/+6/+8/+11% L), not shadows.
- Text alpha 87/60/38%. Borders white 6–12%. Accents desaturated or lightened 15–25%.
- Images `brightness(.85–.9)`. Re-check contrast; don't invert.

```css
:root{--h:60;
 --gray-50:oklch(98.5% .006 var(--h));--gray-200:oklch(92% .01 var(--h));
 --gray-600:oklch(45% .016 var(--h));--gray-900:oklch(21% .02 var(--h));
 --brand-600:oklch(52% .17 var(--h));--brand-700:oklch(45% .15 var(--h));
 --bg:var(--gray-50);--fg:var(--gray-900);--muted:var(--gray-600);
 --border:var(--gray-200);--accent:var(--brand-600);}
```
