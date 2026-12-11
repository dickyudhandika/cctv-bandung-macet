# Camera wall
> A page of live tiles you can page through, solo, and auto-advance.

*Rev 2026-12-11. Plan: [`more-cctv-sources`](../../2-plans/more-cctv-sources.md) for the credit and region labels; [`location-map-picker`](../../9-archive/location-map-picker.md) for the map, now a floating card (`UI12`); Cimahi split as Phase 10; the unreachable state from [`I06`](../../1-ideas/I06-host-aware-liveness.md). Tasks: `UI6`, `UI10`, `UI11`, `UI12`, `UI14`, `UI15`.*

**Status:** done

---

## 1. What it is

The main screen: a grid of camera tiles, sorted by kecamatan then camera name. Each tile shows the stream, the district in small caps, the camera name, and a bracketed status word: `[LIVE]`, `[LOADING]` while it reconnects, `[OFFLINE]` with a dashed tile frame, `[UNREACHABLE]` with a solid `border-strong` frame and `source unreachable` in the tile's top-left corner, `[ERR]` in red. Below 120px tile width the word and district hide; the frame and the overlay text still say it. Clicking a tile solos it; `Esc` returns to the grid (fixed in `UI11`: it used to re-solo the same tile). `live only` (on by default) hides offline cameras but keeps unreachable ones: an unreachable camera's host did not answer the probe, so the wall cannot say it is off, and hiding it would make a city server outage look like 432 cameras switched off. A corridor chip strip is the first-level filter; a kecamatan select beside it stays for locals. A tile that stops is rebuilt by a watchdog; if it cannot recover, it says `stream error` rather than passing a still frame off as live.

The look is the `terminal` design system (`DESIGN.md`): black first, black and white only, one mono stack, square corners, 1px rules, and a `> cctv bandung macet` prompt title. Every control has a 1px `:focus-visible` ring; with `prefers-reduced-motion: reduce` the title cursor does not blink and nothing transitions. The wall has two prints. A head script resolves `wall-theme` (default `dark`; `auto` follows the OS; `light` is the paper print) before the stylesheet loads, so the first paint is already correct; the header button cycles auto → light → dark. Video chrome — letterbox, gradient, labels — stays black in both prints because it sits on the image, not the page.

The camera list is the combined Pelindung + ATCS + ATCS KBB + Dishub Kab. Bandung + Cimahi Smart City list: 525 cameras, one tile each. The 11 exact ATCS matches carry an ATCS alternate in `streams`; the 18 ATCS-only angles are separate tiles; KBB adds 42 Lembang/Padalarang cameras, Kab. Bandung adds 12 Soreang cameras and Cimahi adds 17 channels, each with one source. The player starts from the first live entry in `streams` and moves to the next live one when that source fails (`UI6`), so a matched camera plays ATCS while Pelindung is down, still as one tile. Out-of-city tiles show `regionLabel` (`Lembang (KBB)`, `Padalarang (KBB)`, `Soreang (Kab.)`, `Cimahi`) in the district slot; the tile reads `regionLabel` first and falls back to `kecamatan`, so a KBB, Kab. Bandung or Cimahi camera never shows a city kecamatan. The kecamatan select lists the same labels because the backend also writes them to `kecamatan`.

A one-line footer credits every source: `src: Pelindung · ATCS Dishub · ATCS KBB (CC BY 4.0) · Dishub Kab. Bandung · Cimahi Smart City`, with `CC BY 4.0` linking to the licence. The header's `Pelindung + ATCS Dishub` tag carries the same five names in its tooltip. The footer sits below the grid in `muted-foreground` at 11px uppercase, stays one line (24px) at 1280px, wraps to three lines (63px) at 390px, and takes its height out of `main`, so 6 × 6 still fills the viewport with no page scroll. There is no per-tile source badge.

The grid shares `<main>` with the [location map picker](../location-map-picker/feature.md): `#grid` takes the full width and scrolls inside itself, and the `280 × 408` map card floats over its bottom-right corner at `>= 1024px` (a drawer behind `[MAP]` below). 6 × 6 at `1280 × 800` fills with no page scroll and tiles at `203 × 94` whether the map is open or collapsed; the open card covers part of the bottom-right tiles. With a pin active, the grid is sorted nearest first instead of by kecamatan.

## 2. How it works

