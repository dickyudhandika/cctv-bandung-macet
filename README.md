<div align="center">
  <!-- TODO: hero image pending. Save a 6 × 6 wall screenshot at docs/3-features/camera-wall/assets/wall-6x6.png and replace this comment with:
  <img src="docs/3-features/camera-wall/assets/wall-6x6.png" alt="CCTV Bandung Macet — the 6 × 6 camera wall" />
  -->

  <h1>CCTV Bandung Macet</h1>

  <h3>See Bandung's roads before you drive them</h3>

  <p>
    An anti-macet (anti-traffic-jam) app for people visiting Bandung: a live wall of the city's public CCTV feeds, grouped the way you name the way in.<br />
    Corridors first, kecamatan for locals. Visitors first, locals second.
  </p>

  <p>
    Live feeds from <strong>Pelindung</strong>, <strong>ATCS Dishub</strong>, <strong>ATCS KBB</strong>, <strong>Dishub Kab. Bandung</strong> and <strong>Cimahi Smart City</strong>.
  </p>

  <p>
    <strong>525 cameras</strong>
    &nbsp;·&nbsp;
    <strong>Pelindung + ATCS + KBB + Kab. Bandung + Cimahi</strong>
    &nbsp;·&nbsp;
    <strong>MIT</strong>
  </p>

  <p>
    <a href="docs/3-features/combined-sources/feature.md"><img src="https://img.shields.io/badge/cameras-525-black" alt="525 cameras" /></a>
    <a href="#requirements"><img src="https://img.shields.io/badge/python-3.x-black" alt="Python 3" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-black" alt="License: MIT" /></a>
  </p>

  <p>
    <a href="docs/0-strategy.md">📖 Why</a>
    &nbsp;·&nbsp;
    <a href="#quick-start">🚀 Quick Start</a>
    &nbsp;·&nbsp;
    <a href="#controls">🎛 Controls</a>
    &nbsp;·&nbsp;
    <a href="#sources-and-credit">🙏 Sources</a>
    &nbsp;·&nbsp;
    <a href="AGENTS.md">📏 Rules</a>
  </p>
</div>

> **Today's build is the wall.** It runs on `python3`, reads public feeds, and records nothing. Rerouting is planned, not built — see [`I01`](docs/1-ideas/I01-reroute-around-jams.md).

---

## Why a wall?

Bandung already films its own roads: 436 Pelindung feeds, 29 ATCS Dishub feeds, the Lembang/Padalarang subset of ATCS KBB, 12 Dishub Kab. Bandung feeds and 17 Cimahi Smart City channels, for 525 cameras after exact-name dedupe. About 341 served video at the 2026-12-02 check before Cimahi; the share varies.

The official page shows one camera at a time, in whatever order the API returns, and assumes you already know which junction to check. A visitor doesn't. That gap is the product: a wall you can scan, grouped by the way you came in.

| What exists today | The catch |
|---|---|
| One camera at a time | You must already know the junction |
| API order | Nothing is grouped the way a visitor thinks |
| No liveness signal | A dead feed looks like a quiet road |
| **CCTV Bandung Macet** | 525 feeds in corridors, live/offline stated, one page at a time |

## How it works

Three parts, no install:

1. **The feeds** — Pelindung (`pelindung.bandung.go.id`), ATCS Dishub, ATCS KBB (`atcs.bandungbaratkab.go.id`), Dishub Kab. Bandung and Cimahi Smart City. All are public and unauthenticated; `cams.json`, `atcs.json`, `kbb.json`, `kab.json` and `cimahi.json` keep a catalog on disk.
2. **`server.py`** — merges the catalogs into one list, caches it for an hour, probes liveness for five minutes, serves `/api/cams` and `/api/corridors`, and proxies every manifest and segment through `/hls`.
3. **`index.html`** — the wall: corridor chips, a kecamatan select, search, a 4–36 tile grid, one hls.js player per live tile, and a watchdog that rebuilds a stalled stream.

```text
feeds → merge → /api/cams → liveness probe → corridor + kecamatan filter → tile grid
```

