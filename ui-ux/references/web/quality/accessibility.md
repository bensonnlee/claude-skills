# Accessibility (WCAG 2.2 AA)

## Contrast
- Text 4.5:1 · large text (≥24px, or ≥18.66px bold) 3:1 · borders, icons, focus rings 3:1.
- Links in body text need a non-color cue (underline).

## Targets and focus
- Pointer targets ≥24×24px (min); 44×44 for buttons, nav, mobile.
- Never `outline:none` without replacement: `:focus-visible` outline ≥2px, offset 2px, 3:1.
- Sticky headers/banners must not cover focused elements: `scroll-padding-top` = header height.
- Skip link first. Tab order = visual order; no `tabindex` >0.
- Modals: trap focus, Esc closes, focus returns to trigger.
- Drag-only interactions need a click/tap alternative.

## Structure
- `<html lang>`; `lang` on foreign-language passages.
- One `<h1>`; no skipped levels.
- Landmarks: header, nav (`aria-label`), one main, footer.
- Real `<button>` and `<a href>`; never clickable divs.
- Unique page `<title>`.

## Images
- Informative: alt says what it conveys, ≤125 chars, no "image of".
- Decorative: `alt=""`. Linked image: alt = destination.
- Decorative SVG `aria-hidden="true"`; meaningful SVG `role="img"` + `<title>`.

## Motion and media
- Honor `prefers-reduced-motion`. Auto-moving >5s needs pause. No flashes >3/s. Captions; no sound autoplay.

## Reflow
- No horizontal scroll at 320px. Works at 200% text zoom.
- Survives text-spacing overrides (no fixed-height text boxes).
- rem/em sizing. Never `user-scalable=no` or `maximum-scale=1`.
