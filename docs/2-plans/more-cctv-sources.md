# More camera sources — complete the visitor corridors
> Add ATCS KBB's Lembang/Padalarang cameras and all 12 Dishub Kab. Bandung cameras, with new `lembang`, `padalarang` and `soreang` corridors. Cibiru/Cileunyi stays off the wall until a public camera exists.

*Rev 2026-12-01. Source: owner request 2026-12-01 — "is there any resource that we can use to complete our cctv stream? need more resource". Grilled 2026-12-01; decisions in §5. Related: [`I02`](../1-ideas/I02-atcs-upstream.md), [`0-strategy.md`](../0-strategy.md) §1, [`_market-and-feasibility.md`](../../competitor-profiles/_market-and-feasibility.md) §2 and §4. Strategy stays the source of truth for **what** and **why**; this doc is the build scope.*

**Status:** reviewed

**Grilled:** 2026-12-01

**Execution:** tracked in [`TASKS.md`](../../TASKS.md). This doc stays `reviewed` until every task split from it is `[x]`.

**Tasks:** `BACKEND9`–`BACKEND13` and `UI10` are **done**; `OWNER1` (corridor names) and `OWNER2` (Cibiru/Jasa Marga/terms) remain open.

**Cimahi:** split separately on 2026-12-02 as Phase 10 (`BACKEND15`, `UI14`) after the HLS re-probe; it is outside this plan's scope. See [`I05`](../1-ideas/I05-cimahi-cctv.md).

---

## 1. Goal

Every corridor on the wall has at least one live camera. The new **Lembang**, **Padalarang** and **Soreang** corridors join the existing nine. **Cibiru/Cileunyi is not a corridor** until a public camera exists; one `OWNER` ask keeps that door open. The wall stays read-only, public-feeds-only, and polite to each origin.

Not the goal: a provincial camera dump. Off-corridor sources are parked in §2; they can be a later plan.

## 2. Scope

**In:**

- **ATCS KBB**: the **Lembang/Padalarang subset** of its 58 cameras — Betrix, Pasar Lembang, Grand Hotel, Darul Hikam, Unai, Farmhouse, Orchid, Langensari; Tagog, Ciburuy, Cikamuning, Padalarang. Skip Cililin, Cipatat, Cikalong, Batujajar and other far-flung cameras.
- **Dishub Kab. Bandung**: **all 12** cameras — Soreang/Pemda, Tol Soroja, Gading Tutuka, Kopo Sayati, Rancamanyar, Ciparay, Katapang, Jembatan Tol GBI, Pom Mini, Laswi/Giriharja, Harmoni Batusari.
- New corridors **`lembang`**, **`padalarang`**, **`soreang`** in `corridors.json`; the owner reviews the names (`OWNER1`).
- **Footer source credit** and `regionLabel` on out-of-city tiles.
- A **coverage check** that gates done.
- **Third-party re-streamers** only if a public HLS is found; none is verified in this pass.

**Out (and why):**

- **Cibiru/Cileunyi corridor.** Dropped until a camera exists; no `[NO CAMERA]` chip. One `OWNER` ask remains (Q4 C, Q9 A).
- **Rancaekek, Batujajar, Cimahi, Jasa Marga.** Q10 A: no new player path, no off-corridor cameras, no 502 retries. Parked.
- **App reverse-engineering and web-player embeds.** Q8 A: only a public HLS qualifies; no app scraping.
- **Login, paid, or scraping-behind-a-restriction sources.** Strategy rule 1.
- **Recording, storing, or republishing video.** Strategy rule 4.
- **Rerouting.** Still [`I01`](../1-ideas/I01-reroute-around-jams.md).
- **Public deployment.** Still gated by re-streaming terms (`OWNER2`, `OWNER3`).

## 3. What the search found

*Observed 2026-12-01 on this machine. Research delegated to Hermes in the same session; its probes confirmed the KBB/Kab. Bandung endpoints and surfaced a Jasa Marga `jmlive` pattern, but the toll manifests returned 502/empty from here.*

**Short answer:** yes — **ATCS KBB's Lembang/Padalarang subset** and **all 12 Dishub Kab. Bandung cameras** are public HLS and usable. **Cibiru/Cileunyi has no exact public camera**, so it is off the wall. Rancaekek, Batujajar and Cimahi are parked; Jasa Marga is **off, not gated** (§3.1); third-party re-streamers are allowed only with a public HLS, and none is verified. **Nothing added is inside Kota Bandung** — 0 of the 70 candidates fall in any kecamatan polygon or within 1 km of a Pelindung camera (§3.1).

