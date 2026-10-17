---
name: diagram-design
description: Draw a clean, unbranded software-engineering diagram (architecture, sequence, flowchart, state machine, ER/schema, class, deployment, dependency, swimlane, layers) as a single self-contained HTML+SVG file, or render it to PNG. Takes an optional output format first — `/diagram-design png <what>`, `html` (default), `both`.
disable-model-invocation: true
---

# SWE Diagram

Output one self-contained `.html` file with inline SVG. No external fonts, images, scripts, or CSS. Fixed neutral style — never ask about branding, colors, or themes.

## 0. Output format

First word of the arguments, if it is one of these; otherwise `html`:

| Arg | Deliver |
|---|---|
| `html` | the `.html` file |
| `png` | a `.png`; the `.html` is written to the scratchpad and not delivered |
| `both` | both, same basename, side by side |

The caller names the destination path; otherwise the current directory, basename = diagram slug.

### Rendering a PNG

Headless Chrome, 2x, window sized to the SVG viewBox plus the page padding (`viewBox` width + 64, height + 120 for the h1 and 2rem padding):

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=2 --window-size=W,H --screenshot=<out>.png <file>.html
```

Ignore `task_policy_set` lines on stderr. No Chrome → `rsvg-convert -z 2 <svg> -o <out>.png` on the SVG element saved alone (fonts fall back; acceptable). Open the PNG and check nothing is clipped before delivering.

## 1. Decide if a diagram is warranted

Draw only if a reader learns more from it than from a paragraph or table. Lists → bullets. Attribute comparisons → table. One box → a sentence.

## 2. Pick the type

| Showing | Type | Key conventions |
|---|---|---|
| Components + connections | **Architecture** | Group by tier/boundary. One flow direction (L→R or T→D). Dashed boundary rects for zones (max 3). |
| Time-ordered messages between actors | **Sequence** | Actors in a row on top, dashed lifelines, time flows down. Sync call: solid + filled head. Return: dashed + filled head. Async: dashed + open head. Branches use an `alt`/`opt`/`loop` frame (max 1, 2 regions, no nesting). Max 5 lifelines, 12 messages. |
| Decision logic | **Flowchart** | Shape = type: oval start/end, rect step, diamond decision (≤3 exits, every exit labeled), small dot merge. Top→down. |
| States + transitions | **State machine** | Rounded rects; filled dot start, ringed dot end. Label every transition `event [guard] / action`. Self-loops above the state. |
| Entities + cardinality | **ER** | Two-section box (name / fields in mono, `#` PK, `→` FK). Cardinality `1`, `N`, `0..1`, `1..*` at each line end. Max 8 entities. |
| Physical tables + column-level FKs | **DB schema** | Header `schema.table`, 24px column rows (name left, SQL type right, `PK`/`FK`/`UQ`/`NN` chips). FK lines run column-row to column-row, labeled `ON DELETE …`. Use `+ N more columns` instead of silently truncating. |
| Classes, inheritance, composition | **Class** | Box with name / attributes / operations compartments (omit empty ones), mono `+ name: Type`. Hollow triangle = extends (dashed = implements), filled diamond = composition, hollow diamond = aggregation, dashed open arrow = dependency. Multiplicity at both ends. Skip getters/setters. Max 7 classes. |
| Where software runs | **Deployment** | Zone (dashed rect) → host/pod node (type tag `POD`/`VM`/`MANAGED`) → artifact chip with version. Replica badge `x3` instead of N copies. Label paths with protocol:port. Max 3 zones, 6 nodes. |
| What depends on what | **Dependency graph** | Rank rows by depth, edges point down. Fan-in badge per node (`4 in`). Max 1 cycle, drawn dashed around the outside, labeled `CYCLE`. Max 9 nodes, 14 edges. |
| Cross-team process with handoffs | **Swimlane** | One lane per actor, labeled in margin. Each step in exactly one lane. Max 5 lanes. |
| Stacked abstraction levels | **Layers** | Full-width bands, 4–6 layers, equal heights, index tag left, name center-left, note right. |

If two types fit, pick the dominant axis. Over budget → split into overview + detail.

## 3. Style (fixed)

```
background #ffffff   ink #1f2937   muted #6b7280   hairline #d1d5db
node fill #ffffff    zone fill rgba(31,41,55,0.03)   accent #2563eb
sans: system-ui, -apple-system, 'Segoe UI', sans-serif
mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace
```

