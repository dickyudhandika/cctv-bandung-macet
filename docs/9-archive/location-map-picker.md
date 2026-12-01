# Location map picker — pick a Bandung area on the right
> Add a compact Bandung Raya map on the right side of the wall so users can drop a pin or pick a region and immediately view the cameras available there.

*Rev 2026-12-02. Source: owner request 2026-12-02 — "add a plan new feature: a small map on the right to pointing out bandung region, then we can pick our location there and see the cctv that available on that area". Grilled 2026-12-02; decisions in §4. Related: [`I01`](../1-ideas/I01-reroute-around-jams.md), [`region-map`](../3-features/region-map/feature.md), [`region-filter`](../3-features/region-filter/feature.md), [`corridors`](../3-features/corridors/feature.md), [`0-strategy.md`](../0-strategy.md). Strategy stays the source of truth for **what** and **why**; this doc is the build scope.*

**Status:** done

**Grilled:** 2026-12-02

**Execution:** tracked in [`TASKS.md`](../../TASKS.md). `BACKEND14` and `UI11` are `[x]` (2026-12-02); what shipped is in [`location-map-picker`](../3-features/location-map-picker/feature.md).

**Tasks:** `BACKEND14` (BACKEND) → `UI11` (UI) in [`TASKS.md`](../../TASKS.md).

---

## 1. Goal

A visitor or local opening the wall sees a compact, toggleable Bandung Raya map anchored on the right side of the viewport. Instead of guessing kecamatan names or hunting through 12 corridor chips when they only know *where on the map* they are heading, they can click any spot on the map (or switch to area mode / tap `[NEAR ME]`) and immediately watch the nearest available cameras for that location in the tile grid.

## 2. Scope

**In:**

- A **collapsible right-hand map panel** (`~280px` wide, open by default at `>= 1024px`, collapsed behind a header `[MAP]` toggle below `1024px`, persisted in `localStorage`) that keeps `6 × 6` desktop fill and zero horizontal scroll on `390px` phones.
- A **Bandung Raya region geometry endpoint** (`GET /api/regions`) serving simplified Kota Bandung kecamatan polygons from `kec_osm.json` plus bounding/hull zones for `Lembang (KBB)`, `Padalarang (KBB)`, and `Soreang (Kab.)` derived from `kbb.json` and `kab.json`.
- A **pure `terminal` monochrome SVG map** (`DESIGN.md`: 0px radius, 1px rules, dashed outer zones, subtle visitor landmark labels, `+ / − / reset` zoom & drag-pan).
- **All `507` geolocated cameras** rendered as square ticks (solid ink for live, dim/hollow for offline while grid filtering respects `live only`; `1` `Tanpa lokasi` camera omitted from map coordinates).
- **Dual pick modes** via a `[PIN]` / `[AREA]` toggle (default `[PIN]`):
  - `[PIN]`: click anywhere on the map (or tap `[NEAR ME]`) with `1 km` / `2 km` / `5 km` presets (default `2 km`), sorting matching cameras nearest-first, with an honest empty-spot fallback action (`widen to 5 km` / `nearest 4`).
  - `[AREA]`: click a Kota Bandung kecamatan polygon or outer dashed zone (`Lembang (KBB)`, `Padalarang (KBB)`, `Soreang (Kab.)`).
- **One active spatial filter at a time:** map picks stay mutually exclusive with `#corridor-chips` and `#kecamatan`, while active corridors/kecamatan highlight their matching cameras/district on the map.

**Out (and why):**

- **Third-party slippy tile basemaps (Leaflet/Carto/OSM tiles).** Adds external CDN/tile dependencies, usage-terms overhead, and clashes with the monochrome `terminal` look (Q2).
- **Extra OSM road-network dataset.** Landmark/corridor labels + district polygons suffice without adding another upstream fetch/maintenance script (Q8).
- **Multi-kecamatan OSM fetches for KBB/Kab. Bandung.** `kab.json` spans Soreang, Katapang, Kopo Sayati, Rancamanyar, and Ciparay; dashed hull/bounding zones cover those cameras directly from existing JSONs (Q7).
- **Turn-by-turn routing or traffic-color overlays.** Still raw in [`I01`](../1-ideas/I01-reroute-around-jams.md) and gated on third-party terms (`0-strategy.md`).
- **Full-screen map replacement or runtime geocoding.** Tile grid stays primary; `server.py` stays standard-library-only and reads local files only.
- **Backfilling `CCTV TPS Tegalega 03` coordinates.** Upstream `/api/cek` omits its `lat`/`lng`; it stays reachable via `All` and `Tanpa lokasi`.