### Shortlist

| Source | Operator | Cameras | Format | Gaps it fills | Terms | Verdict |
|---|---|---:|---|---|---|---|
| **ATCS Dishub KBB** — `atcs.bandungbaratkab.go.id` + `GET /get-cctv` | Dishub Kab. Bandung Barat | **58 listed**; add the Lembang/Padalarang subset | HLS master → restreamer `memfs/<uuid>.m3u8`, 1280×720, ~0.5 Mbps | **Lembang** (Betrix, Pasar Lembang, Grand Hotel, Darul Hikam, Unai, Farmhouse, Orchid), **Padalarang/Tagog/Ciburuy** | Player config carries **CC BY 4.0**, author DISHUB KBB; site ToS not read | **Add subset** |
| **Dishub Kab. Bandung** — `dishub.bandungkab.go.id/cctv` | Dishub Kab. Bandung | **12** | HLS/TS on `cctv.bandungkab.go.id/.../hls/dishub01/<token>/s.m3u8`; ~68 s segments | Soreang/Pemda, Tol Soroja, Gading Tutuka, Kopo Sayati, Rancamanyar, Ciparay, Katapang; Laswi/Giriharja, GBI | None found | **Add all 12** |
| **Kemenhub ATMS** — `binamarga.pu.go.id/play-hls/104/kemenhub` and `.../105/kemenhub` | Kemenhub (via Bina Marga catalog) | 2 (Rancaekek A/B) | HLS fMP4 on `mitradarat-vidstream.kemenhub.go.id/stream/<id>/index.m3u8`, 640×480–1280×720, 10–20 fps | East of Cileunyi; **off-corridor** now that Cibiru is dropped | Token in the player URL; no terms found | **Parked** |
| **Bina Marga / PUPR** — `binamarga.pu.go.id/index.php/cctv-non-tol` | PUPR Ditjen Bina Marga | 1 Bandung-area (Jembatan Batujajar) + Padalarang on an Apace page | HLS via `apps.ptbtu.com:8078/hls-proxy/<id>/index.m3u8`; Padalarang is a YouTube embed, not a raw feed | West; **off-corridor** | None found; Apace is a third party | **Parked** |
| **Cimahi Smart City** — `smartcity.cimahikota.go.id/cctv` | Diskominfo Kota Cimahi | **17** active | `GET /api/v1/channels` → **HLS** at `rtc/api/stream.m3u8?src=<channel>` (go2rtc; `rtc/stream.html` is the WebRTC/MSE player, but HLS is also exposed) | Cimahi: Kebon Kopi, Baros, Cihanjuang, Cimahi Mall, Alun-Alun, Citeureup | None found | **Parked** — verdict predates the 2026-12-02 HLS re-probe; see [`I05`](../1-ideas/I05-cimahi-cctv.md) |
| **Travoy / Jasa Marga** — `jmlive.jasamarga.com/hls/<ruasId>/<keyId>/index.m3u8` | Jasa Marga | **605** in the BPJT catalog | **604 of 605 answer `200` with a zero-byte body**; the one that plays (Gempol-Pasuruan KM 797+550, short slug) is ~600 km east. 0 of Bandung's 40 Jasa Marga cameras. URL carries no token — their own bundle builds it verbatim, and their `/cctv2/<uuid>` embed renders an empty Vue mount | Toll approaches | App terms; prior profile says not a data source | **Dead, not parked** — origin-side, see §3 |
| **BPJT** — `bpjt.pu.go.id/cctv/` | Badan Pengatur Jalan Tol | **1,530 cameras / 82 ruas** as inline JSON (`streamhls`, `stream`, `bujt`, `nama_km`, `lat`, `lon`, `status`) | Holds each operator's HLS URL; hosts no video of its own. Bandung corridors: Cipularang 23, Padalarang–Cileunyi 17, Soreja 5 + Integration 4, Cisumdawu 5 — **all 54 dead at re-probe** | — | None found | **Catalog / re-probe target** — not a live source |
| **Third-party re-streamers** — e.g. `cctvnusantara.com`, *CCTV ATCS Indonesia Live* | third parties | claims 6,500+; apps re-serve ATCS | Only a public HLS qualifies; no public HLS found yet | Could cover any corridor | Unknown; app terms | **Policy only** — label `[3rd-party]` if one surfaces |

