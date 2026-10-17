# SEO and metadata

## Every page
- `<meta charset="utf-8">`, `<meta name="viewport" content="width=device-width, initial-scale=1">`.
- `<title>` unique, ≲60 chars: "Topic – Brand".
- Meta description unique, ~140–160 chars, key info in first 120.
- `<link rel="canonical">` absolute HTTPS, self unless duplicate.
- Open Graph: og:title, og:description, og:type, og:url, og:site_name, og:locale, og:image 1200×630 absolute + og:image:alt; `twitter:card=summary_large_image`.
- Favicons: SVG + 32px PNG/ICO, 180px apple-touch-icon, manifest 192/512.
- Semantic HTML; text in HTML, never baked into images.
- URLs lowercase-hyphenated; HTTPS with 301s from http and www variants.
- robots.txt referencing XML sitemap (canonical URLs, lastmod).

## JSON-LD (must match visible content; link entities with @id)
- Home: `Organization` (name, legalName, url, logo ≥112px, description, address, telephone with country code, email, contactPoint, sameAs, foundingDate) + `WebSite`.
- Locations: `LocalBusiness` subtype per location — name, address required; geo, telephone, url, openingHoursSpecification, image. Must match Google Business Profile exactly.
- Products: `Product` — name, image (1:1, 4:3, 16:9), description, sku, gtin, brand, manufacturer → Organization; offers if sold. Never invent reviews/ratings.
- Recipes: `Recipe`. Deep pages: `BreadcrumbList`.

## Multilingual (if applicable)
- One URL per language (`/en/`, `/zh/`). No auto-redirect by IP/browser; visible switcher labeled in each language's own script.
- `hreflang` via one method, every page lists all versions incl. itself, reciprocal, absolute URLs; `x-default` fallback. Codes ISO 639-1 (+region): `zh-Hant`, `es-MX`, `en-GB`.
- Each version self-canonical. Matching `<html lang>`. Translate title, description, alt, og:locale, structured data — fully, not partially.
- Priority to translate: story, product names, prep steps, wholesale contact.