## 3. Approach

### 3.1 Existing data reality

Measured against the committed catalog (`508` merged cameras):

- **`kec_osm.json`** holds **30 Kota Bandung `Polygon` geometries** (`249,850` bytes raw, `9,156` outer-ring vertices, no holes) spanning `lat -6.9698..-6.8369`, `lng 107.5454..107.7395`. `build_regions.py`'s `pretty()` converts `Astanaanyar` to `Astana Anyar` to match `regions.json` and `/api/cams`. Simplifying outer rings (~`0.0008°` / ~90 m tolerance) reduces vertices to `~656` (~15 KB), fast for inline SVG.
- **`/api/cams`** already exposes `lat`, `lng`, `live`, `kecamatan`, `regionLabel`, and `corridors` per camera (`507` valid Bandung Raya coordinates across `408` unique coordinates; `1` camera `CCTV TPS Tegalega 03` has blank coordinates):
  - **Kota Bandung (`453` cameras):** `lat -6.9655..-6.8590`, `lng 107.5587..107.7071` (`44` cameras within `1 km` of Alun-Alun).
  - **Outside Kota Bandung (`54` cameras):** `Lembang (KBB)` (`19`, `lat -6.8419..-6.7826`), `Padalarang (KBB)` (`23`, `lng 107.4701..107.5030`), and `Soreang (Kab.)` (`12`, `lat -7.0356..-6.9716`, `lng 107.5287..107.7133`, with `6` cameras sharing `(-6.9990, 107.5538)` in `kab.json`).
- **Bandung Raya extent:** all `507` cameras plus Kota polygons span `29.8 km E–W × 28.2 km N–S` (`1.06` aspect ratio — nearly `1:1` square).

### 3.2 Backend geometry contract (`BACKEND`)

- Add **`GET /api/regions`** in `server.py` (lowercase kebab-case plural noun per `AGENTS.md`).
- Cache normalized geometry in memory (same pattern as `_state["cams"]`):
  - Read `kec_osm.json`, normalize names with the `build_regions.pretty()` rule, simplify outer rings via pure-Python Douglas-Peucker (~`0.0008°`), and emit each as `{id, name, kind: "kecamatan", bbox, center, rings}`.
  - Compute outer bounding/convex-hull zones (`kind: "area"`) from `kbb.json` (`Lembang (KBB)`, `Padalarang (KBB)`) and `kab.json` (`Soreang (Kab.)`) with modest coordinate padding so single-point/stacked coordinates (`(-6.9990, 107.5538)`) remain comfortably clickable.
  - Include `bounds: [minLng, minLat, maxLng, maxLat]` framing Bandung Raya (`~29.8 × 28.2 km`) and static `landmarks` or compute anchor coordinates cleanly.
- No upstream requests at runtime; add `unittest` coverage for ring simplification, pretty naming, outer zone generation, and `GET /api/regions`.

### 3.3 Right-side map layout & terminal aesthetic (`UI`)

