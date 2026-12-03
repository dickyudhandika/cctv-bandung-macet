# CCTV Bandung Macet — Strategy
> Avoid Bandung's traffic jams: live road cameras and a different way around, built for visitors first.

*Single source of truth for what and why. Where other docs conflict with this one, this one decides.*

**Status:** reviewed — evergreen source of truth; never moves to `docs/9-archive/`.

---

## 1. The bet

People visiting Bandung lose hours to traffic they could have avoided. Public bodies already film its roads: 436 Pelindung feeds, 29 ATCS Dishub feeds, the Lembang/Padalarang subset of ATCS KBB, 12 Dishub Kab. Bandung feeds and 17 Cimahi Smart City channels, for **525 cameras** after exact-name dedupe. About 341 served video at one check; the share varies. But the official site plays one camera at a time, in whatever order the API returns, and assumes you already know which junction to check. A visitor doesn't.

**CCTV Bandung Macet is an anti-macet ("anti-jam") app for people visiting Bandung.** Look at the live roads, see where it is jammed, and pick another way. Outsiders first, locals second: a local already knows the shortcuts and the usual choke points, while a visitor has no one to ask and no feel for the city's layout.

Two jobs, in this order:

1. **See.** Live feeds, grouped the way a visitor names the way in — corridors first, kecamatan for locals — with an honest liveness check. *Built.*
2. **Reroute.** Suggest a different way around a jam. *Not built, and no routing data source is chosen yet — see [`I01`](1-ideas/I01-reroute-around-jams.md).*

Today's build covers job 1 only, as a wall that runs on the owner's machine. The rules and risks below describe that build. The visitor direction still raises questions the build does not answer: where it is hosted and what that does to the city's servers, and whether "jammed" is judged from video or from a traffic data source. Those are open in `I01`, not decided here.

**Who:** first, someone from outside Bandung: a tourist, a weekend visitor, a driver on unfamiliar roads, deciding where to go and when to leave. Second, locals, and the owner watching from a desk.

**Messaging pillars:** 1. See the road before you drive it. · 2. Made for visitors: areas a stranger recognises, not API order. · 3. A different way, not just a picture of the jam *(planned)*. · 4. Honest liveness — a dead feed says so.

## 2. Rules of the game

1. **Public feeds only.** Pelindung, ATCS Dishub, ATCS KBB, Dishub Kab. Bandung and Cimahi Smart City are unauthenticated public sources; the wall never logs in, bypasses a restriction, or retries its way around a refusal.
2. **Play through the proxy.** The stream hosts only allow their own origins, so every manifest and segment goes through `/hls` on localhost. Never hotlink a stream from the browser.
3. **Be a polite client.** Camera list cached for one hour, liveness for five minutes, probes at 20 workers or fewer, one segment check per source (HEAD for TS, a bounded GET for fMP4). Raising any of these is an owner decision.
4. **Read-only and ephemeral.** Nothing is recorded, stored, or republished. The only files written are the camera-list cache, the region map, and the ATCS catalog.
5. **One page at a time.** A page is at most 36 tiles because bandwidth is the limit: all live feeds at once is tens of Mbps. The grid is a window, not a wall of everything.
6. **Liveness is a hint.** `[LIVE]` means a manifest parsed and its newest segment had bytes at probe time; the tile can still fail. An offline tile says `[OFFLINE]` and gets a dashed frame. The UI says "offline" or "stream error" rather than pretending; a real failure — a stream error or a failed camera list — is the only red on the wall.

## 3. Stages and gates

**Now:** —

*One stage at a time. Every new idea is checked against it (Rule 5 in [`AGENTS.md`](../AGENTS.md)), and only the `change-direction` skill changes it (Rule 8).*

