# Imagery and icons

## Art direction
- One treatment site-wide: same light direction, grade, background family, crop logic, radius. Mixed styles read cheap.
- Real photos of the product, people, facility, process. No stock "team in bright office", no AI illustration, 3D blobs, or doodles. If no good photo exists, use none and leave a clearly marked placeholder.
- Fixed ratio per role: hero 16:9/21:9 (mobile 4:5 or 1:1 via `<picture>` art direction) · product grid 1:1 or 4:5 · editorial 3:2. `aspect-ratio` + `object-fit:cover` + `object-position` on the subject.

## Product shots
- Seamless background (white or one brand neutral), same angle and focal length, same shadow, generous negative space.
- ~70% clean product / 30% in-use lifestyle, each with its own consistent rules.
- Show packaging front as sold, plus the product out of the package.

## Food
- Soft natural side/back light, warm grade, shallow depth of field.
- Overhead for bowls/flat plates; 30–45° for tall or layered.
- Visible steam and texture, consistent props and surface. No flash.

## Text on images
- Overlay ~40% dark or 0→60% gradient; verify 4.5:1. Don't bury images under near-opaque overlays.

## Icons
- One set, one stroke width, or no icons. Never emoji as icons.
- 16 inline · 20 in buttons · 24 standalone · 32–48 feature.
- Decorative SVG `aria-hidden="true"`.

## Polish
- 1px ~10% outline on images sitting on same-colored backgrounds.
- Real screenshots/photos, never redrawn device frames.
