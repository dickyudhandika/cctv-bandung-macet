# pelindung-wall — Strategy
> Avoid Bandung's traffic jams: live road cameras and a different way around, built for visitors first.

*Single source of truth for what and why. Where other docs conflict with this one, this one decides.*

**Status:** reviewed — evergreen source of truth; never moves to `docs/9-archive/`.

---

## 1. The bet

People visiting Bandung lose hours to traffic they could have avoided. The city already films its roads: 436 CCTV feeds through `pelindung.bandung.go.id`, about 289 serving video at any time. But the official site plays one camera at a time, in whatever order the API returns, and assumes you already know which junction to check. A visitor doesn't.

**pelindung-wall is an anti-macet ("anti-jam") app for people visiting Bandung.** Look at the live roads, see where it is jammed, and pick another way. Outsiders first, locals second: a local already knows the shortcuts and the usual choke points, while a visitor has no one to ask and no feel for the city's layout.

Two jobs, in this order:

1. **See.** Live feeds, grouped the way a visitor names the way in — corridors first, kecamatan for locals — with an honest liveness check. *Built.*
2. **Reroute.** Suggest a different way around a jam. *Not built, and no routing data source is chosen yet — see [`I01`](1-ideas/I01-reroute-around-jams.md).*

Today's build covers job 1 only, as a wall that runs on the owner's machine. The rules and risks below describe that build. The visitor direction still raises questions the build does not answer: where it is hosted and what that does to the city's servers, and whether "jammed" is judged from video or from a traffic data source. Those are open in `I01`, not decided here.

**Who:** first, someone from outside Bandung: a tourist, a weekend visitor, a driver on unfamiliar roads, deciding where to go and when to leave. Second, locals, and the owner watching from a desk.

**Messaging pillars:** 1. See the road before you drive it. · 2. Made for visitors: areas a stranger recognises, not API order. · 3. A different way, not just a picture of the jam *(planned)*. · 4. Honest liveness — a dead feed says so.

## 2. Rules of the game

1. **Public feeds only.** The API and the streams are unauthenticated; the wall never logs in, bypasses a restriction, or retries its way around a refusal.
2. **Play through the proxy.** The stream host only allows its own origin, so every manifest and segment goes through `/hls` on localhost. Never hotlink a stream from the browser.
3. **Be a polite client.** Camera list cached for one hour, liveness for five minutes, probes at 20 workers or fewer, one segment HEAD per camera. Raising any of these is an owner decision.
4. **Read-only and ephemeral.** Nothing is recorded, stored, or republished. The only files written are the camera-list cache and the region map.
5. **One page at a time.** A page is at most 36 tiles because bandwidth is the limit: all 289 live feeds at once is roughly 38 Mbps. The grid is a window, not a wall of everything.
6. **Liveness is a hint.** A solid ink dot means a manifest parsed and its newest segment had bytes at probe time; the tile can still fail. An offline tile keeps a hollow dot and says "offline". The UI says "offline" or "stream error" rather than pretending; a real failure — a stream error or a failed camera list — is the only red on the wall.

## 3. Stages and gates

| Stage | What ships | Gate to continue |
|---|---|---|
| Wall | Grid of tiles, paging, solo, auto-advance, live-only filter | The wall plays live feeds on localhost with no console errors |
| Regions | Kecamatan chips with live counts, search, grouping | Every camera has a region; at most 3 fall back to the nearest border |
| Corridors | Corridor chips first with live counts; kecamatan select for locals; one group at a time | The owner approves the corridor names and cameras (`OWNER1`) |
| Hardening | TLS verification, tests for the pure helpers, reduced motion, focus rings | `TASKS.md` Phase 2 rows are all `[x]` |

## 4. Risks and kill criteria

- **The upstream disappears or changes shape.** The API is a government page with no contract. If `/api/cek` moves or stops returning `stream_cctv`, the wall has nothing to show.
- **TLS verification is off.** `server.py` uses `CERT_NONE` because the origin's chain did not verify in this environment. The proxy can therefore be pointed at a forged host; it stays bound to `127.0.0.1` for that reason. `BACKEND3` exists to close this.
- **Coordinates are approximate.** A handful of cameras sit within a few hundred metres of a district border, so a camera can be filed one kecamatan off. The three city-edge cameras are assigned to the nearest boundary by design.
- **Corridor names are a draft.** The nine corridors and their cameras were seeded from camera names (`BACKEND5`); the owner has not approved them (`OWNER1`). A wrong membership is a one-line data edit, not a code change.
- **Rebuild depends on Nominatim.** `fetch_kec.py` is rate-limited to one request per second and can change its answers; `kec_osm.json` is committed so a normal run never needs it.
- **Bandwidth.** A 6 × 6 page is roughly 4.7 Mbps. Watching several pages at once is not a supported mode.

## 5. Glossary

| Term | Meaning |
|---|---|
| **macet** | Indonesian for traffic jam. "Anti-macet" is the product's promise: help a visitor avoid one. |
| **visitor / outsider** | Someone from outside Bandung with no local knowledge of its roads. The first audience. |
| **reroute** | Suggesting another road when the usual one is jammed. Planned, not built. |
| **corridor** | A way into Bandung a visitor names — a toll gate or a known road, e.g. Tol Pasteur or Dago. The wall's first-level grouping; a camera can belong to more than one. |
| **kecamatan** | District of Kota Bandung. 30 of them; the wall's grouping for locals, one level below corridors. |
| **wall** | The whole viewer: header controls, region chips, tile grid. |
| **tile** | One camera in the grid: a `<video>` plus its name, district, and liveness dot. |
| **page** | The slice of the filtered list currently rendered — 4 to 36 tiles. |
| **solo** | Clicking a tile to show it alone in the grid; `Esc` returns. |
| **liveness probe** | Fetch the HLS manifest, take the last segment, HEAD it, treat >4 KB as alive. |
| **manifest / segment** | `.m3u8` playlist and the `.ts` chunks it lists. |
| **HLS** | HTTP Live Streaming, played with hls.js (or natively in Safari). |
| **proxy** | `/hls` in `server.py`: fetches upstream, rewrites manifest URLs to itself, re-serves. |
| **pelindung** | `pelindung.bandung.go.id`, the city's public camera page and the source of both API and streams. |
