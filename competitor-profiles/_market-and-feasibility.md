# Market and feasibility — anti-macet for Bandung visitors

**Generated**: 2026-11-30
**Purpose**: evidence for triaging [`I01`](../docs/1-ideas/I01-reroute-around-jams.md) before anything is built.
**Method**: web search and page fetches by subagent, plus this repo's own camera data. Raw notes in `raw/`. Every claim is marked **Observed**, **Inferred** or **Unverified**. No SEO data source was connected, so no traffic or keyword figures appear anywhere; none were estimated.

---

## 1. Is there a visitor problem big enough to matter?

**Observed**
- Visitors: Disbudpar counted ~6.5M visits through Q3 2025 and a Disbudpar head claimed "9 jutaan" by 21 Nov 2025. The city targets 23–24M in 2026 and reports ~12M "trips" in H1 2026. **These are different metrics** (visits vs. trips vs. hotel-occupancy-based) and should not be compared.
- Long weekend of 15 May 2026, 12:00–15:00: **87,918 vehicles entered Bandung and 60,992 left** (Satlantas via RRI).
- Satlantas: Bandung has ~4.5M residents, up to ~10M at peaks (detikJabar, 9 Jul 2025).
- Mayor, Jan 2026: the worst jams are at the city entrances; the underlying problem is parking; for Ciwidey and Lembang, tourists still pass through the centre.
- Not every holiday jams: Maulid Nabi long weekend 2025 was reported light.

**Inferred**: the volume is large and concentrated at known entrances on known days, which is the shape of a problem a pre-trip check could help with. No evidence yet that visitors *want* such a tool. That needs interviews.

## 2. Where and when it jams

| Entry corridor | Inbound | Outbound | Notes |
|---|---:|---:|---|
| Cibeureum | 14,817 | 12,326 | highest inbound |
| Cibiru | 13,177 | 8,038 | east entry |
| Buah Batu | 11,237 | 6,431 | Tol Buahbatu gate |
| Cibaduyut | 9,441 | 9,046 | |
| Kopo | 7,761 | 3,788 | |
| Mohamad Toha | 7,356 | 3,996 | toll gate named by police |
| Ledeng | 7,274 | 7,029 | road to Lembang |
| Pasirkoja | 7,108 | 1,720 | |
| Dago | 5,936 | 3,502 | |
| Pasteur | 3,811 | 5,116 | only net outbound; toll gate |

Source: RRI, 16 May 2026, 12:00–15:00 on 15 May 2026. One window on one day.

**Observed** hotspots named by police and press: Pasteur gate and Jl. Dr. Djunjunan; Surya Sumantri; Dago Cikapayang; Asia Afrika and Alun-Alun; Supratman; Riau; Terusan Buahbatu; Simpang Lima; Naripan; Saparua; LLRE Martadinata. Weekend jams on the Cipularang approach: 2.5–3 h Jakarta→Bandung normally, over 5 h on weekends (JawaPos).

## 3. What visitors are told and given today

**Observed**
- Police and city advice in the seven articles read: obey rules, follow officers and diversions, plan travel times. **No named in-city alternate routes, one-way schemes, park-and-ride or shuttle were found** in them.
- Tools: Pelindung and ATCS (lists of cameras, see profiles), a family of third-party CCTV apps, Travoy for toll roads, Google Maps and Waze for routing.
- Nobody observed combines **live road video with a recommended alternative for a stranger**. "Not observed" is not "does not exist": two sources (Pelindung page, TomTom index) would not render and the Google Play list was truncated.

**Inferred**: the visitor's guidance gap is the part between "the toll gate" and "my hotel or attraction", and a Bandung-specific, visitor-worded source for it does not appear to exist.

## 4. Do the 436 cameras cover the problem?

**Observed, from `cams.json` (name matches, firm):**

| Place | Cameras |
|---|---:|
| Dago | 13 |
| Alun-Alun | 12 |
| Mohamad Toha | 10 |
| Kopo | 9 |
| Riau | 9 |
| Braga | 7 |
| Buah Batu (+2 "BUAHBATU") | 5 |
| Pasteur | 5 |
| Djunjunan, Terusan, Gedebage, Cibaduyut | 4 each |
| Ledeng | 3 |
| **Cibiru, Cileunyi, Lembang, Summarecon, Supratman** | **0** |