- **Workspace container:** Place `#grid` (`flex: 1; min-width: 0`) and `<aside id="map-panel">` (`width: 280px` on desktop, `border-left: 1px solid var(--color-border)`, opaque `var(--color-background)`) side by side inside `<main>`. At `1280 × 800`, `#grid` retains `~968px` width (`~154px` per tile at `6 × 6`, above the `120px` `@container` threshold) with zero vertical page scroll.
- **Responsive toggle:** Header `[MAP]` button toggles `#map-panel` and persists preference under `localStorage` (`wall-map`). Default: open at `>= 1024px`, collapsed below `1024px`. When opened below `1024px`, `#map-panel` renders as an inline drawer/overlay without causing sideways scroll at `390px`.
- **`terminal` SVG styling (`DESIGN.md`):**
  - Strictly `var(--color-*)` tokens (no raw hex outside token blocks), zero `border-radius`, no drop shadows or translucent blur.
  - Kota Bandung kecamatan polygons: `1px` `var(--color-border)` stroke, `var(--color-muted)` hover, `var(--color-primary)` border/subtle ink tint when active.
  - Outer KBB/Kab. Bandung zones: `1px dashed var(--color-border-strong)` border, matching `DESIGN.md` absence/approximate-boundary idiom.
  - Camera markers: square `<rect>` ticks (`4×4` px at `1×` zoom), never round circles — solid `var(--color-primary)` when `c.live`, hollow/muted `var(--color-muted-foreground)` when offline.
  - Subtle `11px` uppercase landmark labels (`PASTEUR`, `DAGO`, `ALUN-ALUN`, `BUAHBATU`, `LEMBANG`, `PADALARANG`, `SOREANG`) plus hover readout bar showing hovered district/camera name (`+N` count when stacked).

### 3.4 Location picking, zoom, and filter sync (`UI`)

- **Panel controls:** Mode toggle `[PIN]` (default) / `[AREA]`, radius presets `1 km` / `2 km` / `5 km` (default `2 km`, shown in `[PIN]` mode), `[NEAR ME]` geolocation button, `+` / `−` / `reset` zoom controls + drag-pan, and a `[CLEAR]` reset when a map filter is active.
- **`[PIN]` mode:**
  - Clicking anywhere on the SVG (including over a camera square) drops a crosshair pin `(lat, lng)` and draws the radius outline.
  - `applyFilter()` filters `cams` (respecting `liveOnly.checked` and `q.value`) to cameras with Haversine distance `<= radiusKm`, sorted nearest-first (`distanceKm` ascending). `#stat` reports `N shown within R km`.
  - If `0` cameras match within the selected radius, `#grid` renders the corner-tick `.empty` state with a 1-click button to widen to `5 km` (or show the nearest 4 cameras).
  - `[NEAR ME]` calls `navigator.geolocation.getCurrentPosition()`, drops the pin if inside/near Bandung Raya, or prints an inline status message if denied/unavailable/outside Bandung.
- **`[AREA]` mode:**
  - Clicking a Kota Bandung polygon or outer dashed zone sets `region` (matching `#kecamatan`), clears `corridor` and any pin, and filters `#grid`. Clicking the active region clears back to `ALL`.
- **Mutual exclusion & sync:** Map pin, `#corridor-chips`, and `#kecamatan` act as **one spatial filter at a time** — activating any one clears the other two. Selecting a corridor chip or kecamatan highlights its cameras/polygon on the map.

## 4. Decisions

Filled from the 2026-12-02 grilling session (Rounds 1–2):

