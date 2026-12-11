# Combined upstreams
> One wall over five public sources: Pelindung, ATCS Dishub, ATCS KBB, Dishub Kab. Bandung and Cimahi Smart City — 525 cameras, one tile each, with alternates where names match.

*Rev 2026-12-11. Plan: [`more-cctv-sources.md`](../../2-plans/more-cctv-sources.md) (grilled 2026-12-01) for KBB/Kab.; Cimahi split separately as Phase 10. Tasks: BACKEND9–BACKEND12, BACKEND15, UI10, UI14, UI6 (multi-source player fallback).*

**Status:** draft — data, API, liveness, coverage, UI10 credit/region label and UI6 source fallback built.

---

## 1. What it is

The wall used to read two sources; it now merges five:

- **Pelindung** — 436 cameras, the base list.
- **ATCS Dishub Kota Bandung** — 29 cameras; 11 exact-name matches become alternates on a Pelindung tile, 18 add angles.
- **ATCS Dishub Kabupaten Bandung Barat (KBB)** — 58 listed; the **42** cameras on the Lembang/Padalarang corridors are added, ids `kbb-<uuid>`. Cililin, Cipatat, Cikalong, Batujajar and other off-corridor cameras are skipped.
- **Dishub Kabupaten Bandung** — all **12** cameras, ids `kab-<id>`, HLS/TS with 68-second segments.
- **Cimahi Smart City** — the **17** active channels, ids `cimahi-<channel>`, HLS/TS via the go2rtc origin (`rtc/api/stream.m3u8?src=<channel>`). The API returns no coordinates, so `fetch_cimahi.py` carries a hand table for the 17 intersections.
- **525 cameras total.** The 11 ATCS matches are never duplicated as tiles.

KBB, Kab. Bandung and Cimahi are supplements, not replacements. Their cameras are outside Kota Bandung and carry a `regionLabel` (`Lembang (KBB)`, `Padalarang (KBB)`, `Soreang (Kab.)`, `Cimahi`) instead of a city kecamatan.

## 2. How it works

**Catalogs.** Each source has one fetch script and one committed JSON file; run by hand, never at request time:

- [`fetch_atcs.py`](../../../fetch_atcs.py) → `atcs.json` — the three ATCS Ajax endpoints; ~45 requests.
- [`fetch_kbb.py`](../../../fetch_kbb.py) → `kbb.json` — `GET https://atcs.bandungbaratkab.go.id/get-cctv`; the stream is `https://atcs-dishubkbb.urbanaccess.net/memfs/<uuid>.m3u8`. Ids come from the UUID in `link`, **never** from `alias` (one alias contains an HTML script tag).
- [`fetch_kab.py`](../../../fetch_kab.py) → `kab.json` — parses the 12 inline `cctvData` entries on `dishub.bandungkab.go.id/cctv`.
- [`fetch_cimahi.py`](../../../fetch_cimahi.py) → `cimahi.json` — `GET https://demo-cctv.cimahikota.go.id/api/v1/channels`; stream is `rtc/api/stream.m3u8?src=<channel>`. Coordinates are hand-maintained. **Never** read `rtc/api/streams`: it exposes internal RTSP URLs with credentials.

**Merge.** `server.py`'s `merged_cams()` walks Pelindung first, adds ATCS alternates and ATCS-only cameras, then `_add_source()` appends KBB, Kab. and Cimahi cameras. A name match appends an alternate stream to an existing tile; otherwise the camera is a new tile. `stream_cctv` stays the primary URL so old clients keep working.

**Region labels.** KBB/Kab./Cimahi cameras have no Kota Bandung kecamatan; `kecamatan` is set to `regionLabel` (`Lembang (KBB)`, `Padalarang (KBB)`, `Soreang (Kab.)`, `Cimahi`), and `regionLabel` is also a top-level field.

**Liveness.** `check_stream()` follows a master playlist to its first variant and checks the newest segment. Pelindung TS uses `HEAD`; if the origin sends no `Content-Length` (KBB, Kab. Bandung and Cimahi), it falls back to a bounded `GET`, which is what makes those feeds show `[LIVE]`. ATCS fMP4 uses `GET` because mediamtx answers `HEAD` with 404.

**Proxy.** `/hls` rewrites `URI="…"` attributes in `#EXT-X-MAP`, `#EXT-X-MEDIA`, `#EXT-X-KEY`, `#EXT-X-I-FRAME-STREAM-INF` and `#EXT-X-PART`, so ATCS fMP4 plays through the same local proxy as Pelindung TS. KBB, Kab. and Cimahi use ordinary TS manifests.

