# Performance (Core Web Vitals, p75 field data)

Targets: LCP ≤2.5s · INP ≤200ms · CLS ≤0.1. TTFB <800ms.

## LCP / images
- Hero as `<img>` in server HTML (not CSS background, not JS-injected). `fetchpriority="high"`, never lazy.
- CSS/JS hero → `<link rel="preload" as="image" imagesrcset imagesizes fetchpriority="high">`.
- `<picture>`: AVIF → WebP → JPEG. WebP q≈75–80. Strip EXIF. Hero ≤~150KB; investigate any image >200KB.
- `srcset` widths (400–2000w) + accurate `sizes`. Same ratio across variants.
- SVG for logos/icons. Below-fold images/iframes `loading="lazy"`.
- Scripts `defer`/`async`. Inline critical CSS (≤~14KB).
- CDN/edge HTML, Brotli, HTTP/2+. Keep bfcache eligible (no `no-store` on HTML, no `unload`).

## Fonts
- WOFF2 only, ≤2 families, prefer variable. Self-host; subset + `unicode-range`.
- Preload 1–2 critical fonts (`crossorigin`).
- `font-display: swap` (text first) or `optional` (zero shift).
- Tune fallback with `size-adjust`, `ascent-override`, `descent-override`.

## CLS
- `width`/`height` on every img/video + `img{max-width:100%;height:auto}`.
- `aspect-ratio` on iframes, maps, embeds. `min-height` on dynamic slots.
- Never insert banners above content; overlay cookie notices.
- Animate only transform/opacity.

## INP
- Break tasks >50ms (`await scheduler.yield()`, `setTimeout(0)` fallback).
- Less JS; audit third-party tags. DOM ≲1,500 nodes; `content-visibility:auto` on long off-screen sections.
- Immediate visual feedback, then heavy work.