- **Liveness is a hint.** A feed counts as live when its manifest parses and its newest segment has bytes. `[LIVE]` says so; a dead feed gets `[OFFLINE]` and a dashed frame, never a frozen picture pretending to be live.
- **Source fallback.** 11 ATCS cameras are exact matches for a Pelindung camera and travel as an alternate stream, so the tile keeps one slot. [`UI6`](TASKS.md) wires the switch from the first live source to the next.
- **Polite by default.** The camera list is cached for an hour, liveness for five minutes, probes run 20 at a time, and nothing is recorded.

## What this is not

- **Not a route planner yet.** The wall helps you see; choosing a different way is captured in [`I01`](docs/1-ideas/I01-reroute-around-jams.md), not built.
- **Not a recording service.** No accounts, no writes from the browser, no video stored or republished.
- **Not a public deployment.** The server binds to `127.0.0.1`; re-streaming terms are still an owner question (`OWNER2`, `OWNER3`).
- **Not an official city product.** It reads public feeds and does not speak for Pemkot Bandung or Dishub.

## Quick Start

### 1. Clone the repo

```sh
git clone git@github.com:dickyudhandika/cctv-bandung-macet.git
cd cctv-bandung-macet
```

### 2. Run the server

```sh
python3 server.py          # → http://localhost:8765
python3 server.py 9000     # a different port
```

There is no install step, no build step, and no dependencies beyond Python 3.

### 3. Open the wall

Go to `http://localhost:8765` and pick a corridor. The server fetches the camera list at startup and probes liveness on the first `/api/cams` request, so the wall can take a moment to fill. The `⟳` button re-probes on demand.

## Requirements

| Component | Requirement |
|---|---|
| **Python** | 3.x, standard library only — `http.server`, `urllib`, `ssl`, `json` |
| **Browser** | One that plays HLS: hls.js 1.5.17 from jsDelivr, or native playback in Safari |
| **Network** | Access to `pelindung.bandung.go.id` and ATCS; both are reached through the local proxy |
| **Disk** | The committed JSON. The only file the server writes is the camera-list cache |

## Controls

`live only` is checked by default, so the wall opens on feeds that answered the probe.

| Control | What it does |
|---|---|
| **Corridor chips** | First-level filter. Counts are live cameras in the current pool; clicking again clears it |
| **Kecamatan select** | Second-level filter for locals; choosing one clears the corridor |
| **Search** | Filters by camera name or agency (`dinas`) |
| **Live only** | Hide feeds that failed the probe |
| **2 × 2 … 6 × 6** | Tiles per page; 4 × 4 by default |
| **← / → / page** | Previous, next, and the current page of the filtered list |
| **`auto`** | Advance one page every 15 s |
| **Click a tile** | Solo it; `Esc` returns to the grid |
| **`⟳`** | Re-probe which cameras are alive now |
| **Theme** | `auto`, `light`, or `dark`; dark by default |

## The data

| Source | What it gives | Count |
|---|---|---|
| **Pelindung** | `cctv_name`, coordinates, `stream_cctv` HLS; public, no auth | 436 cameras |
| **ATCS Dishub** | 15 intersections, 2 s fMP4; 11 exact-name matches become alternates, 18 are new angles | 29 cameras |
| **ATCS KBB** | 58 listed; 42 Lembang/Padalarang cameras kept, HLS 1280×720, CC BY 4.0 | 42 cameras |
| **Dishub Kab. Bandung** | 12 Soreang/south cameras, HLS/TS with 68 s segments | 12 cameras |
| **Cimahi Smart City** | 17 active channels, HLS via the go2rtc origin; coordinates hand-maintained | 17 cameras |
| **Merged** | One tile per camera; `streams` carries every source | 525 cameras |
| **Kecamatan** | OSM boundaries via Nominatim, point-in-polygon per camera | 30 districts |
| **Corridors** | Thirteen visitor corridors in `corridors.json`, hand-editable | 13 corridors |

