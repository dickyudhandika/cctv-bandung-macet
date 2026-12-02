# I05 — Cimahi CCTV on the wall

- **Status:** `[x]` done (`BACKEND15`, `UI14`, 2026-12-02); corridor name and terms still with `OWNER1`/`OWNER2`
- **Captured:** 2026-12-02
- **From:** owner
- **Said:** "hey can we add cimahi cctv there since we have a resource already?"
- **One sentence:** The wall has no Cimahi camera on the west approach, and the Cimahi feed parked as "embed-only" in `more-cctv-sources` also serves HLS, so the stated blocker no longer holds.

## Problem

The west side of the wall is Kota Bandung only: Kopo and Cibaduyut stop at the city edge, and the `padalarang` corridor starts beyond Cimahi. A visitor coming from Jakarta on the Padalarang–Cimahi–Bandung line passes 17 public Cimahi channels with no tile showing them.

`more-cctv-sources.md` (§2, Q9) parked **Cimahi Smart City** because `rtc/stream.html?src=<n>&mode=mse,mp4,mjpeg` read as a WebRTC/MSE player and the wall only plays HLS. Re-probed 2026-12-02: the origin is a **go2rtc** instance and also exposes HLS at `rtc/api/stream.m3u8?src=<channel>`. The full chain — master → 0.5 s TS media playlist → segment — was fetched through the existing `/hls` proxy (171 KB, `video/mp2t`), and hls.js 1.5.17 played it at 704×576 in headless Chrome. A 46 s session on Cimahi Mall held; two other channels' playlists ended at ~15 s in the same probe — per-camera flakiness, not a format blocker. No second player path is needed.

Two facts the adapter has to handle:

- `GET https://demo-cctv.cimahikota.go.id/api/v1/channels` returns **17 active channels** with `channel`, `name`, `location`, `is_active`, `embed_url`, and **no coordinates** (`latitude`/`longitude` are null).
- The go2rtc `rtc/api/streams` endpoint also exposes internal RTSP source URLs **with embedded credentials**. The adapter must use the public HLS endpoint only and never store, log, or proxy those RTSP URLs.

## Idea as told

Add the Cimahi cameras to the wall, reusing the source-adapter shape already used for ATCS KBB and Dishub Kab. Bandung. The note does not say where Cimahi belongs in the corridor list, how the tiles get coordinates, or whether all 17 channels are wanted.

Directions floated, kept unresolved:

1. **New `cimahi` corridor** — a 13th chip between `kopo` and `padalarang`; matches the visitor line and keeps Cimahi visibly separate from Kota Bandung and KBB. Needs an owner-approved name and an `OWNER1`-style review.
2. **Fold into `padalarang`** — no new chip, and Cimahi becomes part of the west approach already on the wall. Cheaper, but the chip then mixes two cities and the `regionLabel` has to stay per-camera.

Out of scope by prior decision: recording/republishing and login-gated or app-embedded sources ([`0-strategy.md`](../0-strategy.md) rules 1 and 4; [`more-cctv-sources.md`](../2-plans/more-cctv-sources.md) §2). The Q9 parking decision itself is the owner's to reverse.

## Why it might matter

- **The west approach is the gap.** 17 cameras cover Kebon Kopi (2), Baros (3), Cihanjuang, Cimahi Mall, Sangkuriang, Alun-Alun Gandawijaya (3), Pasar Atas, Bunderan Pemkot (2), Citeureup, and Armed (2) — roads a Jakarta visitor actually drives.
- **It is now cheap.** HLS works with the current proxy, so this is one fetch script, one catalog, one merge branch, and a `regionLabel` — the same shape as `fetch_kbb.py`, not a new player.
- **It is the west half of the map.** Cimahi sits between the city and Padalarang; without it the map's west edge jumps from Kopo to Padalarang.

## Open questions

- **Corridor:** new `cimahi` (13th chip) or inside `padalarang`? This is a naming/owner decision, like `OWNER1`.
- **Coordinates:** the API has none. Does BACKEND hand-build a coordinate table for 17 named intersections (good enough for the pin/area filter), or does a geocoder need to be involved?
- **Which channels:** all 17, or drop near-duplicate angles (Kebon Kopi 1/2, Baros 40/41/42, Alun-Alun 1/2/3)? The wall is one tile per camera, so duplicates are allowed today.
- **Reliability:** two channels' HLS playlists ended at ~15 s while another held 46 s. Do we accept the existing watchdog rebuilds (like the flaky Pelindung feeds), or does the adapter ship only cameras that pass a longer soak test?
- **Terms and credit:** no terms page was found. What credit line does the footer need (`Diskominfo Kota Cimahi` / `Cimahi Smart City`), and does this join `OWNER2`'s terms question?
- **Host stability:** the city's own CCTV page points at `demo-cctv.cimahikota.go.id`, not a `cctv.` host. Is that the production origin, or can it disappear?
- **Q9 reversal:** the grilled plan says "none, parked; no new player path". The reason is gone; the owner has to change that decision before a plan is written.

## Triage

> Filled by BACKEND or the owner at triage time. Leave empty while raw.

- **Verdict:** `build`
- **Why:** The owner asked to split it straight to tasks. HLS on the go2rtc origin proxies through `/hls` and plays in hls.js; some cameras are flaky, which liveness and the tile watchdog already cover.
- **Plan doc:** none — owner exception to Rule 3 (direct split, no plan, no grilling)
- **Task IDs:** `BACKEND15` (source, data, corridor), `UI14` (footer credit); corridor naming in `OWNER1`, terms in `OWNER2`
- **Decided on:** 2026-12-02