**The wall.** The player reads `streams`, not `stream_cctv` (`UI6`). It plays only the sources whose `status` is `live`, in payload order, so a matched camera whose Pelindung stream is `unknown` or `offline` starts straight on ATCS and never asks the dead host. When the source it is on fails — hls.js gives up after its network retries, a fatal media error, or the watchdog sees an ended, paused or frozen video — the tile shows `switching source…` and rebuilds on the next live source; only the last source gets the usual three rebuilds before `stream error`. The tile stays one tile throughout; `data-source` on the tile names the source playing, and there is no visible source badge. KBB, Kab. and Cimahi cameras have one source each and behave exactly as before. An older payload without per-stream `status` falls back to `live`, and one without `streams` plays `stream_cctv`.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `fetch_atcs.py`, `fetch_kbb.py`, `fetch_kab.py`, `fetch_cimahi.py` → `atcs.json`, `kbb.json`, `kab.json`, `cimahi.json` | BACKEND | One-off catalogs; the server only reads them. |
| `server.py` — `load_atcs()`, `load_kbb()`, `load_kab()`, `load_cimahi()`, `merged_cams()`, `streams` on `/api/cams` | BACKEND | Merge is per request; 525 objects, cheap. |
| `server.py` — `check_stream()` | BACKEND | Master playlists, fMP4 and the no-Content-Length TS fallback. |
| `/hls` — fMP4 `URI` rewrite | BACKEND | `#EXT-X-MAP` is the one that matters here. |
| `index.html` — source fallback (`playOrder`, `recoverPlayer`) | UI | [`UI6`](../../../TASKS.md); one tile per camera. |
| `index.html` — footer credit and region label | UI | [`UI10`](../../../TASKS.md), plus [`UI14`](../../../TASKS.md) for Cimahi. |
| `corridors.json` — `kbb-…`, `kab-…`, `cimahi-…` ids | BACKEND | Lembang/Padalarang/Soreang/Cimahi corridors; owner reviews names (`OWNER1`). |
| `coverage.py` | BACKEND | Prints all 13 corridors; fails on 0 cameras or 0 live. |

## 4. Decisions

- **Combine, don't replace.** Pelindung remains the base; ATCS adds alternates and angles; KBB closes Lembang/Padalarang; Kab. Bandung closes Soreang/south; Cimahi closes the west approach.
- **Corridor-level, not everything.** KBB's 42 corridor cameras are in; Cililin, Cipatat, Cikalong and Batujajar are out. Rancaekek, Batujajar and Jasa Marga are parked (`more-cctv-sources.md` Q9); Cimahi was split separately as Phase 10 after the 2026-12-02 HLS re-probe.
- **Cimahi is HLS-only and never touches `rtc/api/streams`.** The go2rtc origin also exposes internal RTSP source URLs with embedded credentials; the adapter uses only `rtc/api/stream.m3u8`. Some Cimahi channels' HLS sessions ended after ~15 s in a spot check, so liveness and the tile watchdog carry the flaky ones, like the existing Pelindung feeds.
- **Exact-name dedupe only.** A fuzzy merge could hide a real second view; near-duplicates stay separate until the owner reviews them.
- **KBB is an alternate/supplement, not a replacement.** Its player config declares **CC BY 4.0**, author DISHUB KBB; the wall must credit it.
- **No runtime catalog scrapes.** The JSON files are committed; the server never calls the upstream catalogs while serving the wall.
- **Offline cameras stay in the data.** The live-only toggle hides them; removing a camera because it is offline today would make a temporary failure look permanent.
- **Cibiru/Cileunyi is not a corridor.** No exact public camera was found; it stays off the wall until one exists, with one `OWNER` ask.

## 5. Config and ops

```bash
python3 fetch_atcs.py   # ~45 requests, ~20 s → atcs.json
python3 fetch_kbb.py    # 1 request → kbb.json (42 corridor cameras of 58)
python3 fetch_kab.py    # 1 request → kab.json (12 cameras)
python3 fetch_cimahi.py # 1 request → cimahi.json (17 channels, hand coordinates)
python3 coverage.py     # prints every corridor; exits 1 on 0 cameras/0 live
```

Run the fetch scripts when a source adds or removes cameras. The server reads the JSON on every `/api/cams` request, so no restart is needed after a catalog refresh; a code change to `server.py` still needs a restart. Keep the upstream scripts polite: one request per source for KBB/Kab./Cimahi, 0.3 s gaps for ATCS.

## 6. Attachments

None.
