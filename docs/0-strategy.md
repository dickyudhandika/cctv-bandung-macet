# pelindung-wall — Strategy
> One screen for Bandung's public CCTV, grouped the way the city is.

*Single source of truth for what and why. Where other docs conflict with this one, this one decides.*

**Status:** reviewed — evergreen source of truth; never moves to `docs/9-archive/`.

---

## 1. The bet

The city publishes 436 CCTV feeds through `pelindung.bandung.go.id`. The site plays one camera at a time and lists them in whatever order the API returns. That is fine for checking a single intersection and useless for seeing a city.

This project is a local wall: a grid of live tiles, paged, filtered by kecamatan, with a liveness check that tells you which feeds are actually serving video. It runs on the owner's machine, reads only public endpoints, and stores no video.

**Who:** the owner, watching Bandung from a desk. Second, anyone on the same machine or LAN who opens `localhost:8765`. It is not a public service and has no accounts.

**Messaging pillars:** 1. The whole city at a glance. · 2. Districts, not API order. · 3. Honest liveness — a dead feed says so.

## 2. Rules of the game

1. **Public feeds only.** The API and the streams are unauthenticated; the wall never logs in, bypasses a restriction, or retries its way around a refusal.
2. **Play through the proxy.** The stream host only allows its own origin, so every manifest and segment goes through `/hls` on localhost. Never hotlink a stream from the browser.
3. **Be a polite client.** Camera list cached for one hour, liveness for five minutes, probes at 20 workers or fewer, one segment HEAD per camera. Raising any of these is an owner decision.
4. **Read-only and ephemeral.** Nothing is recorded, stored, or republished. The only files written are the camera-list cache and the region map.
5. **One page at a time.** A page is at most 36 tiles because bandwidth is the limit: all 289 live feeds at once is roughly 38 Mbps. The grid is a window, not a wall of everything.
6. **Liveness is a hint.** A green dot means a manifest parsed and its newest segment had bytes at probe time; the tile can still fail. The UI says "offline" or "stream error" rather than pretending.

## 3. Stages and gates

| Stage | What ships | Gate to continue |
|---|---|---|
| Wall | Grid of tiles, paging, solo, auto-advance, live-only filter | The wall plays live feeds on localhost with no console errors |
| Regions | Kecamatan chips with live counts, search, grouping | Every camera has a region; at most 3 fall back to the nearest border |
| Hardening | TLS verification, tests for the pure helpers, reduced motion, focus rings | `TASKS.md` Phase 2 rows are all `[x]` |

## 4. Risks and kill criteria

- **The upstream disappears or changes shape.** The API is a government page with no contract. If `/api/cek` moves or stops returning `stream_cctv`, the wall has nothing to show.
- **TLS verification is off.** `server.py` uses `CERT_NONE` because the origin's chain did not verify in this environment. The proxy can therefore be pointed at a forged host; it stays bound to `127.0.0.1` for that reason. `BACKEND3` exists to close this.
- **Coordinates are approximate.** A handful of cameras sit within a few hundred metres of a district border, so a camera can be filed one kecamatan off. The three city-edge cameras are assigned to the nearest boundary by design.
- **Rebuild depends on Nominatim.** `fetch_kec.py` is rate-limited to one request per second and can change its answers; `kec_osm.json` is committed so a normal run never needs it.
- **Bandwidth.** A 6 × 6 page is roughly 4.7 Mbps. Watching several pages at once is not a supported mode.

## 5. Glossary

| Term | Meaning |
|---|---|
| **kecamatan** | District of Kota Bandung. 30 of them; the wall's top-level grouping. |
| **wall** | The whole viewer: header controls, region chips, tile grid. |
| **tile** | One camera in the grid: a `<video>` plus its name, district, and liveness dot. |
| **page** | The slice of the filtered list currently rendered — 4 to 36 tiles. |
| **solo** | Clicking a tile to show it alone in the grid; `Esc` returns. |
| **liveness probe** | Fetch the HLS manifest, take the last segment, HEAD it, treat >4 KB as alive. |
| **manifest / segment** | `.m3u8` playlist and the `.ts` chunks it lists. |
| **HLS** | HTTP Live Streaming, played with hls.js (or natively in Safari). |
| **proxy** | `/hls` in `server.py`: fetches upstream, rewrites manifest URLs to itself, re-serves. |
| **pelindung** | `pelindung.bandung.go.id`, the city's public camera page and the source of both API and streams. |