- 1px strokes, `rx=6` boxes, no shadows, no gradients, no fills beyond the above.
- Names in sans 12px/600. Technical sublabels (ports, types, URLs) in mono 9px muted. Arrow labels mono 8px uppercase, ≤14 chars.
- Accent on at most 2 elements (the focal node or the headline path). Everything else ink/muted.
- Node sizes and gaps on a 4px grid: widths 120/160/200/240, heights 48/56/64, gaps 24/32/40.
- Max 9 nodes, 12 arrows per diagram.

## 4. Connectors (non-negotiable)

1. **Orthogonal only.** Straight `<line>` only when endpoints share x or y; otherwise rounded elbows, `r=8`:
   `M x1,y1 H mid-8 Q mid,y1 mid,y1+8 V y2-8 Q mid,y2 mid+8,y2 H x2`
   Leave/enter each box perpendicular to the edge, ≥8px from a corner.
2. **Draw arrows before boxes.** Each box gets an opaque white rect under it so lines don't bleed through.
3. **Labels never sit on the line.** Opaque white mask rect behind the text, 6–10px clear of the stroke, beside vertical segments. A mask must not overlap a box drawn after it.
4. **No overlapping strokes.** Offset parallel routes ≥12px. At a crossing, hop the less important line: `H cx-8 a 8,8 0 0,1 16,0 H …`.
5. **Fan shared edges.** N connectors on one edge of length L attach at `L·k/(N+1)`, ≥12px apart.
6. **Never route behind a non-endpoint box.** Reroute.

Markers: define `arrow` (muted filled), `arrow-accent`, and `arrow-open` (async, `fill="none"`). Dashed `5,4` = optional/return/async.

Legend, if needed, is a horizontal strip below the diagram (add ~60px to viewBox height), never inside it.

## 5. Template

```html
<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TITLE</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:system-ui,-apple-system,'Segoe UI',sans-serif;background:#fff;color:#1f2937;padding:2rem}
h1{font-size:1.25rem;font-weight:600;margin-bottom:1rem}
.wrap{overflow-x:auto}
svg{display:block;width:100%;min-width:960px}
@media print{.wrap{overflow:visible}svg{min-width:0}}
</style></head><body>
<h1>TITLE</h1>
<div class="wrap">
<svg viewBox="0 0 960 600" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="SLUG-title SLUG-desc">
  <title id="SLUG-title">TITLE</title>
  <desc id="SLUG-desc">One sentence: what the diagram shows.</desc>
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0,8 3,0 6" fill="#6b7280"/></marker>
    <marker id="arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0,8 3,0 6" fill="#2563eb"/></marker>
    <marker id="arrow-open" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polyline points="0 0,8 3,0 6" fill="none" stroke="#6b7280" stroke-width="1.2"/></marker>
  </defs>
  <rect width="100%" height="100%" fill="#fff"/>
  <!-- zones → arrows → labels → nodes -->
</svg>
</div>
</body></html>
```

Node box:

```svg
<rect x="X" y="Y" width="W" height="H" rx="6" fill="#fff"/>
<rect x="X" y="Y" width="W" height="H" rx="6" fill="#fff" stroke="#1f2937" stroke-width="1"/>
<text x="CX" y="CY+2" text-anchor="middle" font-size="12" font-weight="600" fill="#1f2937">Name</text>
<text x="CX" y="CY+18" text-anchor="middle" font-size="9" fill="#6b7280" font-family="ui-monospace,Menlo,monospace">tech:port</text>
```

Arrow label (stroke at `Y`):

```svg
<rect x="MX-18" y="Y-20" width="36" height="12" rx="2" fill="#fff"/>
<text x="MX" y="Y-11" text-anchor="middle" font-size="8" fill="#6b7280" font-family="ui-monospace,Menlo,monospace" letter-spacing="0.06em">WRITE</text>
```

## 6. Before output

- Can any node/arrow/label be removed or merged? Do it.
- Within budget (9 nodes, 12 arrows, 2 accents)?
- All six connector rules hold? Arrows drawn before boxes?
- `<title>`/`<desc>` filled, IDs prefixed with the file slug?
- No external resources, no scripts, no shadows?
- Open the file (or render to PNG) and check nothing is clipped or overlapping.