### Gap coverage

| Gap | Covered today | Candidate | Status |
|---|---|---|---|
| **Cibiru / Cileunyi (east)** | 0 cameras; nearest Pelindung name ~5 km away | No exact public camera. Rancaekek A/B is off-corridor after Q4 C | **Off the wall** — one `OWNER` ask kept |
| **Lembang (north)** | 0 named cameras; Ledeng/Setiabudi only | **ATCS KBB** subset: Betrix, Pasar Lembang, Grand Hotel, Darul Hikam, Unai, Farmhouse, Orchid, Langensari | **Solved** |
| **Toll approaches** (Pasteur, Buahbatu, Padalarang) | City cameras only; no toll-operator feed | KBB Padalarang/Tagog; Kab. Bandung Tol Soroja; Jasa Marga parked (502) | **Partly** — owner ask for JM |
| **South** (Soreang, Ciwidey) | Existing city cameras only | **Dishub Kab. Bandung**: all 12 | **Solved** |
| **West** (Cimahi, Baros) | Existing city cameras only | Cimahi parked; KBB Cimareme/Cangkorah only if the Padalarang corridor includes them | **Not in this pass** |

### What the evidence actually shows

- **KBB `/get-cctv`** returns `{status, data:[{nama_cctv, alias, koordinat, link}]}` for 58 cameras. Each `link` is a datarhei-restreamer player at `atcs-dishubkbb.urbanaccess.net/<uuid>.html`; its `channels/<uuid>/config.js` names `memfs/<uuid>.m3u8`. A normal-TLS `curl` of that manifest returned a `#EXTM3U` master with a 1280×720, ~0.5 Mbps variant. It is a **player page with a per-session variant URL**, so the proxy must fetch the master fresh, not cache a segment URL.
- **The KBB subset is 42 of 58** — 19 Lembang and 23 Padalarang. The cameras whose names or coordinates sit on those corridors are in; Cililin, Cipatat, Cikalong and Batujajar are skipped. The exact list is selected in `fetch_kbb.py`; the 58-camera catalog stays as the source of record.
- **Kab. Bandung** embeds its 12 cameras directly in the page's JavaScript (no API call). A sampled `streamUrl` returned a `#EXTM3U` media playlist with `#EXT-X-TARGETDURATION:68` and 68-second TS segments — a very low-frequency feed, fine for a road snapshot but not smooth video.
- **Kemenhub Rancaekek** is reached through a Bina Marga `play-hls` page; the stream path itself is public. It is parked because Rancaekek is east of Cileunyi, not on a wall corridor.
- **Cimahi** is a 17-channel JSON API. **2026-12-02 re-probe:** the same go2rtc origin also serves HLS at `rtc/api/stream.m3u8?src=<channel>` — master, 0.5 s media playlist and a segment were verified through `/hls` (171 KB, `video/mp2t`). The "second player path" blocker is gone; the parking decision (Q9) needs an owner reversal. Evidence: [`I05`](../1-ideas/I05-cimahi-cctv.md).
- **No exact Cibiru camera** appeared in Pelindung (436 names), ATCS Kota (29), ATCS KBB (58), Kab. Bandung (12), or the Bina Marga national catalog (100 map rows).
- **2026-12-02: no third-party HLS.** `cctvnusantara.com`'s `/embed` is a Cloudflare-shielded Next.js app with no `m3u8`; the *CCTV ATCS Indonesia* app family is app-only (competitor profile). No third-party source was added; the `[3rd-party]` policy stands.
- **Jasa Marga is dead, not gated (re-probed 2026-12-02).** 604 of 605 manifests return a zero-byte `200`, their own player carries no token to copy, and their embed renders nothing. Full detail in §3.1.

### 3.1 2026-12-02 re-probe: the toll layer is off, not locked

*SCOUT, this machine, at the owner's request ("go try"). The 2026-12-01 pass recorded Jasa Marga as "502 or empty 200" and BPJT as "only points to the toll operators". Both readings were too shallow.*