| # | Question | Options | Decision |
|---|---|---|---|
| 1 | **Primary pick mode** | A) Area polygon only · B) Pin + radius only · C) Both (`[PIN]` / `[AREA]` toggle, `[PIN]` default) | **Both via `[PIN]` / `[AREA]` toggle, with `[PIN]` (spot + radius, nearest-first) as default.** |
| 2 | **Map style and basemap** | A) Pure `terminal` monochrome SVG from local data · B) SVG + static road dataset · C) Slippy tile map (Leaflet) | **Pure `terminal` monochrome SVG from local data; zero external map dependencies.** |
| 3 | **Geographic scope** | A) Bandung Raya (`507` cams incl. KBB/Kab.) · B) Kota Bandung only (`453` cams) | **Bandung Raya — frame all `507` geolocated cameras (`29.8 × 28.2 km`).** |
| 4 | **Panel default & responsive behavior** | A) Open by default at `>= 1024px` (`~280px`), collapsed behind `[MAP]` below · B) Collapsed everywhere | **Open by default on desktop (`>= 1024px`) at `~280px` wide; toggleable via `[MAP]`; overlay/drawer `< 1024px`.** |
| 5 | **Filter relationship with Corridors & Kecamatan** | A) One active spatial filter at a time · B) Stack pin filter inside active corridor | **One active spatial filter at a time; active corridor/kecamatan highlights on the map.** |
| 6 | **Pin radius presets & empty-spot behavior** | A) `1 / 2 / 5 km` (default `2 km`) + explicit widen/nearest action on `0` match · B) Fixed radius / silent override | **`1 km` / `2 km` / `5 km` presets (default `2 km`); empty spot keeps honest empty state with 1-click widen / nearest action.** |
| 7 | **Outer region geometry** (`Lembang`, `Padalarang`, `Soreang`) | A) Dashed bounding/hull zones from `kbb.json` & `kab.json` · B) Multi-kecamatan OSM polygons via Nominatim | **Dashed bounding/hull zones computed from `kbb.json` and `kab.json` (no extra Nominatim fetch).** |
| 8 | **Road & landmark orientation** | A) Subtle always-on landmark labels + polygons only · B) Static OSM arterial roads extract · C) Hover only | **Subtle always-on landmark labels + polygon boundaries only (no extra road dataset).** |
| 9 | **Zoom/pan & overlapping markers** | A) `+ / − / reset` zoom & drag-pan + hover `+N` readout + `[PIN]` click drops pin anywhere · B) Static zoom / solo on marker click | **`+ / − / reset` zoom & drag-pan, hover readout with `+N` stack count, and `[PIN]` click drops pin anywhere (stacked cameras appear nearest-first in `#grid`).** |
| 10 | **Offline markers & geolocation** | A) Dim/hollow offline squares on map + `[NEAR ME]` geolocation button · B) Hide offline / no geolocation | **Show offline cameras as dim/hollow squares (grid obeys `live only`) and include `[NEAR ME]` geolocation button.** |

## 5. Work split

Every item has exactly one lane. Split into [`TASKS.md`](../../TASKS.md) before execution starts (`BACKEND` contract first, then `UI`).

| Item | Lane | Needs | Done when |
|---|---|---|---|
| `BACKEND14` — Add `GET /api/regions` in `server.py` (simplified 30 Kota Bandung polygons from `kec_osm.json` normalized via `pretty()`, dashed outer zones from `kbb.json`/`kab.json`, Bandung Raya `bounds`, memory-cached) + `unittest` coverage + update `region-map` doc | BACKEND | — | `GET /api/regions` returns valid JSON matching `/api/cams` `kecamatan` labels, polygons are simplified, `python3 -m unittest` passes, and `docs/3-features/region-map/feature.md` documents the endpoint |
| `UI11` — Build collapsible right-hand `#map-panel` in `index.html` with monochrome `terminal` SVG, zoom/pan, landmark labels, square live/offline markers, `[PIN]` (`1/2/5 km`, `[NEAR ME]`, 0-match action) & `[AREA]` picking, bidirectional sync with `#corridor-chips` / `#kecamatan`, and feature docs (`docs/3-features/location-map-picker/feature.md`, `docs/3-features.md`, mark this plan `done` once complete) | UI | `BACKEND14` | Clicking any spot/area or `[NEAR ME]` filters `#grid` and `#stat` accurately; dark & light prints use `var(--color-*)` tokens only; `6 × 6` fills `1280 × 800` open & collapsed; `390px` phone width has zero sideways scroll; feature docs updated |

## 6. Risks

- **Viewport squeeze on `6 × 6` and mid-width screens.** Opening `#map-panel` below `1024px` would narrow tiles below the `120px` compact threshold; the responsive toggle and `>= 1024px` threshold prevent crowding.
- **Dense downtown overlaps.** `44` cameras sit within `1 km` of Alun-Alun (`507` total on `408` unique coordinates, plus `6` Kab. Bandung cameras sharing `(-6.9990, 107.5538)`). Zoom/pan plus nearest-first grid sorting keep stacked cameras reachable.
- **Browser geolocation outside Bandung or denied.** `[NEAR ME]` will run from home/VPN/desktop browsers or outside Bandung; it must fail gracefully with an inline status message and never block manual clicks.
- **Future road layer creep.** Keeping major roads out of this pass preserves a tiny footprint; if visitors still struggle to orient on polygon outlines, a static arterial road layer can be queued as a small follow-up `BACKEND` + `UI` task.
