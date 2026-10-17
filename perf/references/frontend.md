# Frontend

## Core Web Vitals (targets at p75)

| Metric | Target | Typical cause | Fix |
|---|---|---|---|
| TTFB | ≤ 0.8 s | server buffers whole HTML, redirects, cold origin | stream `<head>` early, `103 Early Hints`, CDN, remove redirects |
| LCP | ≤ 2.5 s | lazy-loaded hero, hero in CSS/JS, blocking scripts | `<img fetchpriority="high">`, `<link rel="preload" as="image">`, `defer`/`async` |
| INP | ≤ 200 ms | heavy event handlers, long tasks | paint first, defer rest, chunk < 50 ms |
| CLS | ≤ 0.1 | unsized media, late-injected content, font swap | explicit dimensions, reserved space, `font-display: optional` |

## Loading and bundles

- **`loading="lazy"` on the hero/LCP image** → eager + `fetchpriority="high"`; lazy only below the fold.
- **Hero image only as CSS `background-image` or set via JS** → `<img>` in HTML or `<link rel="preload" as="image">`.
- **Sync `<script>` in `<head>`** → `defer` (ordered) or `async`; third-party scripts always async/defer.
- **Large blocking CSS** → inline critical CSS, load the rest async; remove unused CSS.
- **Monolithic JS bundle** → route/component `import()`; long-cached vendor chunk; tree-shake; check with bundle analyzer.
- **Polyfills/legacy transpile for all browsers** → modern target, differential serving.
- **`preconnect` to many origins** → 1–3 critical origins (`crossorigin` for fonts), `dns-prefetch` the rest; unused connections close at ~10 s.
- **No `Cache-Control` / unfingerprinted assets** → see caching.md HTTP section; `immutable` on hashed assets.
- **Uncompressed text assets** → Brotli.

## Images and fonts

- **Unsized `<img>`/`<video>`** → `width`/`height` or `aspect-ratio`.
- **Single large image for all viewports** → `srcset` + `sizes`, AVIF/WebP, correct dimensions.
- **Icon fonts / SVG sprites loaded eagerly** → inline critical SVGs.
- **`font-display: block` or default** → `optional` (no layout shift) or `swap` + `size-adjust`/metric overrides; `preload` the primary font; subset.
- **Fonts from third-party CSS** → self-host.

## Long tasks and INP

- **Task > 50 ms on the main thread** → chunk with `scheduler.yield()` / `setTimeout(0)` / `requestIdleCallback`; move to Web Worker.
- **Expensive work in input/click handler before paint** → update UI state, then `requestAnimationFrame` → `setTimeout` for the rest.
- **Style/layout changes in scroll or resize handlers** → debounce to the next `requestAnimationFrame`; passive listeners.
- **Large `JSON.parse`/hydration on load** → defer, stream, or split.

## Layout and rendering

- **Interleaved layout reads (`offsetWidth`, `getBoundingClientRect`) and style writes in a loop** → batch all reads, then all writes.
- **Animating `top`/`left`/`width`/`height`** → `transform`/`opacity`; `will-change` sparingly.
- **DOM > ~800 nodes or 1,400+ total** → virtualize lists; `content-visibility: auto`; paginate.
- **Content injected above existing content** (banners, ads) → reserve space with `min-height`; skeletons.
- **Deep CSS selectors / universal selectors on large DOM** → flat class selectors.

## React

- **Inline object/array/arrow props passed to `memo` children** → a single always-new prop defeats memo; hoist or `useMemo`/`useCallback`, prefer primitives.
- **Blanket `React.memo` everywhere** → memo only measured-hot components; `useMemo` only when compute ≥ ~1 ms.
- **State derived in `useEffect` + `setState`** → compute during render (or `useMemo`); effect chains cause wasted renders.
- **`key={index}` / `key={Math.random()}`** → stable IDs; index keys recreate DOM and lose input state on reorder.
- **Context holding frequently changing values** → split contexts; put volatile state low in the tree or in a store with selectors.
- **Whole list re-rendering on one item change** → memoized row components with stable props; normalized state.
- **Rendering every row** → virtualize (`react-window`, `@tanstack/react-virtual`).
- **Fetch in `useEffect` per component** → data layer with dedupe/cache (TanStack Query, SWR, RSC).
- **Heavy computation on every render** → `useMemo`, or move to worker; `useDeferredValue`/`useTransition` for non-urgent updates.

## Next.js server/client boundaries

- **`'use client'` on layouts or page roots** → push it to leaves; server components by default.
- **Large client-only library imported in a server-rendered tree** → `next/dynamic` with `ssr: false` where appropriate.
- **Sequential `await` of independent data in a server component** → `Promise.all`; stream with `Suspense` boundaries.
- **`<img>` instead of `next/image`**, unoptimized fonts → `next/image`, `next/font` (self-hosted, no layout shift).
- **Client fetching data the server already had** → pass as props or fetch in RSC; avoid waterfalls.
- **Missing `loading.tsx`/Suspense** → users wait for the slowest fetch.

## Mobile main-thread rules

| Platform | Rule |
|---|---|
| Android | frame budget 16 / 11 / 8 ms (60 / 90 / 120 fps); frozen frame > 700 ms; ANR > 5 s; `onBindViewHolder` ≪ 1 ms; no I/O or inflation on main thread |
| iOS | < 100 ms per discrete interaction; < 5 ms main-thread work per frame; `Task {}` on `@MainActor` still runs on main — use `Task.detached` / nonisolated for CPU work |
| Both | decode images off-thread, size to the view; precompute layouts; avoid overdraw/nesting; avoid allocation in draw/bind |

## Review checklist

- [ ] LCP element not lazy-loaded, has high fetch priority, and is in HTML?
- [ ] All scripts `defer`/`async`; critical CSS small; no render-blocking third parties?
- [ ] Images/video sized (or `aspect-ratio`) and responsive; fonts `optional`/`swap` with preload?
- [ ] No handler or task over 50 ms; heavy work deferred past paint or in a worker?
- [ ] No read/write layout interleaving in loops; animations via `transform`/`opacity`?
- [ ] Long lists virtualized; DOM size bounded?
- [ ] React: stable keys, no inline-object props into memo'd children, no derived-state effects?
- [ ] Next.js: `'use client'` at leaves; independent server fetches parallel; Suspense/streaming present?
- [ ] Code split by route; vendor chunk long-cached; bundle size checked?
- [ ] Mobile: no I/O, image decode, or allocation on the main thread in bind/draw?