- **BPJT is a catalog.** `bpjt.pu.go.id/cctv/` embeds `const allStreams` — **1,530 camera records across 82 ruas**, each with `streamhls`, `stream`, `bujt` (operator), `nama_km`, `lat`, `lon`, `status`. The page hosts no video. Every Bandung-area corridor is in it: Cipularang 23, Padalarang–Cileunyi 17 (Jasa Marga), Soreang–Pasirkoja 5 + Soroja Integrasi 4 (CMLJ), Cileunyi–Sumedang–Dawuan 5 (CKJT) — **54 cameras**.
- **All 54 are dead.** No `#EXTM3U` from any of them. Probed wider to be sure: one camera from each of the 34 Jasa Marga ruas, then ruas 21 + 7 + 6 in full (61 cameras) — exactly **one** returns a playlist, Gempol-Pasuruan KM 797+550, a short-slug camera ~600 km east of Bandung.
- **604 of 605 Jasa Marga URLs answer `200` with a zero-byte body.** Not a timeout, not a 403 — a successful response with nothing in it.
- **There is no token to find.** The JID bundle (`jid.jasamarga.com/assets/index-*.js`) builds the player URL as `https://jmlive.jasamarga.com/hls/{ruasId}/{keyId}/index.m3u8` — the same URL already tested, with no query, signature, or referer check. Their own embed route `/cctv2/<uuid>` mounts an empty Vue app (`<div id="app"><!----></div>`) with no `<video>` element, so their player is blank for an outside visitor too.
- **The non-Jasa-Marga entries are not HLS.** Cisumdawu's `202.57.31.227:<port>` → connection refused on all five. Soreja's `103.161.206.164:<port>/#view` → refused, unreachable or timeout, and a `/#view` on a raw DVR port is a web UI, not a stream. The single MJPEG pointer through `wsrv.nl` → 404.
- **A real browser agrees.** Camofox/Firefox gets the same zero-byte manifest and plays none of the third-party aggregator's 23 Cipularang tiles. Origin-side, not client-side, not geo — this ran from IndiHome in Bandung.
- **Geometry: none of the added cameras are in the city.** Distance-checked against all 436 Pelindung cameras: **0 of the 58 KBB + 12 Kab. Bandung candidates sit within 1 km of any Pelindung camera** (median nearest 8.1 km KBB, 5.3 km Kab. Bandung), and **0 fall inside any of the 30 kecamatan polygons** in `kec_osm.json`. The 54 that ship (42 KBB subset + 12 Kab.) are new ground and outside Kota Bandung — which is exactly why `regionLabel` is not optional.

**What this changes:** `OWNER2`'s Jasa Marga half has enough evidence to answer — the feed is not gated, it is off. Keep BPJT in the docs as a **re-probe target**: one cheap fetch re-checks 1,530 toll cameras, and if Jasa Marga's packager comes back the whole corridor lights up with no new code.

## 4. Approach

### 4.1 What makes a source usable

Every candidate is judged against the same five checks, in this order:

1. **Public and unauthenticated.** A browser with no account can reach the catalog and the stream. No key, cookie, or login.
2. **Proxyable.** HLS `m3u8` (TS or fMP4), or something `/hls` can learn to rewrite. RTSP, WebRTC and MJPEG need a new path and are out of this plan.
3. **Addressable.** The source exposes a camera list with a stable id or URL, and a name or coordinates. Without coordinates the camera cannot join a corridor or kecamatan.
4. **Observably alive.** The stream is reachable from this machine at a normal TLS setting, and a manifest plus newest segment can be checked the way `check_stream()` already does.
5. **Terms that let a public service show it.** No visible terms is an open question, not a green light; it goes to `OWNER`.

### 4.2 How a source joins the wall

The ATCS shape is the template, generalised:

