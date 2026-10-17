# Motion

- Default: static. One orchestrated page-load moment at most; otherwise animate only in response to the user.
- Content visible by default — never hidden until an animation runs.
- Durations: hover/focus 100–150ms · toggles 150–200 · dropdowns 200–250 · modals/drawers 250–400 · large moves 400–600. UI feedback ≤500ms. Exits 20–30% faster than entrances.
- Easing: standard `cubic-bezier(.2,0,0,1)`, enter `(.05,.7,.1,1)`, exit `(.3,0,.8,.15)`. `linear` only for spinners/progress. No bounce/elastic.
- Scroll reveals (if any): 8–24px translate + opacity, stagger 40–80ms, once. Not on every section.
- Animate only `transform` and `opacity`. For shadow changes, fade a pseudo-element.
- Transitions must be interruptible (CSS transitions, not keyframes, for state changes).
- Banned: count-up stats, marquees, pulsing "new/live" dots, blinking cursors, parallax by default, autoplay carousels.
- Anything auto-moving >5s needs pause. Nothing flashes >3×/s.

```css
:root{--dur-fast:150ms;--dur-med:250ms;--dur-slow:400ms;
 --ease:cubic-bezier(.2,0,0,1);--ease-in:cubic-bezier(.05,.7,.1,1);--ease-out:cubic-bezier(.3,0,.8,.15);}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{
 animation-duration:.01ms!important;animation-iteration-count:1!important;
 transition-duration:.01ms!important;scroll-behavior:auto!important;}}
```
