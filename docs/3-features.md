# CCTV Bandung Macet — Feature catalog
> The map: every feature, what it is, and how it works in a few lines. Detail lives in `3-features/<feature>/` — this file stays short.

**Status:** reviewed — evergreen map; never moves to `docs/9-archive/`. Keep entries one per feature.

---

## Camera wall — `3-features/camera-wall/`

**A paged grid of live tiles with solo, keyboard paging, and auto-advance.** The client fetches one camera list, filters and sorts it by kecamatan then name, renders one page of 4–36 tiles, and keeps one hls.js player per live tile, starting from the camera's first live source and switching to the next when it fails. A camera whose source did not answer reads `source unreachable`, not `offline`, and stays under `live only`.

- Detail: [`3-features/camera-wall/feature.md`](3-features/camera-wall/feature.md)
- **Status:** built (2026-11-30); unreachable state (`UI15`, 2026-12-11); source fallback (`UI6`, 2026-12-11).

## Corridor and region filter — `3-features/region-filter/`

**Corridor chips first, with live counts, then a kecamatan select for locals.** Chips are rebuilt from the currently visible pool, so the counts tell you where the cameras actually are; one corridor or one district is active at a time.

- Detail: [`3-features/region-filter/feature.md`](3-features/region-filter/feature.md)
- **Status:** built (2026-11-30).

## Visitor corridors — `3-features/corridors/`

**Toll gates and known roads as the wall's first-level filter, for visitors who don't know kecamatan.** `corridors.json` lists thirteen corridors in display order with their camera ids, including the new `lembang`, `padalarang`, `cimahi` and `soreang`; `/api/corridors` serves that order and every camera from `/api/cams` carries its corridor ids.

- Detail: [`3-features/corridors/feature.md`](3-features/corridors/feature.md)
- **Status:** built (2026-11-30); Cimahi corridor added 2026-12-02 (`BACKEND15`); doc `draft` — not grilled.

## Combined upstreams — `3-features/combined-sources/`

**One wall over five public sources: Pelindung, ATCS Dishub, ATCS KBB, Dishub Kab. Bandung and Cimahi Smart City.** Pelindung has 436 cameras; ATCS adds 18 angles and 11 alternates; ATCS KBB adds 42 Lembang/Padalarang cameras (of 58); Dishub Kab. Bandung adds 12 Soreang cameras; Cimahi adds 17 active channels. The merged list is **525 cameras**.

- Detail: [`3-features/combined-sources/feature.md`](3-features/combined-sources/feature.md)
- **Status:** data, API, liveness, coverage, Cimahi (BACKEND15), UI10 credit/region label and the UI14 Cimahi credit built (2026-12-02); UI source fallback built (`UI6`, 2026-12-11); doc `draft`.

## Liveness probe — `3-features/liveness-probe/`

**A feed counts as live only if its manifest parses and its newest segment has bytes.** Probes run 20 at a time, cached five minutes, and can be forced from the refresh button. One pre-flight probe per host per sweep means a host that stops answering reports `unknown` instead of costing 432 timeouts, and a sweep is single-flight.

- Detail: [`3-features/liveness-probe/feature.md`](3-features/liveness-probe/feature.md)
- **Status:** built (2026-11-30); host-aware sweep and `status` field (`BACKEND16`, 2026-12-11); the wall shows `unknown` as `[UNREACHABLE]` (`UI15`, 2026-12-11).

## HLS proxy — `3-features/hls-proxy/`

**`/hls` re-serves manifests and segments from localhost so the browser can play them.** It exists because the origin's CORS header names its own domain only; manifests are rewritten so every child URL points back at the proxy.

- Detail: [`3-features/hls-proxy/feature.md`](3-features/hls-proxy/feature.md)
- **Status:** built (2026-11-30).

## Region map — `3-features/region-map/`

**Every camera id is assigned to a kecamatan by point-in-polygon, with a nearest-border fallback, and the same boundaries drive the map.** Boundaries come from OSM via Nominatim; the result is committed as `regions.json` so normal runs never re-geocode. `GET /api/regions` serves 30 simplified kecamatan polygons, four dashed outer zones for Lembang/Padalarang/Soreang/Cimahi, Bandung Raya bounds and landmark anchors, all cached in memory.

- Detail: [`3-features/region-map/feature.md`](3-features/region-map/feature.md)
- **Status:** geometry endpoint built (2026-12-02); Cimahi outer zone added 2026-12-02 (`BACKEND15`); drawn by the location map picker (`UI11`, 2026-12-02).

## Location map picker — `3-features/location-map-picker/`

**A small `280px` Bandung Raya map card, opened on demand over the bottom-right of the grid: drop a pin or pick a district and the grid shows the cameras there, nearest first.** Monochrome inline SVG from `/api/regions` and `/api/cams` — 30 kecamatan, four dashed outer zones, landmark labels, 524 square camera markers. `[PIN]` filters by Haversine radius (`1 / 2 / 5 km`, default `2`) with a widen / nearest-4 fallback; `[AREA]` sets the kecamatan; `[NEAR ME]` uses geolocation. Pin, corridor and kecamatan are one spatial filter at a time. Closed on every load, so no tile is covered at rest; `[MAP]` opens a `280 × 408` card with a `border-strong` frame and corner ticks at `>= 1024px` (the grid keeps its full width) or a full-height drawer below, and `[MAP]` or `Esc` closes it. Nothing is persisted.

- Detail: [`3-features/location-map-picker/feature.md`](3-features/location-map-picker/feature.md)
- **Status:** built (2026-12-02); floating card (`UI12`, 2026-12-02); on-demand card and stronger frame (`UI13`, 2026-12-02).
