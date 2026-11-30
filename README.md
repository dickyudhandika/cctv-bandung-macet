# pelindung-wall

An anti-macet (anti-traffic-jam) app for people visiting Bandung: see the live roads,
spot the jam, take another way. Visitors first, locals second. Why and for whom:
[`docs/0-strategy.md`](docs/0-strategy.md).

Today it is a local wall of the city's public CCTV feeds, grouped by the corridor a visitor names, with kecamatan for locals. It combines Pelindung's 436 cameras with ATCS Dishub's 29 (454 after exact-name dedupe). Route suggestions are planned, not built.

Runs on `python3`, no dependencies, no accounts, nothing recorded.

```bash
git clone git@github.com:dickyudhandika/pelindung-wall.git
cd pelindung-wall
python3 server.py          # → http://localhost:8765
```

The server fetches the camera list on first start, probes which streams are actually
alive, and proxies the HLS manifests and segments — the Pelindung origin only allows
`Access-Control-Allow-Origin: pelindung.bandung.go.id`, so a browser cannot play it
cross-origin without that proxy. ATCS also goes through the same proxy.

## Controls

- corridor chips — first-level filter; counts are live cameras
- kecamatan select — filter to one district, for locals
- 2×2 … 6×6 — tiles per page
- ← / → — previous / next page
- `auto` — advance page every 15s
- click a tile — solo it; `Esc` — back to the grid
- `⟳` — re-probe which cameras are alive

## How the data works

- `https://pelindung.bandung.go.id:8443/api/cek` returns 436 cameras with
  `cctv_name`, `lat`, `lng`, `stream_cctv` (HLS `.m3u8`). Public, no auth.
- ATCS Dishub's public Ajax endpoints (`/ajax/lokasi`, `/ajax/cctv-list`,
  `/ajax/cctv-info`) return 29 cameras across 15 intersections; `fetch_atcs.py`
  writes them to [`atcs.json`](atcs.json). 11 names exactly match Pelindung and
  become alternate streams; 18 are new angles. One tile per camera.
- The Pelindung header says "436 CCTV ONLINE"; in practice ~289 serve a live segment.
  ATCS had 22 of 29 online at check. The liveness probe follows master playlists and
  handles both TS and fMP4.
- Pelindung streams are ~640×480, 14s TS segments; ATCS is 640×480, 2s fMP4. The page
  size is the bandwidth throttle.
- Districts come from OSM boundaries via Nominatim, assigned once and committed to
  [`regions.json`](regions.json). ATCS-only districts are baked into `atcs.json`.

## Rebuilding the region map (only needed if boundaries change)

```bash
python3 fetch_kec.py      # OSM/Nominatim polygons for the 30 kecamatan → kec_osm.json
python3 build_regions.py  # point-in-polygon assign every camera → regions.json
```

`fetch_kec.py` is rate-limited to 1 request/s (Nominatim policy) and takes ~35s.
`build_regions.py` prints the per-kecamatan counts; cameras that fall outside every
polygon (3 city-edge cameras) go to the nearest boundary, one camera has no coords.

## Refreshing the ATCS catalog (only needed if ATCS changes)

```bash
python3 fetch_atcs.py   # 15 locations + 29 cameras, ~45 requests → atcs.json
```

It needs `kec_osm.json` for the ATCS-only kecamatan assignment and keeps a 0.3s gap
between requests. The server reads `atcs.json` per request, so no restart is needed.

## Files

| file | purpose |
|---|---|
| `server.py` | static page + merged camera API + HLS proxy |
| `index.html` | the wall UI |
| `regions.json` | camera id → kecamatan |
| `kec_osm.json` | kecamatan boundary polygons (OSM, via Nominatim) |
| `cams.json` | cached camera list from the city API |
| `atcs.json` | ATCS Dishub catalog (29 cameras, 11 alternate streams, 18 new angles) |
| `corridors.json` | visitor corridors → camera ids |
| `fetch_kec.py`, `build_regions.py` | boundary fetch + assignment |
| `fetch_atcs.py` | ATCS catalog refresh |

## Caveats

- Source coordinates are approximate. A handful of cameras sit within a few hundred
  metres of a district border, so their grouping can be off by one kecamatan.
- ATCS is partial: 22 of 29 streams were online at check time and there is no exact
  ATCS camera for Alun-Alun 02. Its re-streaming terms were not found (`OWNER3`).
- `server.py` disables TLS verification for the Pelindung origin (`CERT_NONE`); the
  proxy stays bound to `127.0.0.1` for that reason. `BACKEND3` in [`TASKS.md`](TASKS.md) tracks it.
- hls.js is loaded from jsDelivr, pinned at 1.5.17.
- The upstream API is an undocumented government endpoint with no stability promise.

## Working on this repo

- [`AGENTS.md`](AGENTS.md) — rules: setup, lanes, pre-flight, naming conventions.
- [`SETUP.md`](SETUP.md) — which agent and model run the UI and BACKEND lanes.
- [`TASKS.md`](TASKS.md) — the work queue and log.
- [`docs/`](docs/README.md) — strategy, ideas, plans, and feature docs. Start at
  [`docs/0-strategy.md`](docs/0-strategy.md) for what and why, and
  [`docs/3-features.md`](docs/3-features.md) for what ships.

## License

MIT — see [`LICENSE`](LICENSE).
