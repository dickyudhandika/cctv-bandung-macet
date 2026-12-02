# Location map picker
> A small Bandung Raya map card that opens on demand over the bottom-right of the grid: drop a pin or pick a district and the wall shows the cameras there, nearest first.

*Rev 2026-12-02 (`UI13`). Plan: [`../../9-archive/location-map-picker.md`](../../9-archive/location-map-picker.md). Tasks: `BACKEND14`, `UI11`, `UI12` (floating card, from [`I03`](../../1-ideas/I03-floating-map.md)), `UI13` (stronger frame, on-demand card, from [`I04`](../../1-ideas/I04-map-card-contrast-and-crop.md)).*

**Status:** done

---

## 1. What it is

A `280px`-wide map card that floats over the bottom-right corner of the tile grid when `[MAP]` is on. It draws the 30 Kota Bandung kecamatan, four dashed outer zones (`Lembang (KBB)`, `Padalarang (KBB)`, `Soreang (Kab.)`, `Cimahi`), eight landmark labels and all 524 geolocated cameras as 4 × 4 px squares. A visitor who knows where they are going but not the kecamatan name clicks that spot; the grid then shows the cameras within `2 km`, nearest first. A local can switch to `[AREA]` and click a district instead. `[NEAR ME]` does the same from the browser's location.

The map is on demand: every page load starts with it closed, so the grid shows all its tiles uncovered. The header `[MAP]` button opens it as a card at `>= 1024px` and as a full-height drawer over the grid below that; `[MAP]` again or `Esc` closes it. The grid keeps its full width either way: at `1280 × 800` with `6 × 6`, tiles are `203px` wide with the card open or closed, and the open card covers the bottom-right tiles until it is closed. It is drawn in the `terminal` look like the rest of the wall: monochrome tokens, 1px lines, square markers, no basemap, no third-party tiles. The card has a `border-strong` frame with 8px corner ticks so it reads as a separate surface over the tiles.

## 2. How it works

**Data.** `boot()` requests `/api/regions` alongside `/api/cams`. `prepCams()` parses each camera's string `lat`/`lng` into `latNum`/`lngNum`; `CCTV TPS Tegalega 03` has blank coordinates, so it is not on the map and never matches a pin. It stays reachable through `All` and `Tanpa lokasi`. If `/api/regions` fails, the panel shows `map unavailable` and every other control still works.

**Projection.** An equirectangular projection in kilometres: `x = (lng − minLng) · 111.32 · cos(midLat)` and `y = (maxLat − lat) · 110.574`, from the endpoint's `bounds`. One SVG unit is one kilometre, so the pin radius is a plain `<circle r="2">`. The frame is `33.1 × 32.4 km`.

**View.** Zoom and pan change only the SVG `viewBox`. At zoom 1 it fits the *drawn extent* — the bounding box of the region polygons, `30.9 × 30.2 km`, which sits about `1.1 km` inside the `bounds` frame on every side — with a 12px margin, and centres on it. On the desktop card the map view's height is derived from its width and that extent (`--map-ratio`, set from the data, `calc((100cqw − 24px) · ratio + 24px)`), so the drawing fills the view with a 12px band on all four sides and no letterbox. In the phone drawer the view still takes the drawer's full height and the drawing is centred in it. `+` and `−` zoom ×2 around the centre, the mouse wheel zooms around the cursor, `⟲` resets, and dragging pans. The zoom range is `1–16×` and the centre is clamped to the frame. Lines, dashes, labels and markers are rescaled on every zoom so they keep their pixel size: 1px strokes, `4 3` dashes, 11px labels and 4 × 4 px squares. A press that moves more than 4px is a pan, not a pick.

**Drawing.**

| Element | Style |
|---|---|
| Kecamatan polygon | `1px` `var(--color-border-strong)`; hover fills `var(--color-muted)`; the active one has a `var(--color-primary)` stroke on a `muted` fill and is drawn last. |
| Outer zone | `1px` dashed `var(--color-border-strong)`, under the city polygons. |
| Landmark | 11px uppercase `muted-foreground` with a background-colour halo. `PASTEUR` is end-anchored and `DAGO` start-anchored so they don't collide; `PADALARANG` is start-anchored so it is not clipped at the card's left edge; `CIMAHI` is lifted `0.7em` so it clears the end-anchored `PASTEUR` (4px gap at rest, no overlap when zoomed). |
| Live camera | Solid `primary` 4 × 4 `<rect>`. |
| Offline camera | Hollow: `background` fill with a 1px `muted-foreground` edge. |
| Under a filter | Matching cameras keep `primary`; the rest drop to `border`. |
| Pin | 1px `primary` crosshair plus a `foreground` radius ring. |