At the 2026-12-02 check before Cimahi, 341 of 508 cameras served video: 279 Pelindung, 14 ATCS-only, 36 KBB and all 12 Kab. Bandung. The header counts what is live right now, not what the catalog lists.

### Refreshing the data

Only needed when boundaries or the ATCS catalog change:

```sh
python3 fetch_kec.py       # OSM/Nominatim polygons → kec_osm.json (~35 s, 1 req/s)
python3 build_regions.py   # point-in-polygon assignment → regions.json
python3 fetch_atcs.py      # ATCS locations + cameras → atcs.json (~20 s)
python3 fetch_kbb.py       # ATCS KBB → kbb.json (42 corridor cameras of 58)
python3 fetch_kab.py       # Dishub Kab. Bandung → kab.json (12 cameras)
python3 fetch_cimahi.py    # Cimahi Smart City → cimahi.json (17 channels, hand coordinates)
```

`fetch_kec.py` respects Nominatim's 1 request/s policy, and `fetch_atcs.py` keeps a 0.3 s gap. The server reads the JSON catalogs per request, so a refreshed catalog needs no restart; a change to `server.py` does.

## What's included

- **Camera wall**: a paged 4–36 tile grid with solo, keyboard paging, auto-advance, and a stall watchdog.
- **Corridor and region filter**: visitor corridors first with live counts, then a kecamatan select for locals.
- **Liveness probe**: manifest plus newest segment, 20 at a time, cached five minutes, forceable from `⟳`.
- **HLS proxy**: `/hls` re-serves manifests and segments from localhost, with TS and fMP4 URLs rewritten.
- **Combined upstreams**: 525 cameras from Pelindung, ATCS Dishub, ATCS KBB, Dishub Kab. Bandung and Cimahi Smart City; 11 Pelindung tiles carry an ATCS alternate.
- **Region map**: every camera assigned to a kecamatan by point-in-polygon, committed as `regions.json`.

### What you get

```text
cctv-bandung-macet/
  server.py               # static page + /api/cams + /api/corridors + /hls proxy
  index.html              # the wall: header, corridor chips, tile grid, players
  regions.json            # camera id → kecamatan
  corridors.json          # thirteen visitor corridors → camera ids
  kec_osm.json            # kecamatan boundary polygons (OSM)
  cams.json               # cached Pelindung camera list
  atcs.json               # ATCS Dishub catalog (29 cameras)
  kbb.json                # ATCS KBB subset (42 of 58 cameras)
  kab.json                # Dishub Kab. Bandung catalog (12 cameras)
  cimahi.json             # Cimahi Smart City catalog (17 channels)
  fetch_kec.py            # refresh boundaries (Nominatim, 1 req/s)
  build_regions.py        # assign every camera to a district
  fetch_atcs.py           # refresh the ATCS catalog
  fetch_kbb.py            # refresh the KBB subset
  fetch_kab.py            # refresh the Kab. Bandung catalog
  fetch_cimahi.py         # refresh the Cimahi catalog
  DESIGN.md               # design system, generated by ds4a (terminal tone)
  AGENTS.md               # rules: setup, lanes, pre-flight, naming
  SETUP.md                # which agent + model run each role
  TASKS.md                # the work queue + Log
  skills-lock.json        # optional agent-skill pins (skills are gitignored)
  docs/
    0-strategy.md         # the bet, rules, risks, glossary
    1-ideas/              # raw ideas, captured before any plan
    2-plans/              # build scopes
    3-features/           # one folder per feature: detail + assets
    3-features.md         # the feature catalog
    4-contract-requests.md # UI → BACKEND asks
    9-archive/            # finished one-off docs
```

## Rules at a Glance

The full text is in [`AGENTS.md`](AGENTS.md).

