# Combined upstreams
> One wall over four public sources: Pelindung, ATCS Dishub, ATCS KBB and Dishub Kab. Bandung — 508 cameras, one tile each, with alternates where names match.

*Rev 2026-12-02. Plan: [`more-cctv-sources.md`](../../2-plans/more-cctv-sources.md) (grilled 2026-12-01). Tasks: BACKEND9–BACKEND12, UI10; UI6 still owns the multi-source player fallback.*

**Status:** draft — data, API, liveness, coverage and UI10 credit/region label built; UI6 source fallback still open.

---

## 1. What it is

The wall used to read two sources; it now merges four:

- **Pelindung** — 436 cameras, the base list.
- **ATCS Dishub Kota Bandung** — 29 cameras; 11 exact-name matches become alternates on a Pelindung tile, 18 add angles.
- **ATCS Dishub Kabupaten Bandung Barat (KBB)** — 58 listed; the **42** cameras on the Lembang/Padalarang corridors are added, ids `kbb-<uuid>`. Cililin, Cipatat, Cikalong, Batujajar and other off-corridor cameras are skipped.
- **Dishub Kabupaten Bandung** — all **12** cameras, ids `kab-<id>`, HLS/TS with 68-second segments.
- **508 cameras total.** The 11 ATCS matches are never duplicated as tiles.

KBB and Kab. Bandung are supplements, not replacements. Their cameras are outside Kota Bandung and carry a `regionLabel` (`Lembang (KBB)`, `Padalarang (KBB)`, `Soreang (Kab.)`) instead of a city kecamatan.

## 2. How it works

**Catalogs.** Each source has one fetch script and one committed JSON file; run by hand, never at request time:

- [`fetch_atcs.py`](../../../fetch_atcs.py) → `atcs.json` — the three ATCS Ajax endpoints; ~45 requests.
- [`fetch_kbb.py`](../../../fetch_kbb.py) → `kbb.json` — `GET https://atcs.bandungbaratkab.go.id/get-cctv`; the stream is `https://atcs-dishubkbb.urbanaccess.net/memfs/<uuid>.m3u8`. Ids come from the UUID in `link`, **never** from `alias` (one alias contains an HTML script tag).
- [`fetch_kab.py`](../../../fetch_kab.py) → `kab.json` — parses the 12 inline `cctvData` entries on `dishub.bandungkab.go.id/cctv`.

**Merge.** `server.py`'s `merged_cams()` walks Pelindung first, adds ATCS alternates and ATCS-only cameras, then `_add_source()` appends KBB and Kab. cameras. A name match appends an alternate stream to an existing tile; otherwise the camera is a new tile. `stream_cctv` stays the primary URL so old clients keep working.

**Region labels.** KBB/Kab. cameras have no Kota Bandung kecamatan; `kecamatan` is set to `regionLabel` (`Lembang (KBB)`, `Padalarang (KBB)`, `Soreang (Kab.)`), and `regionLabel` is also a top-level field.

**Liveness.** `check_stream()` follows a master playlist to its first variant and checks the newest segment. Pelindung TS uses `HEAD`; if the origin sends no `Content-Length` (KBB and Kab. Bandung), it falls back to a bounded `GET`, which is what makes those feeds show `[LIVE]`. ATCS fMP4 uses `GET` because mediamtx answers `HEAD` with 404.

**Proxy.** `/hls` rewrites `URI="…"` attributes in `#EXT-X-MAP`, `#EXT-X-MEDIA`, `#EXT-X-KEY`, `#EXT-X-I-FRAME-STREAM-INF` and `#EXT-X-PART`, so ATCS fMP4 plays through the same local proxy as Pelindung TS. KBB and Kab. use ordinary TS manifests.

**The wall.** The current player starts from `stream_cctv`; `UI6` moves it to `streams` and switches source on a failed rebuild. KBB and Kab. cameras have one source each, so they play without UI6.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `fetch_atcs.py`, `fetch_kbb.py`, `fetch_kab.py` → `atcs.json`, `kbb.json`, `kab.json` | BACKEND | One-off catalogs; the server only reads them. |
| `server.py` — `load_atcs()`, `load_kbb()`, `load_kab()`, `merged_cams()`, `streams` on `/api/cams` | BACKEND | Merge is per request; 508 objects, cheap. |
| `server.py` — `check_stream()` | BACKEND | Master playlists, fMP4 and the no-Content-Length TS fallback. |
| `/hls` — fMP4 `URI` rewrite | BACKEND | `#EXT-X-MAP` is the one that matters here. |
| `index.html` — source fallback | UI | [`UI6`](../../../TASKS.md); one tile per camera. |
| `index.html` — footer credit and region label | UI | [`UI10`](../../../TASKS.md). |
| `corridors.json` — `kbb-…`, `kab-…` ids | BACKEND | Lembang/Padalarang/Soreang corridors; owner reviews names (`OWNER1`). |
| `coverage.py` | BACKEND | Prints all 12 corridors; fails on 0 cameras or 0 live. |

## 4. Decisions

- **Combine, don't replace.** Pelindung remains the base; ATCS adds alternates and angles; KBB closes Lembang/Padalarang; Kab. Bandung closes Soreang/south.
- **Corridor-level, not everything.** KBB's 42 corridor cameras are in; Cililin, Cipatat, Cikalong and Batujajar are out. Rancaekek, Batujajar, Cimahi and Jasa Marga are parked (`more-cctv-sources.md` Q10 A).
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
python3 coverage.py     # prints every corridor; exits 1 on 0 cameras/0 live
```

Run the fetch scripts when a source adds or removes cameras. The server reads the JSON on every `/api/cams` request, so no restart is needed after a catalog refresh; a code change to `server.py` still needs a restart. Keep the upstream scripts polite: one request per source for KBB/Kab., 0.3 s gaps for ATCS.

## 6. Attachments

None.
