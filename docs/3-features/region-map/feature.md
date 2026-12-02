# Region map
> Every camera placed in a kecamatan once, committed, so the wall never geocodes.

*Rev 2026-12-02. Plan: [`location-map-picker`](../../9-archive/location-map-picker.md) for `/api/regions`; the rest shipped before the structure landed. Tasks: `BACKEND14`.*

**Status:** done

---

## 1. What it is

`regions.json` maps each camera `id` to a district name. The wall reads it on every `/api/cams` call and never asks a geocoder at runtime. Two scripts produce it: `fetch_kec.py` downloads the district boundaries, `build_regions.py` assigns each camera.

`GET /api/regions` serves the same boundaries as drawable geometry for the map panel: 30 simplified Kota Bandung kecamatan polygons, four dashed outer zones for `Lembang (KBB)`, `Padalarang (KBB)`, `Soreang (Kab.)` and `Cimahi`, Bandung Raya `bounds`, and eight landmark anchors. It reads only committed files and never calls an upstream.

## 2. How it works

**`fetch_kec.py`** asks Nominatim for each of the 30 districts (`q=Kecamatan <name>, Kota Bandung, Jawa Barat`, `polygon_geojson=1`, `limit=3`), keeps the first result whose `class` is `boundary` and `type` is `administrative`, and writes `kec_osm.json` with `name`, `osm_id`, `display`, and `geometry`. It waits 1.1s between requests to respect the one-request-per-second policy.

**`build_regions.py`** loads those polygons, then for each camera:

1. Reads `lng`/`lat`; a missing or non-numeric pair goes to `Tanpa lokasi`.
2. Pre-filters districts by bounding box, then tests the point with a ray-casting `in_ring` on the outer ring, rejecting points inside a hole ring.
3. On a hit, assigns that district.
4. On no hit — three city-edge cameras — assigns the district with the nearest polygon vertex.
5. Writes `regions.json` with `indent=1` and prints the per-district counts.

**`GET /api/regions`** (`server.py`) builds the map payload once, caches it in `_state["regions"]`, and returns:

```json
{
  "bounds": [minLng, minLat, maxLng, maxLat],
  "landmarks": [{"name": "ALUN-ALUN", "center": [lng, lat]}],
  "regions": [
    {"id": "andir", "name": "Andir", "kind": "kecamatan",
     "bbox": [minLng, minLat, maxLng, maxLat], "center": [lng, lat],
     "rings": [[[lng, lat], "...", [lng, lat]]]}
  ]
}
```

1. Reads `kec_osm.json` and normalizes every district name with `build_regions.pretty()`, so `Astanaanyar` becomes `Astana Anyar` and matches `/api/cams` `kecamatan`.
2. Keeps each outer ring, closes it, and simplifies it with pure-Python Douglas-Peucker at `0.0008°` (~90 m). The 9,156 source vertices become 698; the full payload is ~24.7 KB.
3. Emits each district with `kind: "kecamatan"`, its `bbox`, an area centroid `center`, and `rings`.
4. Builds one `kind: "area"` zone per outer label: the convex hull of that label's `kbb.json`/`kab.json`/`cimahi.json` cameras, scaled outward by `0.01°` (~1.1 km) so stacked coordinates (six Soreang cameras share one point) stay clickable. Ids are `lembang`, `padalarang`, `soreang`, `cimahi`.
5. Unions every region bbox into `bounds` and pads it by `0.01°` (~29.8 × 28.2 km of geometry becomes ~33 × 32.5 km of frame).
6. Adds landmark anchors: four fixed city labels (`ALUN-ALUN`, `DAGO`, `PASTEUR`, `BUAHBATU`) plus the centre of each outer zone (`LEMBANG`, `PADALARANG`, `SOREANG`, `CIMAHI`).

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `fetch_kec.py`, `build_regions.py`, `kec_osm.json`, `regions.json` | BACKEND | Rebuilt by hand, not by the server. |
| `regions.json` → `kecamatan` on every camera | BACKEND | Missing id falls back to `Tanpa lokasi`. |
| `GET /api/regions` → polygons, outer zones, bounds, landmarks | BACKEND | Cached for the process lifetime; no upstream request. |
| District chips and tile labels | UI | [`../region-filter/feature.md`](../region-filter/feature.md). |
| Map panel, pins, area picking, zoom/pan | UI | [`../location-map-picker/feature.md`](../location-map-picker/feature.md) (`UI11`). |

## 4. Decisions

- **OSM, not GADM.** GADM's ADM3 data has 10–27 vertices per district, so borders land in the wrong place. OSM relations carry the real outline.
- **Point-in-polygon, not nearest centroid.** A centroid test would put half of Bandung in the wrong district.
- **Nearest vertex as the fallback.** Only for points outside every polygon; it keeps the city-edge cameras in a plausible district instead of an "unknown" bucket.
- **Commit the output.** Rebuilding needs Nominatim and 35 seconds; normal runs must not depend on either.
- **`0.0008°` Douglas-Peucker, not raw OSM rings.** It drops 92% of the vertices while every district stays within `0.0008°` of its OSM outline (worst measured bbox shift `0.00077°`), which keeps the inline SVG small.
- **Hull plus padding for the outer zones, not extra OSM fetches.** `kbb.json`, `kab.json` and `cimahi.json` already say which cameras exist outside the city; a dashed approximate zone is honest about that boundary and matches the design system's absence idiom.
- **Bounds from geometry files, not `/api/cams`.** The endpoint stays offline and stable regardless of liveness.
- **Cache for the process lifetime.** The geometry changes only when the committed files change, which already needs a BACKEND task and a restart.

## 5. Config and ops

```bash
python3 fetch_kec.py      # ~35s, writes kec_osm.json
python3 build_regions.py  # writes regions.json and prints counts
python3 -m unittest       # region geometry contract and /api/regions
```

Run the first two in that order, only when boundaries change or the city adds cameras outside the current map. The Nomad-ish `User-Agent` in `fetch_kec.py` carries a contact address, as Nominatim requires. `/api/regions` needs no rebuild: it reads `kec_osm.json`, `kbb.json`, `kab.json` and `cimahi.json` on its first request.

## 6. Attachments

`debug_map.png` and `debug_map_preview.svg` were scratch renders from the first pass and are gitignored. A committed district map belongs in [`assets/`](assets/) if this doc next changes.