- `boot()` fetches `/api/cams` once and stores `cams`. Each item is the merged Pelindung/ATCS camera object plus `live`, `status`, `kecamatan`, `corridors`, and `streams` (one or two sources, each with its own `status`).
- `camStatus(cam)` reads `status` (`live`, `offline`, `unknown`) and falls back to `live` when `status` is missing; `camState(cam)` maps it to the tile and marker state `live`, `off` or `unreachable`. Nothing else reads `cam.live`.
- `applyFilter()` builds `filtered` from the live-only toggle (every status but `offline`), the active corridor or kecamatan, and the search box, then sorts: `kecamatan`, then `cctv_name`. All comparisons are `localeCompare`.
- The page size comes from the `2 × 2 … 6 × 6` select (4/9/16/25/36). `render()` slices `filtered[page*size …]`, sets `--cols` to `ceil(sqrt(size))`, and clears old players first.
- `playOrder(cam)` picks the sources a live tile may play: the `streams` entries whose `status` is `live`, in payload order. With none marked live it takes the ones not `offline`; with no `streams` at all it plays `stream_cctv`. A stream without `status` reads its `live` flag.
- Each live tile gets an `Hls` instance pointed at `/hls?u=<encoded source url>`, with short buffers (`maxBufferLength` 6s, `backBufferLength` 2s). A network error retries `startLoad()` three times with a linear backoff. When the retries run out, on a fatal media error — for example `bufferAppendError` after a decode failure — or when the watchdog trips, `recoverPlayer()` destroys the instance and resets the `<video>`. If another source is left it reads `switching source…` and starts a fresh player there after 1.5 s; on the last source a media error or watchdog trip rebuilds the same source up to three times (`recoverMediaError()` cannot clear a media element that already has an error), and a network failure ends at once. After that the tile shows `stream error` and `[ERR]`. The tile's `data-source` names the source playing. There is no image or snapshot fallback: a tile is either live HLS or an honest error.
- A watchdog checks each live tile every 5 s. It switches source or rebuilds the same way if the video ends, stays paused for 15 s, or its `currentTime` advances less than 1 s in 15 s. Hidden tabs are skipped and their clock reset, so background throttling does not trigger a rebuild.
- Non-live tiles render a black tile and fetch nothing. An offline tile shows only `[OFFLINE]` and its dashed frame; an unreachable tile shows `[UNREACHABLE]` and `source unreachable` top-left, so the caption never meets a two-line district label. Under 120px the caption drops its tracking so `UNREACHABLE` fits a 91px phone tile.
- The header stat reads `<n> live · <n> unreachable · <n> listed`; the unreachable count only appears when it is above zero.
- Map markers follow the same three states: live is a filled `primary` square, offline a hollow square, unreachable a filled `border-strong` square. Hovering a marker reads `[LIVE]`, `[OFFLINE]` or `[UNREACHABLE]`; hovering a district reads `<n> live · <n> unreachable / <total>`.
- The theme resolver runs in `<head>` before the stylesheet: it reads `wall-theme` (`auto` | `light` | `dark`, missing = `dark`) and `prefers-color-scheme`, sets `data-theme` on `<html>`, and keeps listening while the choice is `auto`. The header button writes `wall-theme` and cycles its label. CSS has one light token block and one dark block; no media query duplicates it.
- `go(delta)` wraps paging. `auto` runs `go(1)` every 15s. `←`/`→` work unless the search box has focus.
- Safari without hls.js support falls back to native HLS via `video.src`.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `index.html` — `#grid`, `#corridor-chips`, `#kecamatan`, tile markup, player setup, paging, solo, `.source-credit` footer | UI | All client state lives in module-scope `let`s. |
| `/api/cams` — the merged camera list with `live`, `status`, `kecamatan`, `corridors`, and `streams` | BACKEND | See [`../liveness-probe/feature.md`](../liveness-probe/feature.md), [`../region-map/feature.md`](../region-map/feature.md), [`../corridors/feature.md`](../corridors/feature.md), and [`../combined-sources/feature.md`](../combined-sources/feature.md). |
| `/hls` — playable streams | BACKEND | See [`../hls-proxy/feature.md`](../hls-proxy/feature.md). |

## 4. Decisions

- **One page at a time.** 36 tiles is the ceiling because all live feeds together are ~38 Mbps. Paging is the throttle, not an afterthought.
- **Clear players on every render.** Keeping 36 hls.js instances alive across pages would leak memory and bandwidth; `destroyPlayers()` runs at the top of `render()`.
- **Sort by district, then name.** The API's order is arbitrary; a stable sort is what makes the wall scannable.
- **Short buffers.** 6s forward, 2s back — the feeds are 14s segments, so a larger buffer only adds delay.
- **Rebuild the player, not the buffer.** A media element with `error` set rejects every later `appendBuffer`, so retrying `recoverMediaError()` only delays the error. A fresh Hls instance on a reset video is the only client-side recovery; if the encoder's output is broken, the tile ends in `stream error`.
- **A frozen frame is not live.** hls.js can miss a media element that has paused with `video.error` set; before the watchdog, the tile kept its live dot over a still. The watchdog makes a stopped tile reconnect, or say `stream error` after three failed rebuilds.
- **Two prints, one token set.** The page reads only `var(--color-*)`; light and dark differ only in the two token blocks. Theme resolution happens in the head script, not after `boot()`, because a wall that flashes the wrong print before the camera list arrives looks broken.
- **Unreachable is not offline.** A camera on a host that did not answer stays on the wall under `live only`, with a solid frame and its own word. A dashed frame means "nothing here" and red means a broken stream; neither is true when the wall simply could not ask. The tile does not try to play: the probe is at most five minutes old, and `⟳` rechecks.
- **Video chrome is out of the theme.** Letterbox, label bar, and status word stay on a fixed dark palette in both prints; the tile border is the only themed edge. A camera label has to stay legible over any frame.

## 5. Config and ops

None. The page is served by `server.py` at `/`; hls.js comes from jsDelivr (pinned 1.5.17), so the wall needs a network connection even before the streams do.

## 6. Attachments

- [`assets/wall-6x6-dark.png`](assets/wall-6x6-dark.png) — 6 × 6, dark print, 1280 × 800, with the source credit.
- [`assets/wall-lembang-light.png`](assets/wall-lembang-light.png) — Lembang corridor, light print; every tile reads `Lembang (KBB)`.
- [`assets/wall-phone-390.png`](assets/wall-phone-390.png) — 390px phone width; the credit wraps, no sideways scroll.