| Stage | What ships | Gate to continue |
|---|---|---|
| Wall | Grid of tiles, paging, solo, auto-advance, live-only filter | The wall plays live feeds on localhost with no console errors |
| Regions | Kecamatan chips with live counts, search, grouping | Every camera has a region; at most 3 fall back to the nearest border |
| Corridors | Corridor chips first with live counts; kecamatan select for locals; one group at a time | The owner approves the corridor names and cameras (`OWNER1`) |
| Combined | Pelindung + ATCS + ATCS KBB + Dishub Kab. Bandung + Cimahi Smart City: 525 cameras, one tile each; KBB adds Lembang/Padalarang, Kab. Bandung adds Soreang, Cimahi adds the west approach | Re-streaming terms (`OWNER2`, `OWNER3`), UI source fallback (`UI6`), UI credit/region label (`UI10`, `UI14`) |
| Hardening | TLS verification, tests for the pure helpers, reduced motion, focus rings | `TASKS.md` Phase 2 rows are all `[x]` |

## 4. Risks and kill criteria

- **The upstream disappears or changes shape.** The API is a government page with no contract. If `/api/cek` moves or stops returning `stream_cctv`, the wall has nothing to show.
- **The proxy accepts any http(s) target.** TLS verification is on (default CA store, hostname checked), but `/hls` still fetches whatever URL it is given, so the process stays bound to `127.0.0.1` and must never be exposed.
- **Coordinates are approximate.** A handful of cameras sit within a few hundred metres of a district border, so a camera can be filed one kecamatan off. The three city-edge cameras are assigned to the nearest boundary by design.
- **Corridor names are a draft.** The thirteen corridors and their cameras were seeded from camera names and source membership (`BACKEND5`, `BACKEND11`, `BACKEND15`); the owner has not approved the new `lembang`, `padalarang`, `cimahi` and `soreang` names (`OWNER1`). A wrong membership is a one-line data edit, not a code change.
- **Cibiru/Cileunyi is off the wall.** No exact public camera was found; the corridor is not shown until one exists, and one `OWNER` ask keeps the door open. The coverage check does not fail on a corridor that is not on the wall.
- **KBB is a restreamer under CC BY 4.0.** Its 42 corridor cameras are served by a datarhei restreamer; the player config declares CC BY 4.0 with author DISHUB KBB. The wall must credit it, and the terms are still an owner question.
- **Kab. Bandung is a snapshot feed.** Its 12 cameras publish 68-second TS segments; a tile can look frozen for over a minute.
- **Cimahi is a go2rtc restreamer with a short session and no coordinates.** Its HLS is public, but two of three spot-checked channels ended their session after ~15 s; liveness and the tile watchdog carry the flaky ones. The API returns null `lat`/`lng`, so the 17 points are hand-maintained, and its `rtc/api/streams` endpoint exposes internal RTSP URLs with embedded credentials — the adapter never touches it.
- **ATCS is partial and its terms are open.** 22 of 29 public ATCS streams were online at check time; 7 returned 404, and there is no exact ATCS camera for Alun-Alun 02. Its re-streaming terms were not found (`OWNER3`). The wall treats ATCS as a supplement and falls back to Pelindung, never the reverse.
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
| **tile** | One camera in the grid: a `<video>` plus its name, district, and bracketed status word. |
| **page** | The slice of the filtered list currently rendered — 4 to 36 tiles. |
| **solo** | Clicking a tile to show it alone in the grid; `Esc` returns. |
| **liveness probe** | Fetch the manifest (following a master), check the fMP4 init and the newest segment (HEAD for TS, bounded GET for fMP4), treat >4 KB as alive. |
| **manifest / segment** | `.m3u8` playlist and the `.ts` or fMP4 `.mp4` chunks it lists. |
| **upstream** | A source of the camera list and streams: Pelindung, ATCS Dishub, ATCS KBB, Dishub Kab. Bandung or Cimahi Smart City. |
| **HLS** | HTTP Live Streaming, played with hls.js (or natively in Safari). |
| **proxy** | `/hls` in `server.py`: fetches upstream, rewrites manifest URLs to itself, re-serves. |
| **pelindung** | `pelindung.bandung.go.id`, the city's public camera page and the source of both API and streams. |
