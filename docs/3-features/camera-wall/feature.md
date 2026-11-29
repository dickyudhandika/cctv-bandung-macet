# Camera wall
> A page of live tiles you can page through, solo, and auto-advance.

*Rev 2026-11-30. Plan: none — shipped before the structure landed. Tasks: —.*

**Status:** done

---

## 1. What it is

The main screen: a grid of camera tiles, sorted by kecamatan then camera name. Each tile shows the stream, the district in small caps, the camera name, and a dot that says whether the feed was live at probe time. Clicking a tile solos it; `Esc` returns to the grid.

## 2. How it works

- `boot()` fetches `/api/cams` once and stores `cams`. Each item is the city API's camera object plus `live` and `kecamatan`.
- `applyFilter()` builds `filtered` from the live-only toggle, the selected region, and the search box, then sorts: `kecamatan`, then `cctv_name`. All comparisons are `localeCompare`.
- The page size comes from the `2 × 2 … 6 × 6` select (4/9/16/25/36). `render()` slices `filtered[page*size …]`, sets `--cols` to `ceil(sqrt(size))`, and clears old players first.
- Each live tile gets an `Hls` instance pointed at `/hls?u=<encoded stream>`, with short buffers (`maxBufferLength` 6s, `backBufferLength` 2s). Network and media errors are retried three times with a linear backoff, then the tile shows `stream error` and its dot goes grey.
- Non-live tiles render a black tile with `offline`; nothing is fetched.
- `go(delta)` wraps paging. `auto` runs `go(1)` every 15s. `←`/`→` work unless the search box has focus.
- Safari without hls.js support falls back to native HLS via `video.src`.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `index.html` — `#grid`, tile markup, player setup, paging, solo | UI | All client state lives in module-scope `let`s. |
| `/api/cams` — the camera list with `live` and `kecamatan` | BACKEND | See [`../liveness-probe/feature.md`](../liveness-probe/feature.md) and [`../region-map/feature.md`](../region-map/feature.md). |
| `/hls` — playable streams | BACKEND | See [`../hls-proxy/feature.md`](../hls-proxy/feature.md). |

## 4. Decisions

- **One page at a time.** 36 tiles is the ceiling because all live feeds together are ~38 Mbps. Paging is the throttle, not an afterthought.
- **Clear players on every render.** Keeping 36 hls.js instances alive across pages would leak memory and bandwidth; `destroyPlayers()` runs at the top of `render()`.
- **Sort by district, then name.** The API's order is arbitrary; a stable sort is what makes the wall scannable.
- **Short buffers.** 6s forward, 2s back — the feeds are 14s segments, so a larger buffer only adds delay.

## 5. Config and ops

None. The page is served by `server.py` at `/`; hls.js comes from jsDelivr (pinned 1.5.17), so the wall needs a network connection even before the streams do.

## 6. Attachments

None yet. A 4 × 4 and a 6 × 6 screenshot belong in [`assets/`](assets/) when this doc next changes.
