# Camera wall
> A page of live tiles you can page through, solo, and auto-advance.

*Rev 2026-11-30. Plan: none — shipped before the structure landed. Tasks: —.*

**Status:** done

---

## 1. What it is

The main screen: a grid of camera tiles, sorted by kecamatan then camera name. Each tile shows the stream, the district in small caps, the camera name, and a liveness mark: a solid ink dot for live, a hollow one for offline. Clicking a tile solos it; `Esc` returns to the grid. A corridor chip strip is the first-level filter; a kecamatan select beside it stays for locals.

The wall has two prints. A head script resolves `auto` / `light` / `dark` from `wall-theme` plus the OS preference before the stylesheet loads, so the first paint is already correct; the header button cycles the three states. Video chrome — letterbox, gradient, labels — stays black in both prints because it sits on the image, not the page.

## 2. How it works

- `boot()` fetches `/api/cams` once and stores `cams`. Each item is the city API's camera object plus `live`, `kecamatan`, and `corridors`.
- `applyFilter()` builds `filtered` from the live-only toggle, the active corridor or kecamatan, and the search box, then sorts: `kecamatan`, then `cctv_name`. All comparisons are `localeCompare`.
- The page size comes from the `2 × 2 … 6 × 6` select (4/9/16/25/36). `render()` slices `filtered[page*size …]`, sets `--cols` to `ceil(sqrt(size))`, and clears old players first.
- Each live tile gets an `Hls` instance pointed at `/hls?u=<encoded stream>`, with short buffers (`maxBufferLength` 6s, `backBufferLength` 2s). A network error retries `startLoad()` three times with a linear backoff. A fatal media error — for example `bufferAppendError` after a decode failure — destroys the instance, resets the `<video>`, and starts a fresh player, up to three rebuilds, because `recoverMediaError()` cannot clear a media element that already has an error. After that the tile shows `stream error` and its dot goes hollow. There is no image or snapshot fallback: a tile is either live HLS or an honest error.
- Non-live tiles render a black tile with `offline`; nothing is fetched.
- The theme resolver runs in `<head>` before the stylesheet: it reads `wall-theme` (`auto` | `light` | `dark`) and `prefers-color-scheme`, sets `data-theme` on `<html>`, and keeps listening while the choice is `auto`. The header button writes `wall-theme` and cycles its label. CSS has one light token block and one dark block; no media query duplicates it.
- `go(delta)` wraps paging. `auto` runs `go(1)` every 15s. `←`/`→` work unless the search box has focus.
- Safari without hls.js support falls back to native HLS via `video.src`.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `index.html` — `#grid`, `#corridor-chips`, `#kecamatan`, tile markup, player setup, paging, solo | UI | All client state lives in module-scope `let`s. |
| `/api/cams` — the camera list with `live`, `kecamatan`, and `corridors` | BACKEND | See [`../liveness-probe/feature.md`](../liveness-probe/feature.md), [`../region-map/feature.md`](../region-map/feature.md), and [`../corridors/feature.md`](../corridors/feature.md). |
| `/hls` — playable streams | BACKEND | See [`../hls-proxy/feature.md`](../hls-proxy/feature.md). |

## 4. Decisions

- **One page at a time.** 36 tiles is the ceiling because all live feeds together are ~38 Mbps. Paging is the throttle, not an afterthought.
- **Clear players on every render.** Keeping 36 hls.js instances alive across pages would leak memory and bandwidth; `destroyPlayers()` runs at the top of `render()`.
- **Sort by district, then name.** The API's order is arbitrary; a stable sort is what makes the wall scannable.
- **Short buffers.** 6s forward, 2s back — the feeds are 14s segments, so a larger buffer only adds delay.
- **Rebuild the player, not the buffer.** A media element with `error` set rejects every later `appendBuffer`, so retrying `recoverMediaError()` only delays the error. A fresh Hls instance on a reset video is the only client-side recovery; if the encoder's output is broken, the tile ends in `stream error`.
- **Two prints, one token set.** The page reads only `var(--color-*)`; light and dark differ only in the two token blocks. Theme resolution happens in the head script, not after `boot()`, because a wall that flashes the wrong print before the camera list arrives looks broken.
- **Video chrome is out of the theme.** Letterbox, label bar, and live dot stay on a fixed dark palette in both prints; the tile border is the only themed edge. A camera label has to stay legible over any frame.

## 5. Config and ops

None. The page is served by `server.py` at `/`; hls.js comes from jsDelivr (pinned 1.5.17), so the wall needs a network connection even before the streams do.

## 6. Attachments

None yet. A 4 × 4 and a 6 × 6 screenshot belong in [`assets/`](assets/) when this doc next changes.