**Readouts.** Two lines sit under the map. The hover line names the nearest camera within 6px, with `[LIVE]`/`[OFFLINE]` and `+N` for the other cameras within 3px (the six Soreang cameras on one point read `+5`), or names the district with its `live / total` count. The status line (`role="status"`) shows the active filter (`PIN -6.9211, 107.6064 · 67 cams`, `AREA Coblong · 38 cams`, `CORRIDOR Tol Pasteur · 6 cams`) or a geolocation message.

**`[PIN]` (default).** A click anywhere, including on a marker or a polygon, sets `pin = {lat, lng}` and clears `corridor` and `region`. `applyFilter()` takes the pool (live-only plus search), keeps the cameras with coordinates, measures Haversine distance (R = 6371.0088 km), keeps those within `1 / 2 / 5 km` (default `2`), and sorts them nearest first, breaking ties by name. `#stat` reads `N shown within R km`. When nothing is in range the grid shows the corner-tick empty state, `no cameras within R km of the pin`, with up to two actions:

- `widen to 5 km`, shown while the radius is under `5 km`;
- `nearest 4`, which shows the four closest cameras at any distance, draws the ring at the fourth one's distance, and sets `#stat` to `4 nearest within 11 km`.

Changing the radius drops the `nearest` mode.

**`[NEAR ME]`.** Calls `navigator.geolocation.getCurrentPosition` (10 s timeout, 5 min cache). A fix inside the bounds plus `0.05°` (~5.5 km) drops the pin there. Every failure leaves an inline message and changes nothing else:

- outside the bounds: `you are 114 km from Bandung Raya · click the map instead`;
- permission denied: `location denied · click the map instead`;
- no API or no fix: `location unavailable · click the map instead`.

The request carries a token, and any manual pick or `[CLEAR]` invalidates it, so a slow fix never overrides a click.

**`[AREA]`.** A click on a polygon or outer zone sets `region` to its `name`, which matches `/api/cams` `kecamatan` and the `#kecamatan` options, and clears the corridor and the pin. Clicking the active region again clears it to `ALL`. A district with no cameras in the pool, for example all offline under `live only`, is not applied; the status line says `no live cameras in <name>` instead of showing an empty grid.

**One spatial filter.** A pin, a corridor chip and the `#kecamatan` select are mutually exclusive: setting one clears the other two (`reconcileFilters()` also clears the corridor and region whenever a pin is set). A corridor or kecamatan picked outside the map still shows on it, with its cameras in ink and its polygon outlined. `[CLEAR]` appears while any of the three is active and resets all of them. Search and `live only` still narrow whatever is active.

**Card state.** A head script sets `data-map="closed"` on `<html>` before first paint, at every width and on every load. Nothing is stored: the `[MAP]` button (`aria-pressed`, `false` at load) toggles the card for the current page only, and an old `localStorage["wall-map"]` value from an earlier build is ignored. Crossing `1024px` in either direction closes the card or drawer; it never opens on its own. `Esc` closes it at every width unless a tile is soloed. At `>= 1024px` the open card is `position:absolute; right:12px; bottom:12px` in `<main>`, `280px` wide, content-sized (`408px` tall: two tool rows, a `278 × 272` map view, the readout and the status line), with an opaque `background` fill, no radius, no shadow, and `z-index` above the tiles. Its frame is a 1px solid `border-strong` edge plus the design system's corner ticks: eight `border-strong` background gradients, `--tick: 8px`, the same recipe as `.empty`, drawn just inside the border so each corner reads as a 2px bracket. Below `1024px` the open panel is the unchanged drawer: `position:absolute` over the right of `<main>`, full height, `min(320px, 100%)` wide with a `border-strong` left edge, opaque, with no backdrop, shadow or corner ticks.

