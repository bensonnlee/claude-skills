# Layout, spacing, surfaces

## Spacing
- Scale (4px base): 4 8 12 16 24 32 48 64 96 128 160. Nothing off-scale.
- Proximity: gap inside a group ≤ ½ gap between groups. Heading closer to its content than to what's above (~1:2).
- Form: label→input 8, input→help 4, between fields 24.
- Sections: `clamp(64px,10vw,128px)` vertical; desktop 96–160. One rhythm; break it only deliberately.
- Start generous, then remove.
- Squint test: related items blur into one blob, sections into distinct bands.

## Grid and width
- Container 1120–1280px; text column ~65ch; media up to 1440 or full-bleed.
- Gutters `clamp(16px,5vw,32px)`.
- 12/8/4 columns, gaps 16–32.
- Asymmetric splits (7/5, 2:1) over 6/6. Alternate image side in feature rows.
- Narrow things stay narrow: forms 400–480px, cards don't stretch to fill.
- Intrinsic grids: `repeat(auto-fit, minmax(min(100%,280px),1fr))`. No horizontal scroll at 320px.
- Breakpoints content-driven; 640/768/1024/1280 as defaults.

## Alignment
- One strong left edge per section. Icons and labels share a vertical center.
- Center only hero headline, short intros, single CTAs.

## Actions
- One primary (filled) action per view. Secondary outline/subtle; tertiary text link.

## Surfaces
- Fewer borders: separate with space or a background shift first. If a border, 1px gray-200 or low-alpha.
- Choose edge OR shadow, not both.
- Radius scale: 4 inputs/tags · 8 buttons/cards · 12–16 large cards/modals · 9999 pills. Pick sharp/soft/round and hold it. Nested radius = outer − padding.
- One light source from top. Layered shadows (2–3 layers), tinted with background hue, opacity drops as elevation rises.
- No cards inside cards.

```css
:root{--shadow-c:30 30% 20%;
 --shadow-sm:0 1px 2px hsl(var(--shadow-c)/.08),0 1px 3px hsl(var(--shadow-c)/.12);
 --shadow-md:0 2px 4px hsl(var(--shadow-c)/.06),0 4px 8px hsl(var(--shadow-c)/.08),0 8px 16px hsl(var(--shadow-c)/.06);}
```
