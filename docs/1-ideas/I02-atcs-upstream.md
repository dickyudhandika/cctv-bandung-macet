# I02 — A second camera upstream (ATCS Dishub)

- **Status:** `[~]` triaged
- **Captured:** 2026-11-30
- **From:** owner
- **Said:** "can we search another upstream?"
- **One sentence:** The wall has one upstream and some of its feeds are malformed or stop; is there another public Bandung camera source that could supplement or replace it?

## Problem

The wall reads one source: the Pelindung API at `pelindung.bandung.go.id:8443/api/cek`, with streams from `:3443`. Some of those feeds are badly packaged. `CCTV ALUN-ALUN 02 - ASIA AFRIKA`, for example, serves a 10-entry playlist over seven rotating files, its PTS jumps backwards by ~82 s, and its H.264 segments throw decode errors. The player now rebuilds and the watchdog recovers a stopped tile, but neither can repair the encoder's output; when it cannot recover the tile ends in `stream error`.

The camera API has no alternate stream field, and the Pelindung bundle only calls `/api/cek`. So a second public source is the only way to keep those views alive.

## Idea as told

Search for another upstream. Which source, whether it supplements or replaces Pelindung, and how it would be integrated were left open.

## What the search found

**Observed 2026-11-30.** ATCS Dishub Kota Bandung (`atcs-dishub.bandung.go.id`) exposes a second public source:

- `POST /ajax/lokasi` → 15 intersections with `id_lokasi`, `nama_lokasi`, `lat_lokasi`, `lon_lokasi`.
- `POST /ajax/cctv-list` with `id=<id_lokasi>` → HTML list of cameras for that intersection.
- `POST /ajax/cctv-info` with `id=<camera_id>` → `{name, desc, src}` where `src` is an HLS URL.
- 29 cameras across those 15 intersections, at `https://atcs-dishub.bandung.go.id:1990/<name>/index.m3u8`.

The streams are proper mediamtx HLS:

- master playlist → `video1_stream.m3u8`;
- 2 s fMP4 segments with `#EXT-X-MAP`, unique segment names, `#EXT-X-INDEPENDENT-SEGMENTS`, `#EXT-X-PROGRAM-DATE-TIME`;
- 640 × 480, 25 fps, roughly 200–500 kbps;
- a valid TLS certificate (fetched without `-k`), unlike the Pelindung stream host.

Availability: **22 of 29** media playlists were online at check time. Seven returned 404: SP CIHAMPELAS Barat/Utara/Timur, SP CIKUTRA, SP CIMUNCANG, SP PADASUKA, SP CICAHEUM.

Overlap with the current list:

- 11 ATCS names exactly match a Pelindung camera: SP SAMSAT, SP BUAHBATU, SP BATUNUNGGAL, SP TAMBLONG, SP LIMA, SP PASIR KALIKI BARU, SP CIHAMPELAS PTZ, SP PAHLAWAN, SP CIKUTRA, SP CIMUNCANG, SP PADASUKA. Eight of those 11 are online.
- 18 have no exact Pelindung name: the directional "VID …" angles plus a few extra SP cameras (Cipaganti, Cihampelas Barat/Utara/Timur, Cicaheum, Sumatera–Lembong).
- There is no exact ATCS camera for Alun-Alun 02; SP TAMBLONG and SP LIMA cover the Asia Afrika / Simpang Lima area nearby.

Playback through the wall's proxy was tested with a manually rewritten `#EXT-X-MAP`: Buahbatu, SimpangLima and Pahlawan all decoded at 640 × 480 and advanced `currentTime` (8–13.8 s) with no fatal hls.js error and no `video.error`. The current `/hls` only rewrites non-comment lines, so an unmodified ATCS fMP4 playlist will not play through the wall; the `#EXT-X-MAP` URI has to be proxied too.

Third-party CCTV apps also re-stream ATCS feeds, but they are unofficial and their terms are unknown; they were not treated as a source.

## Why it might matter

- **Better packaging:** unique 2 s fMP4 segments and independent segments are the shape a player can recover from; the Dahua ring playlists are not.
- **Valid TLS:** ATCS can be fetched with a default certificate context, which is the direction BACKEND3 wants.
- **Covers visitor corridors:** Buahbatu, Batununggal, Tamblong/Asia Afrika, Simpang Lima, Paskal/Pasteur, Cihampelas, PHH Mustofa, Lembong/Sumatera, plus 18 new angles.
- **Not a replacement:** 22 of 29 online, 11 overlap, and most of the 436 cameras exist only on Pelindung. The wall still needs Pelindung for coverage.

## Open questions

- **Is public re-streaming of ATCS permitted?** No terms were found on the site. This is the same legal question as Pelindung ([`competitor-profiles/_market-and-feasibility.md`](../../competitor-profiles/_market-and-feasibility.md) §6), and `OWNER2` is already asking the city about re-streaming.
- **Supplement or replace?** Where both sources have a camera, which one wins? ATCS is lower-latency and better packaged but lower resolution and only partly online.
- **How is the mapping kept?** ATCS ids/names and coordinates; 11 exact name matches, 18 new angles. A name/coordinate map needs an owner.
- **How often is ATCS down?** Seven of 29 were 404 at one check; the wall would need a fallback to Pelindung, not a hard switch.
- **Is automated access acceptable at the wall's cadence?** The Ajax endpoints are unauthenticated, but no terms or robots policy was found.

## Triage

> Filled by BACKEND or the owner at triage time. Leave empty while raw.

- **Verdict:** build
- **Why:** the owner chose to combine Pelindung and ATCS, not replace either. ATCS adds an alternate stream to 11 matching cameras and 18 new angles.
- **Plan doc:** — (owner asked to split straight to tasks; `TASKS.md` Log exception)
- **Task IDs:** BACKEND6, BACKEND7, BACKEND8, UI6, OWNER3
- **Decided on:** 2026-11-30