**Layout.** `<main>` is `position:relative`: `#grid` takes the full width with a 12px margin (8px under 700px) and scrolls inside itself. The card and the drawer are both absolutely positioned, so neither takes width from the grid. The card's right and bottom edges line up with the grid's 12px margin.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `index.html`: `#map-panel`, `#map-svg`, `[MAP]` `#map-toggle`, `[PIN]`/`[AREA]`, radius chips, `[NEAR ME]`, `[CLEAR]`, zoom group, `#map-readout`, `#map-status` | UI | Every control is a `<button>` with the shared `:focus-visible` ring. |
| `index.html`: `applyFilter()` pin branch, `emptyState()`, sync in the chip and select handlers | UI | `#stat` copy: `N shown within R km` / `N nearest within X km`. |
| `GET /api/regions` | BACKEND | [`../region-map/feature.md`](../region-map/feature.md). |
| `GET /api/cams`: `lat`, `lng`, `live`, `kecamatan`, `corridors` | BACKEND | Unchanged; `lat`/`lng` arrive as strings. |

## 4. Decisions

- **Pin first, area second, one toggle.** Visitors know a place, not a kecamatan (plan Q1).
- **Inline SVG from local geometry, no tile basemap.** It adds no dependency, needs no terms and keeps the monochrome look (Q2, Q8).
- **Kilometre projection.** It makes the radius ring and the distances honest at Bandung's latitude without a map library.
- **`viewBox` zoom with per-zoom rescaling.** It keeps every 1px rule and 4px square at one pixel size at any zoom; `vector-effect` does not cover dash arrays or text.
- **Markers ignore pointer events.** Hover uses a 6px nearest search instead, so polygons stay clickable under dense downtown markers and `+N` counts the stack.
- **No silent radius override.** An empty spot says so and offers the widen or nearest action (Q6).
- **A floating card, not a column** (`UI12`). A full-height column left a `223 × 218` drawing in a `279 × 496` view with ~140px of empty black above and below, and cost the grid `280px` (`6 × 6` tiles `156px` instead of `203px`). The card gives the width back and overlays the corner by design; `[MAP]` hides it.
- **Fit the drawn extent, not the frame.** A 20px pad around the `bounds` frame plus the frame's own 1.1 km margin left ~28px bands and an `86%` fill; 12px around the polygons' extent gives `91%` both ways.
- **On demand, not open by default** (`UI13`, owner via [`I04`](../../1-ideas/I04-map-card-contrast-and-crop.md)). Open by default, the card hid about two columns by four rows of the `6 × 6` grid on every desktop load. The grid is the product; the map is a tool you reach for. This reverses the archived plan's Q4 "open by default on desktop".
- **No persistence.** A remembered "open" would bring the crop back on the next visit, so the card state lives only in the page. This replaces the earlier `wall-map` key.
- **`border-strong` frame and districts** (`UI13`). The `border` token (`#262626` on `#000`, `1.4:1`) made the card and the kecamatan outlines read as a faint sketch. `border-strong` (`#6B6B6B`, `3.9:1` dark; `#767676` on white, `4.5:1` light) matches the dashed outer zones; the active district keeps `primary` so it still stands out. Corner ticks on top of the full border, rather than ticks alone, because the card floats over busy video tiles and needs every edge drawn.
- **The phone drawer stays a drawer.** At `< 1024px` a card would cover most of the grid; the existing full-height `320px` drawer is kept.
- **No backdrop on the drawer.** The grid behind it updates live as you pick, which is the feedback.
- **`Esc` exits solo.** The handler used to call `solo(soloTile)`, which re-soloed the same tile; it now calls `solo(null)` and stops the event so the same key does not also close the drawer.

## 5. Config and ops

None: no new dependency, env var or endpoint beyond `BACKEND14`. The map needs `/api/regions`; without it the panel says `map unavailable`. **Restart `server.py` after pulling BACKEND14** — an older process serves `index.html` from disk but has no `/api/regions` route, so the panel reads `map unavailable` until the process is restarted. `[NEAR ME]` needs a secure context, which `localhost` and `127.0.0.1` are.