**Inferred**: the south, west and centre are well covered. **Cibiru is the second busiest inbound corridor (13,177 vehicles) and no camera name contains it**; the nearest camera to an approximate Cileunyi point is ~5 km away (my rough coordinates, treat as approximate). The north road to Lembang has Ledeng (3) but nothing named Lembang, which is in Kabupaten Bandung (outside the city's own jurisdiction). For the east and north entries, the wall would be blind. Pelindung covers the city, not the toll approach; Travoy covers the toll approach.

**Observed** also: only ~289 of 436 serve video at probe time (README; not re-run), and the cache has 51 cameras from `DPKP3` and 33 from `DISHUB`.

## 5. Can we get a "jammed" signal and an alternative route?

| Option | Gives you | Free tier | Catch | Verdict |
|---|---|---|---|---|
| CCTV video, human-read | A look at a road | n/a (already ours) | the visitor judges; no automation | **Works today** |
| Computer vision on the streams | auto "jammed" label | n/a | 640×480 at ~130 kbps; compute cost; the strategy says nothing is stored; would need an owner decision. Unproven. | **Inferred hard**, not tested |
| TomTom Routing + Traffic | routes with traffic; flow and incident data | Routing 20K/month; flow segment 20K/month; tiles 200K/month | **Terms, caching and display rules unverified** (pages did not load) | **Best free candidate, pending terms check** |
| Google Routes API | traffic-aware routes, alternatives | 5K to 10K/month depending on SKU | no scraping; caching limits; attribution; SKU for alternatives not confirmed; display rule unverified | Fallback |
| Waze for Cities | live Waze incident feed | free | **governments and transit agencies only** | **Not available to us.** The city could use it. |
| OSRM / Valhalla self-hosted on OSM | alternative routes | free (BSD, MIT) | **no traffic unless we supply speeds**; demo server is non-commercial, 1 req/s | Routing yes, jam awareness no |
| GraphHopper hosted | routes | 500 credits/day | **non-commercial only** | Prototype only |
| City / police open traffic feed | — | — | **None found.** The Mayor says the city itself lacks the data and wants a GPS-data partner (Jul 2025); no follow-up found | Not available |

**Inferred**: there is no free, clearly licensed way to compute "avoid this jam" for Bandung today. The legally clean parts (self-hosted OSM routing) cannot see jams; the parts that can see jams (TomTom, Google) come with terms I could not read.

## 6. Legal and operational unknowns

**Observed**
- No terms of use found on Pelindung, ATCS, or the apps' source pages. The API is unauthenticated.
- Third-party apps already re-serve ATCS feeds; one states it is "not an official government app" and that content belongs to the agencies.
- UU 14/2008 (KIP): a public body may refuse "excluded" information; users must credit the source. UU 27/2022 (PDP) Art. 17 sets notice duties for those who install CCTV. A search snippet cites "PP 33/2026" as its implementing rule. **I read none of these texts.**

**Unverified (needs the owner or a lawyer, not a search):** whether re-streaming city feeds from a public service is permitted, tolerated, or needs an agreement. The repo's rule 1 ("public feeds only, never bypass a restriction") holds today. Asking the city is an **OWNER** task.

**Inferred load**: the README measures ~130 kbps per feed (36 tiles ≈ 4.7 Mbps). A visitor looking at 6 tiles ≈ 0.8 Mbps. If each visitor's player pulls from the city through our proxy, 1,000 simultaneous visitors ≈ 800 Mbps against the city's server. If the proxy instead shares one live copy per camera between viewers (memory only, seconds long), origin load is bounded by cameras watched × 130 kbps, at most ~38 Mbps for all 289 live feeds. That second design touches strategy rule 4 ("nothing is stored") and is an owner decision. Arithmetic from README figures; not load-tested.

## 7. Answers to I01's open questions

| I01 question | What the research found | Status |
|---|---|---|
| How is "jammed" decided? | Not by any free official signal. Video read by a person works now; TomTom/Google would need a terms check; CV is unproven. | **Partly answered** |
| Where does a visitor get a route from? | OSM engines are free but blind to traffic; TomTom or Google give traffic with unverified terms; Waze for Cities not open to us. | **Partly answered** |
| Where does it run? | Unanswered. Load math in §6; legal in §6. | **Open** |
| What names does a visitor know? | Pelindung names are already often landmarks or streets (`BRAGA`, `ALUN-ALUN`, `TERMINAL DAGO`), not kecamatan. Police and press frame jams by **entry gate and corridor**. Kecamatan is the wrong top-level for a visitor. | **Answered (inferred)** |
| How would we measure it? | Unanswered; no visitor research exists. | **Open** |

## 8. Recommendation for triage

**Inferred, not decided.** Build the smallest thing the evidence supports, and keep reroute honest about what it can't see:

1. **Reframe the wall around entry corridors and visitor places**, not kecamatan: Pasteur, Buahbatu, Mohamad Toha, Kopo, Ledeng/Dago, Alun-Alun/Braga/Asia Afrika. This needs only existing data (UI lane).
2. **Add a curated "if it's red, try this" guide per corridor**, written by a person, with the two or three cameras to check before choosing. No routing engine, no licensed data, honest about being editorial. It answers the gap in §3 (the city names no alternates). It needs a local who actually knows the alternatives and would have to be vetted; I did not research the alternatives themselves.
3. **Defer computed rerouting** until the TomTom/Google terms are read and the owner has decided whether to depend on a third-party API.
4. **Before building any of this, talk to visitors.** Everything above infers demand from volumes and holiday CCTV use. Use the `customer-research` skill: recent outside visitors, what they did when they hit traffic, and what they would have wanted.

## 9. Gaps in this research

- **No SEO or traffic data** for any competitor (no connected source). I did not buy any. `treg` could supply it at a per-call price; ask before spending.
- **No user research.** No Bandung visitor reviews, Reddit threads or interviews were found.
- Pelindung's page is JS-rendered; its own features and any terms were not read. Open it in a browser.
- TomTom and Google terms pages did not load; display, caching and free-tier rules are unconfirmed.
- Legal texts (KIP, PDP, PP 33/2026) not read.
- Travoy, Lewatmana and the Surabaya app were seen only through news or snippets.
- Entry-gate coordinates in §4 are my own approximations.
- Visitor-count metrics differ by source and cannot be compared.
- Dates: several sources are from 2022–2024; the camera counts in particular have drifted.
