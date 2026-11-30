# Raw notes — Pelindung (pelindung.bandung.go.id)

Pulled 2026-11-30. Source: a web-fetch subagent's report plus web search snippets. This is a summary of what the fetch returned, **not** a verbatim page capture. No SEO data source was connected, so `seo/` is empty by design.

## Fetch results

- `https://pelindung.bandung.go.id/` → HTTP 200, 59 characters, only text: "PELINDUNG - PEMANTAUAN LINGKUNGAN KOTA BANDUNG". Page is JavaScript-rendered or empty. Features, camera count and terms **not verifiable** from this fetch.
- `https://pelindung.bandung.go.id:8443/` → HTTP 200, `application/json`, `{"message":"Welcome"}` (API root).
- Naming differs by source: page title says "Pemantauan Lingkungan" (environment); Carmudi calls it "Pemantauan Lalu Lintas Kota Bandung (Pelindung)".

## Third-party descriptions (not the product's own words)

- Carmudi, 23 Jan 2024 — https://www.carmudi.co.id/journal/cctv-live-bandung-cara-pantau-lalu-lintas-terkini-secara-langsung/ : Pelindung "182" camera links; ATCS "57" publicly accessible links. Usage: "choose a camera from the list on the left, or search in the search box". No map mentioned. About 50 camera names listed, several are landmarks: "CCTV ALUN-ALUN_02", "CCTV TERMINAL DAGO 01", "CCTV PUSDAI 01", "CCTV BALAIKOTA 01". Carmudi footer: no terms for the feeds.
- romisaputra.com, Sep 2024 (personal blog, AdSense): website, pick camera from list, search; claims ~182 cameras, managed by Pemkot Bandung (blog's claim, unverified).
- VOI (search snippet): 357 points, citing website.bandung.go.id. Date not captured.
- Official city portal (search snippet): "PELINDUNG is an application developed by Diskominfo Bandung… CCTV footage in this application is real-time."

## Own observation (this repo, not re-run today)

- `cams.json` (cached 2026-11-29 23:33): 436 cameras. `dinas` field: DISKOMINFO 324, DPKP3 51, DISHUB 33, DSDABM 15, "as" 6, BCH 2, DPMPTSP 2, POLRESTABES 2, PDAM 1.
- README records ~289 of 436 serving a live segment at probe time. Not re-probed for this research.
- Streams are HLS `.m3u8` on `pelindung.bandung.go.id:3443`.
