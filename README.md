# Bandung CCTV wall (local)

Wall viewer for the public Bandung city CCTV feeds (`pelindung.bandung.go.id`),
grouped by kecamatan instead of the API's arbitrary order.

## Run

```bash
git clone git@github.com:dickyudhandika/pelindung-wall.git
cd pelindung-wall
python3 server.py          # → http://localhost:8765
```

No dependencies. The server fetches the camera list on first start, probes which
streams are actually alive, and proxies the HLS manifests/segments (the origin only
allows `Access-Control-Allow-Origin: pelindung.bandung.go.id`, so a browser can't
play them cross-origin without this).

## Controls

- region chips — filter to one kecamatan (counts are live cameras)
- 2×2 … 6×6 — tiles per page
- ← / → — previous / next page
- `auto` — advance page every 15s
- click a tile — solo it; `Esc` — back to the grid
- `⟳` — re-probe which cameras are alive

## How the data works

- `https://pelindung.bandung.go.id:8443/api/cek` returns all 436 cameras with
  `cctv_name`, `lat`, `lng`, `stream_cctv` (HLS `.m3u8`). Public, no auth.
- The site header says "436 CCTV ONLINE"; in practice ~289 serve a live segment.
  The wall's liveness check downloads the manifest and HEADs its newest segment.
- Streams are ~640×480, ~130 kbps median, 14s segments. All 289 live ≈ 38 Mbps.

## Rebuilding the region map (only needed if boundaries change)

```bash
python3 fetch_kec.py      # OSM/Nominatim polygons for the 30 kecamatan → kec_osm.json
python3 build_regions.py  # point-in-polygon assign every camera → regions.json
```

`fetch_kec.py` is rate-limited to 1 request/s (Nominatim policy) and takes ~35s.
`build_regions.py` prints the per-kecamatan counts; cameras that fall outside every
polygon (3 city-edge cameras) go to the nearest boundary, one camera has no coords.

Source coordinates are approximate. A handful of cameras sit within a few hundred
metres of a district border, so their grouping can be off by one kecamatan.

## Files

| file | purpose |
|---|---|
| `server.py` | static page + camera API + HLS proxy |
| `index.html` | the wall UI |
| `regions.json` | camera id → kecamatan |
| `kec_osm.json` | kecamatan boundary polygons (OSM, via Nominatim) |
| `cams.json` | cached camera list from the city API |
| `fetch_kec.py`, `build_regions.py` | boundary fetch + assignment |
