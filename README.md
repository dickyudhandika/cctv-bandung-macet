# pelindung-wall

An anti-macet (anti-traffic-jam) app for people visiting Bandung: see the live roads,
spot the jam, take another way. Visitors first, locals second. Why and for whom:
[`docs/0-strategy.md`](docs/0-strategy.md).

Today it is a local wall of the city's public CCTV feeds, grouped by kecamatan instead
of the city API's arbitrary order. Route suggestions are planned, not built.

Runs on `python3`, no dependencies, no accounts, nothing recorded.

```bash
git clone git@github.com:dickyudhandika/pelindung-wall.git
cd pelindung-wall
python3 server.py          # → http://localhost:8765
```

The server fetches the camera list on first start, probes which streams are actually
alive, and proxies the HLS manifests and segments — the origin only allows
`Access-Control-Allow-Origin: pelindung.bandung.go.id`, so a browser cannot play them
cross-origin without that proxy.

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
- Streams are ~640×480, ~130 kbps median, 14s segments. All 289 live ≈ 38 Mbps,
  which is why the wall shows a page at a time.
- Districts come from OSM boundaries via Nominatim, assigned once and committed to
  [`regions.json`](regions.json).

## Rebuilding the region map (only needed if boundaries change)

```bash
python3 fetch_kec.py      # OSM/Nominatim polygons for the 30 kecamatan → kec_osm.json
python3 build_regions.py  # point-in-polygon assign every camera → regions.json
```

`fetch_kec.py` is rate-limited to 1 request/s (Nominatim policy) and takes ~35s.
`build_regions.py` prints the per-kecamatan counts; cameras that fall outside every
polygon (3 city-edge cameras) go to the nearest boundary, one camera has no coords.

## Files

| file | purpose |
|---|---|
| `server.py` | static page + camera API + HLS proxy |
| `index.html` | the wall UI |
| `regions.json` | camera id → kecamatan |
| `kec_osm.json` | kecamatan boundary polygons (OSM, via Nominatim) |
| `cams.json` | cached camera list from the city API |
| `fetch_kec.py`, `build_regions.py` | boundary fetch + assignment |

## Caveats

- Source coordinates are approximate. A handful of cameras sit within a few hundred
  metres of a district border, so their grouping can be off by one kecamatan.
- `server.py` disables TLS verification for the origin (`CERT_NONE`); the proxy stays
  bound to `127.0.0.1` for that reason. `BACKEND3` in [`TASKS.md`](TASKS.md) tracks it.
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