| Rule | What it says |
|---|---|
| **0 · Setup** | Read `SETUP.md`; a blank cell, a new person, or a missing role starts the setup interview |
| **1 · Pre-flight** | Find your lane, read `TASKS.md`, take the first ready task, stop if it is not yours |
| **2 · Stay in your lane** | Edit only your lane's files; cross-lane needs become a contract request or a queued task |
| **3 · Plans are grilled** | A plan becomes one-lane tasks before any code |
| **4 · Flag done** | `[x]` and move to **Done**, a dated line in the Log, then pre-flight again |
| **5 · Ideas are captured** | Into `docs/1-ideas/`, never built directly |
| **6 · Skills live in one place** | `.claude/skills/<name>/SKILL.md`, local only and gitignored |
| **7 · Delegate inside the session** | Use the harness's own delegation; open a new session only when asked |

## Caveats

- The upstream API is an undocumented government endpoint with no stability promise. If `/api/cek` moves or stops returning `stream_cctv`, the wall has nothing to show.
- `server.py` verifies upstream TLS with Python's default CA store (hostname checked). `/hls` still accepts any http(s) target, so the proxy stays bound to `127.0.0.1`.
- Coordinates are approximate: a handful of cameras sit within a few hundred metres of a district border, so their grouping can be one kecamatan off. Three city-edge cameras use the nearest boundary; one has no coordinates.
- Corridor names are a draft seeded from camera names, not yet approved by the owner ([`OWNER1`](TASKS.md)).
- ATCS is partial: 22 of 29 streams were online at check, 7 returned 404, and there is no exact ATCS camera for Alun-Alun 02. Re-streaming terms are open ([`OWNER3`](TASKS.md)).
- ATCS source fallback is not wired in the UI yet ([`UI6`](TASKS.md)); matched cameras still start from Pelindung.
- A 6 × 6 page is roughly 4.7 Mbps. Watching several pages at once is not a supported mode.
- hls.js is loaded from jsDelivr, pinned at 1.5.17.

## Sources and credit

This wall exists because five public camera services publish their feeds:

- **[Pelindung](https://pelindung.bandung.go.id)** — Pemkot Bandung's public camera page. It supplies the base catalog of 436 cameras: `cctv_name`, coordinates, and an HLS `stream_cctv`.
- **[ATCS Dishub](https://atcs-dishub.bandung.go.id)** — Dishub Kota Bandung's traffic-control camera set: 29 cameras across 15 intersections, 2 s fMP4. Eleven exact-name matches become alternates; 18 add new angles.
- **[ATCS Dishub KBB](https://atcs.bandungbaratkab.go.id)** — Dishub Kabupaten Bandung Barat: 58 listed; the 42 Lembang/Padalarang cameras are used, HLS 1280×720, player declares CC BY 4.0 (DISHUB KBB).
- **[Dishub Kab. Bandung](https://dishub.bandungkab.go.id/cctv)** — 12 Soreang/south cameras, HLS/TS with 68-second segments.
- **[Cimahi Smart City](https://smartcity.cimahikota.go.id/cctv)** — Diskominfo Kota Cimahi: 17 active channels, HLS via its go2rtc origin. The API has no coordinates; `cimahi.json` carries a hand table.

All five are public and unauthenticated. The wall reads them as a polite client, caches their lists, and does not claim affiliation with any agency. If you build on this, credit Pelindung, ATCS Dishub, ATCS KBB (CC BY 4.0), Dishub Kab. Bandung and Cimahi Smart City too.

## Documentation

- **Start here**: [`docs/0-strategy.md`](docs/0-strategy.md) · [`docs/3-features.md`](docs/3-features.md)
- **Process**: [`AGENTS.md`](AGENTS.md) · [`SETUP.md`](SETUP.md) · [`TASKS.md`](TASKS.md)
- **Feature detail**: [`docs/3-features/`](docs/3-features/) · **Ideas**: [`docs/1-ideas/`](docs/1-ideas/README.md)
- **Agent skills** (optional, local only): `grilling` · `grill-me` — see `AGENTS.md` Rule 6

## Contributing

Follow the rules in [`AGENTS.md`](AGENTS.md): capture ideas in `docs/1-ideas/`, plan in `docs/2-plans/`, and update the docs with your change. No commit unless the owner asks.

## License

MIT — see [`LICENSE`](LICENSE).