**Verified 2026-12-02 (`UI13`, on-demand card)** with headless Chrome (Playwright, fresh contexts, `/hls` requests aborted so no stream reached the city servers) on the running `server.py` at `127.0.0.1:8765`. Counts depend on the live pool at the time (335 live of 508 at that check; Cimahi was added later the same day, taking the merged list to 525 and the map to 524 markers):

| Check | Result |
|---|---|
| `1280 × 800`, `6 × 6`, fresh load | `data-map=closed`, `#map-panel` `display:none`, `[MAP]` `aria-pressed=false`; `scrollHeight 800 = innerHeight`, `scrollWidth 1280`; 36 tiles at `203 × 94`. Same with a stale `wall-map=open` seeded in `localStorage`. |
| `[MAP]` on | Card `280 × 408` at `(988, 356)`, `12px` from `<main>`'s right and bottom edges; border `1px solid rgb(107, 107, 107)`; eight tick gradients, `--tick 8px`; radius `0`, shadow `none`, opaque `rgb(0, 0, 0)`; district stroke `rgb(107, 107, 107)`, outer zones `rgb(107, 107, 107)` dashed; 36 tiles at `203 × 94`, no scroll. |
| Active district | `[AREA]` Coblong: stroke `rgb(232, 232, 232)` (`primary`) on `rgb(15, 15, 15)` (`muted`); still the brightest outline on the map. |
| `[MAP]` off, then on and `Esc` | Both close it: `display:none`, `aria-pressed=false`, 36 tiles at `203 × 94`, no scroll. A reload after opening and closing starts closed. |
| Breakpoint | Card open at `1280` then resized to `1000`: closed. Drawer open at `1000` then resized to `1280`: closed. |
| `390 × 844`, closed and open | `scrollWidth 390` both ways; drawer `320 × 571`, `border-strong` left edge; `Esc` closes it. |
| Pin at Alun-Alun (`-6.9211, 107.6064`), `2 km` | `#stat` `64 shown within 2 km`; `1 km` gives `32`. |
| Empty spot (`-7.045, 107.462`), `1 km` | Empty state with `widen to 5 km` and `nearest 4`; widen gives still `0`; `nearest 4` gives `4 nearest within 11 km`. |
| `[AREA]` | Coblong gives `39 shown in Coblong`, select `Coblong`. |
| Sync | A corridor chip (`Tol Buahbatu`, 10) clears the area and resets the select to `ALL`; `[CLEAR]` resets everything. |
| `[NEAR ME]` | Granted fix at Gedung Sate gives `77 shown within 2 km`. |
| Zoom and hover | `+` ×3 reaches `8×` and markers stay `4px`; the Soreang stack reads `HARMONI BATUSARI ARAH SELATAN [LIVE] +5`. |
| Light print | Border and district strokes `rgb(118, 118, 118)`; the same pin gives `64 shown within 2 km`. |
| Hygiene | No raw hex in `index.html` outside the two token blocks; no radius or shadow on the card; `python3 -m unittest` gives 27 OK. |

## 6. Attachments

- [`assets/map-6x6-dark.png`](assets/map-6x6-dark.png): `1280 × 800`, `6 × 6`, dark print, the default load: map closed, 36 tiles at `203px`, nothing covered.
- [`assets/map-card-open-dark.png`](assets/map-card-open-dark.png): the same view after `[MAP]`, the card open over the bottom-right tiles.
- [`assets/map-card-frame-dark.png`](assets/map-card-frame-dark.png): the open card at 2×, showing the `border-strong` frame, the corner ticks and the `border-strong` district outlines.
- [`assets/map-pin-dark.png`](assets/map-pin-dark.png): pin at Alun-Alun, `64 shown within 2 km`.
- [`assets/map-pin-light.png`](assets/map-pin-light.png): the same pin in the light print.
- [`assets/map-pin-zoom-dark.png`](assets/map-pin-zoom-dark.png): the card zoomed 8× on the pin, with the radius ring and hollow offline squares at their fixed pixel size.
- [`assets/map-empty-pin-dark.png`](assets/map-empty-pin-dark.png): an empty spot with the `widen to 5 km` and `nearest 4` actions.
- [`assets/map-area-dark.png`](assets/map-area-dark.png): `[AREA]` with Coblong active.
- [`assets/map-phone-390.png`](assets/map-phone-390.png): 390px phone, the unchanged full-height drawer open over the grid, no sideways scroll.
