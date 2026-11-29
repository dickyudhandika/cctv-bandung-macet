# pelindung-wall — Feature catalog
> The map: every feature, what it is, and how it works in a few lines. Detail lives in `3-features/<feature>/` — this file stays short.

**Status:** reviewed — evergreen map; never moves to `docs/9-archive/`. Keep entries one per feature.

---

## Camera wall — `3-features/camera-wall/`

**A paged grid of live tiles with solo, keyboard paging, and auto-advance.** The client fetches one camera list, filters and sorts it by kecamatan then name, renders one page of 4–36 tiles, and keeps one hls.js player per live tile.

- Detail: [`3-features/camera-wall/feature.md`](3-features/camera-wall/feature.md)
- **Status:** built (2026-11-30).

## Region filter — `3-features/region-filter/`

**Kecamatan chips with live counts, free-text search, and a live-only toggle.** Chips are rebuilt from the currently visible pool, so the counts tell you where the cameras actually are.

- Detail: [`3-features/region-filter/feature.md`](3-features/region-filter/feature.md)
- **Status:** built (2026-11-30).

## Liveness probe — `3-features/liveness-probe/`

**A feed counts as live only if its manifest parses and its newest segment has bytes.** Probes run 20 at a time, cached five minutes, and can be forced from the refresh button.

- Detail: [`3-features/liveness-probe/feature.md`](3-features/liveness-probe/feature.md)
- **Status:** built (2026-11-30).

## HLS proxy — `3-features/hls-proxy/`

**`/hls` re-serves manifests and segments from localhost so the browser can play them.** It exists because the origin's CORS header names its own domain only; manifests are rewritten so every child URL points back at the proxy.

- Detail: [`3-features/hls-proxy/feature.md`](3-features/hls-proxy/feature.md)
- **Status:** built (2026-11-30).

## Region map — `3-features/region-map/`

**Every camera id is assigned to a kecamatan by point-in-polygon, with a nearest-border fallback.** Boundaries come from OSM via Nominatim; the result is committed as `regions.json` so normal runs never re-geocode.

- Detail: [`3-features/region-map/feature.md`](3-features/region-map/feature.md)
- **Status:** built (2026-11-30).