- `fetch_<source>.py` → `<source>.json`, a committed catalog of `{id, name, src, lat, lng, kecamatan, regionLabel, corridor}`. Run by hand, never at request time.
- `merged_cams()` gets one branch per source: exact normalized-name match first, then the source-only cameras appended with ids `<source>-<id>`. Near-duplicates stay separate until the owner reviews them.
- Each camera's `streams[]` carries `{source, url}`; `check_live()` probes every source and the camera is live if any source is. `stream_cctv` stays the primary URL so old clients keep working.
- **Outside Kota Bandung there is no `regions.json` kecamatan.** KBB and Kab. Bandung cameras are in Kabupaten Bandung Barat and Kabupaten Bandung, so the adapter carries a `regionLabel` from the source (`Lembang (KBB)`, `Padalarang (KBB)`, `Soreang (Kab.)`). The tile shows that label instead of a wrong city kecamatan.
- **Corridor membership is data.** KBB's Lembang cameras go to `lembang`; Padalarang/Tagog/Ciburuy to `padalarang`; Kab. Bandung's 12 to `soreang`. `corridors.json` is hand-editable, and the owner approves the names (`OWNER1`).
- `/hls` already rewrites `URI="…"` attributes; a source with a different manifest shape gets the smallest rewrite it needs, not a second proxy.

One adapter per source, one catalog per source, no runtime scraping.

### 4.3 Coverage check

A small script (`coverage.py` or a `--coverage` mode in an existing script) walks `cams.json` + `<source>.json` + `corridors.json` and prints something like:

```
corridor                   cameras  live  gap
tol-pasteur                     12     9  -
lembang                         18    14  -
padalarang                      14    11  -
soreang                         12     8  -
```

It is a check, not a feature: it tells the owner whether the plan worked. Live counts reuse the existing probe, cached like `/api/cams`. A wall corridor with zero cameras or zero live feeds fails the check. **Cibiru is not in this list**, because it is not a wall corridor (Q4 C).

### 4.4 If no public source covers a corridor

The plan does not pretend a source exists. If a wall corridor has no camera, the owner either finds a source or removes the corridor from the wall; there is no `[NO CAMERA]` chip in this pass (Q4 C). The Cibiru ask is recorded as an `OWNER` task; nothing appears on the wall until a camera exists.

### 4.5 Sequence

1. **KBB and Kab. Bandung in one phase** (Q12 C): two adapters, two catalogs, one merge. KBB adds the Lembang/Padalarang subset; Kab. Bandung adds all 12.
2. **Add `lembang`, `padalarang`, `soreang` to `corridors.json`** and assign the cameras; the owner reviews the names (`OWNER1`).
3. **Add the footer credit and `regionLabel`** (`Lembang (KBB)` etc.); the new chips render from `/api/corridors`.
4. **Run the coverage check**; fix the merge until every wall corridor has a live camera.
5. **Ask, don't scrape:** Cibiru (Dishub Jabar/Kemenhub/PUPR), Jasa Marga, and the terms of KBB/Kab. Bandung/third parties.

## 5. Decisions

| # | Question | Options | Decision |
|---|---|---|---|
| 1 | What does "complete" mean? | every wall corridor has a live camera / maximise every public source / close only Lembang / replace weak feeds | **Every corridor on the wall has at least one live camera; maximise within the visitor corridors, not off-corridor cameras.** |
| 2 | Supplement or replace? | alternate / replace / new angles only | **Supplement.** One tile per camera; no Pelindung/ATCS replacement. |
| 3 | Add sources outside Kota Bandung? | yes, corridor-only / yes, all / no | **Yes, only where they cover a visitor corridor, with a `regionLabel`.** |
| 4 | What is the terms bar? | existing bar / written licence / anything public | **Existing bar:** public, unauthenticated, no visible restriction; no terms found is an open `OWNER` question; unofficial re-streamers only with a public HLS. |
| 5 | What about Cibiru/Cileunyi? | ask + `[NO CAMERA]` / add Rancaekek as east / drop the corridor | **Drop the corridor until a camera exists; keep one `OWNER` ask; no `[NO CAMERA]`.** |
| 6 | Credit and region labels? | footer + region label / per-tile badge / none | **Footer source credit + `regionLabel`; no per-tile badge.** |
| 7 | Does the coverage check gate done? | yes / owner spot-check / both | **Yes.** A wall corridor with 0 cameras or 0 live fails. |
| 8 | Which source ships first? | KBB / Kab. Bandung / both | **Both in one phase.** |
| 9 | Are Rancaekek, Batujajar, Cimahi, Jasa Marga in? | yes / only HLS ones / none | **None.** Parked; no new player path, no 502 retries. *Cimahi's blocker was removed on 2026-12-02 (HLS found); the owner reversed this for Cimahi, now Phase 10 (`BACKEND15`, `UI14`), outside this plan — see [`I05`](../1-ideas/I05-cimahi-cctv.md).* |
| 10 | What do we call the new areas? | reuse existing / new visitor names / one Bandung Raya chip | **New `lembang`, `padalarang`, `soreang` corridors; owner reviews the names.** |
| 11 | Third-party re-streamers? | public HLS only / reverse-engineer apps / none | **Public HLS only; label `[3rd-party]`; none verified in this pass.** |
| 12 | Keep the Cibiru ask? | yes / no | **Yes — one `OWNER` ask to Dishub Jabar/Kemenhub/PUPR.** |

