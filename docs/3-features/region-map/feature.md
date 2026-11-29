# Region map
> Every camera placed in a kecamatan once, committed, so the wall never geocodes.

*Rev 2026-11-30. Plan: none — shipped before the structure landed. Tasks: —.*

**Status:** done

---

## 1. What it is

`regions.json` maps each camera `id` to a district name. The wall reads it on every `/api/cams` call and never asks a geocoder at runtime. Two scripts produce it: `fetch_kec.py` downloads the district boundaries, `build_regions.py` assigns each camera.

## 2. How it works

**`fetch_kec.py`** asks Nominatim for each of the 30 districts (`q=Kecamatan <name>, Kota Bandung, Jawa Barat`, `polygon_geojson=1`, `limit=3`), keeps the first result whose `class` is `boundary` and `type` is `administrative`, and writes `kec_osm.json` with `name`, `osm_id`, `display`, and `geometry`. It waits 1.1s between requests to respect the one-request-per-second policy.

**`build_regions.py`** loads those polygons, then for each camera:

1. Reads `lng`/`lat`; a missing or non-numeric pair goes to `Tanpa lokasi`.
2. Pre-filters districts by bounding box, then tests the point with a ray-casting `in_ring` on the outer ring, rejecting points inside a hole ring.
3. On a hit, assigns that district.
4. On no hit — three city-edge cameras — assigns the district with the nearest polygon vertex.
5. Writes `regions.json` with `indent=1` and prints the per-district counts.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `fetch_kec.py`, `build_regions.py`, `kec_osm.json`, `regions.json` | BACKEND | Rebuilt by hand, not by the server. |
| `regions.json` → `kecamatan` on every camera | BACKEND | Missing id falls back to `Tanpa lokasi`. |
| District chips and tile labels | UI | [`../region-filter/feature.md`](../region-filter/feature.md). |

## 4. Decisions

- **OSM, not GADM.** GADM's ADM3 data has 10–27 vertices per district, so borders land in the wrong place. OSM relations carry the real outline.
- **Point-in-polygon, not nearest centroid.** A centroid test would put half of Bandung in the wrong district.
- **Nearest vertex as the fallback.** Only for points outside every polygon; it keeps the city-edge cameras in a plausible district instead of an "unknown" bucket.
- **Commit the output.** Rebuilding needs Nominatim and 35 seconds; normal runs must not depend on either.

## 5. Config and ops

```bash
python3 fetch_kec.py      # ~35s, writes kec_osm.json
python3 build_regions.py  # writes regions.json and prints counts
```

Run them in that order, only when boundaries change or the city adds cameras outside the current map. The Nomad-ish `User-Agent` in `fetch_kec.py` carries a contact address, as Nominatim requires.

## 6. Attachments

`debug_map.png` and `debug_map_preview.svg` were scratch renders from the first pass and are gitignored. A committed district map belongs in [`assets/`](assets/) if this doc next changes.
