# Combined upstreams
> One wall over Pelindung and ATCS Dishub: 454 cameras, one tile each, with an ATCS alternate where the two overlap.

*Rev 2026-11-30. Plan: none — owner split Phase 4 straight to tasks (`TASKS.md` Log exception). Tasks: BACKEND6, BACKEND7, BACKEND8, UI6.*

**Status:** draft — data, API and liveness built; UI source fallback is UI6; not grilled.

---

## 1. What it is

The wall used to read only Pelindung. It now merges Pelindung's 436 cameras with ATCS Dishub's 29:

- **11 exact name matches** keep one Pelindung tile and gain an ATCS **alternate stream**. Both URLs travel in `streams`.
- **18 ATCS-only cameras** join the list with ids `atcs-<id>` and their own kecamatan and corridors. They are the directional `VID …` angles and the extra SP cameras.
- **454 cameras total.** The 11 matches are never duplicated as tiles.

ATCS is a supplement, not a replacement. It covers 15 intersections; 22 of 29 streams were online at check time, and 7 returned 404.

## 2. How it works

**Catalog.** [`fetch_atcs.py`](../../../fetch_atcs.py) posts to ATCS's three public Ajax endpoints:

- `/ajax/lokasi` → 15 intersections with coordinates;
- `/ajax/cctv-list` `id=<location>` → the cameras there;
- `/ajax/cctv-info` `id=<camera>` → `{name, desc, src}`.

It writes [`atcs.json`](../../../atcs.json): 29 ordered `{id, name, src, location, lat, lng, kecamatan}`. The kecamatan is assigned with the same point-in-polygon helpers as `build_regions.py`, against `kec_osm.json`. The script makes about 45 requests with a 0.3 s gap; it is not called at runtime.

**Merge.** `server.py`'s `merged_cams()` walks the Pelindung list first:

- Every camera gets `streams`: `[{"source": "pelindung", "url": …}]`.
- If an ATCS camera's normalized name matches (`CCTV` prefix and `( IP CAM )` removed, whitespace collapsed, uppercase), the ATCS URL is appended as a second source and the ATCS row is marked used.
- Every unused ATCS camera is appended as `atcs-<id>`, with `source: "atcs"`, `dinas: "DISHUB"`, the ATCS location coordinates, its `kecamatan`, and one ATCS stream.

`stream_cctv` stays the primary URL (Pelindung for matches, ATCS for new cameras), so old clients keep working. `kecamatan` and `corridors` behave exactly as before; ATCS-only corridors are listed in `corridors.json`.

**Liveness.** `check_stream()` follows a master playlist to its first variant, reads `#EXT-X-MAP` for fMP4, and checks the init and newest segment. Pelindung TS still uses `HEAD`; ATCS fMP4 uses `GET` because mediamtx answers `HEAD` with 404. `/api/cams` carries `live` per camera (true if any source is live) and `live` on each `streams` entry.

**Proxy.** `/hls` rewrites `URI="…"` attributes in `#EXT-X-MAP`, `#EXT-X-MEDIA`, `#EXT-X-KEY`, `#EXT-X-I-FRAME-STREAM-INF` and `#EXT-X-PART`, so ATCS fMP4 plays through the same local proxy as Pelindung TS. See [`../hls-proxy/feature.md`](../hls-proxy/feature.md).

**The wall.** The current player still starts from `stream_cctv`; `UI6` moves it to `streams` and switches source on a failed rebuild. Until then, the 18 ATCS-only cameras play (after the proxy and liveness changes) and the 11 matches still use Pelindung first.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `fetch_atcs.py` → `atcs.json` | BACKEND | Rebuilt by hand, not by the server. |
| `server.py` — `load_atcs()`, `merged_cams()`, `streams` on `/api/cams` | BACKEND | Merge is per request; 454 objects, cheap. |
| `server.py` — `check_stream()` | BACKEND | Master playlists and fMP4, per-source liveness. |
| `/hls` — fMP4 `URI` rewrite | BACKEND | `#EXT-X-MAP` is the one that matters here. |
| `index.html` — source fallback | UI | [`UI6`](../../../TASKS.md); one tile per camera. |
| `corridors.json` — `atcs-…` ids | BACKEND | Paskal/Cipaganti → Tol Pasteur; Buah Batu/Batununggal → Tol Buahbatu; Sumatera–Lembong → Alun-Alun. |

## 4. Decisions

- **Combine, don't replace.** Pelindung has 436 cameras; ATCS has 29 and is only 22/29 online. Dropping either loses coverage.
- **Exact-name dedupe only.** The 11 exact matches are the same camera; merging them avoids duplicate tiles. Near-duplicates that differ by a suffix (for example ATCS `SP CIPAGANTI` vs Pelindung `SP CIPAGANTI PTZ`) stay separate until the owner reviews the list; a fuzzy merge could hide a real second view.
- **ATCS is an alternate, not the primary.** ATCS has 2 s fMP4 and valid TLS, but lower resolution and a smaller, partly offline set. Pelindung remains the base; the UI tries the ATCS alternate when the primary fails (UI6).
- **No runtime catalog scrapes.** `atcs.json` is committed like `cams.json`; the server never calls the ATCS Ajax endpoints while serving the wall.
- **Offline ATCS cameras stay in the data.** The live-only toggle hides them; removing them from the list would make a temporary 404 look permanent.
- **Re-streaming is still an owner decision.** No ATCS terms were found; `OWNER3` records the answer. This is the same question as `OWNER2` for Pelindung.

## 5. Config and ops

```bash
python3 fetch_atcs.py   # ~45 requests, ~20 s, writes atcs.json
```

Run it when ATCS adds or removes cameras or moves a location. It needs `kec_osm.json` for the kecamatan assignment; run `python3 fetch_kec.py` first only if that file is missing. The server reads `atcs.json` on every `/api/cams` request, so no restart is needed after a refresh. A code change to `server.py` still needs a restart.

`atcs.json` is data; `fetch_atcs.py` is the only writer. The ATCS endpoints are unauthenticated and public; keep the 0.3 s gap and do not run the script in a loop.

## 6. Attachments

None.