## 6. Work split

Every item has exactly one lane. A mixed item becomes two rows (BACKEND contract first, UI after). **`BACKEND9`–`BACKEND13` and `UI10` are done (2026-12-02); `OWNER1` and `OWNER2` remain open.** The first row is the research already recorded in §3; it needed no new task.

| Item | Lane | Needs | Done when |
|---|---|---|---|
| Probe and document the shortlist with dated status and terms | BACKEND | — | each candidate has a dated check, a sample manifest, and a verdict; parked sources named |
| Add **ATCS KBB** and **Dishub Kab. Bandung** in one phase: `fetch_kbb.py`, `fetch_kab.py`, `kbb.json`, `kab.json`, merge, liveness | BACKEND | owner decision | KBB's Lembang/Padalarang subset + all 12 Kab. Bandung in `/api/cams`; `streams` per source; no duplicate tiles |
| Add **`lembang`, `padalarang`, `soreang`** to `corridors.json`; assign the new cameras | BACKEND | source data | `/api/corridors` serves the three; every new camera has a corridor; owner reviews names (`OWNER1`) |
| Add the **coverage check** | BACKEND | first source | prints every wall corridor with camera and live counts; 0/0 fails |
| Show **footer credit** (`DISHUB KBB` CC BY 4.0, Dishub Kab. Bandung) and the **region label** | UI | source data | credit visible; a Lembang tile reads `Lembang (KBB)`, not a city kecamatan; no raw hex outside tokens |
| Probe third-party re-streamers for a public HLS; add only if one answers | BACKEND | — | labelled `[3rd-party]`; terms recorded; none added in this pass if no HLS |
| Ask the operators for **Cibiru/Cileunyi**, Jasa Marga, and the terms of KBB/Kab. Bandung | OWNER | — | answer or a decision not to ask, in the Log |

## 7. Risks

- **KBB is a restreamer and is outside Kota Bandung.** Its 58 cameras sit in Kabupaten Bandung Barat and are served by a datarhei restreamer with a per-session variant URL. The player config declares **CC BY 4.0** with author DISHUB KBB; that is a permission signal, not a site-wide terms page. If the wall uses them, it must credit DISHUB KBB and re-check the terms with the owner.
- **We add the Lembang/Padalarang subset, not all 58.** Cililin, Cipatat, Cikalong and Batujajar are off-corridor. If the owner later wants them, that is a separate scope decision.
- **Kab. Bandung is a snapshot feed.** Its 12 cameras publish 68-second TS segments. A tile can look frozen for over a minute; the UI must not call that a normal live stream without saying so.
- **New region labels.** KBB and Kab. Bandung cameras have no Kota Bandung kecamatan. A wrong fallback (for example filing Lembang under a city district) would be worse than an explicit `Lembang (KBB)` label.
- **Cibiru is deliberately off the wall.** No `[NO CAMERA]` chip; the risk is that a visitor reads the wall as complete when the second-busiest corridor is missing. The `OWNER` ask is the mitigation; if it fails, the strategy’s risk list must say so.
- **Third-party re-streamers are allowed only with a public HLS.** None is verified. If one surfaces, it must be labelled `[3rd-party]`, credited, and its terms recorded as unknown; it never replaces an official source.
- **Parked sources can creep back.** Rancaekek, Batujajar, Cimahi and Jasa Marga are out of this pass; adding Cimahi needed a WebRTC player, but the 2026-12-02 re-probe found HLS on the same origin ([`I05`](../1-ideas/I05-cimahi-cctv.md)), so the owner reversed Q9 and it now runs as Phase 10, outside this plan. Jasa Marga needs a session/referer. Do not smuggle them into the merge.
- **The coverage check only knows wall corridors.** A blind spot that is not a corridor (Cibiru) will not fail it. That is deliberate, not an oversight.
