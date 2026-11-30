# Pelindung (Pemkot Bandung) — Competitor Profile

**URL**: https://pelindung.bandung.go.id
**Generated**: 2026-11-30
**Depth**: deep profile, limited by a JavaScript-only page (see Raw Data Sources)
**Relationship**: this is also our **upstream**: the wall reads its API and streams. It is a competitor only in the sense that a visitor can already use it directly.

---

## At a Glance

| Metric | Value |
|---|---|
| Publisher | Diskominfo Kota Bandung (city portal wording, via search snippet; not verified on the page) |
| Page title | "PELINDUNG - PEMANTAUAN LINGKUNGAN KOTA BANDUNG" |
| Cameras | **Conflicting:** 182 (Carmudi, Jan 2024), 357 (VOI, undated), 436 listed by the API on 2026-11-29 (own cache). About 289 served a live segment at our last probe (README; not re-run). |
| Price / accounts | Free, no login observed |
| Domain rank, organic traffic, keywords, referring domains | **Not available.** No SEO data source connected. Not estimated. |

## Positioning & Messaging

**Observed:** the page itself returned only its title (JS-rendered), so its own copy was not read. The city portal (via search snippet) describes it as an application letting residents "see hundreds of CCTV in the city of Bandung… real-time". Carmudi describes it as "Pemantauan Lalu Lintas Kota Bandung".

**Observed (third parties):** use is "pick a camera from the list on the left, or search" (Carmudi, Romi Saputra blog). No map, traffic colors or routing is mentioned by either.

**Inferred (medium confidence):** it is built for people who already know what they want to look at, and it speaks to residents ("residents can easily see…"). Not observed: any visitor framing.

## Product & Features

- **Observed (third parties):** camera list + search; real-time streams; about 50 camera names given by Carmudi, several of them landmarks (`ALUN-ALUN`, `TERMINAL DAGO`, `BALAIKOTA`, `PUSDAI`).
- **Observed (own data):** names in the API are a mix of landmark and street style (`CCTV BRAGA 01`, `SP TOL PASTEUR`, `TB JL. TRS. PASIRKOJA`). `dinas` shows seven source agencies behind one list: DISKOMINFO 324, DPKP3 51, DISHUB 33, DSDABM 15, others 13.
- **Not observed on pages checked, as of 2026-11-30:** map, traffic-status colors, grouping by area, routing, alerts, English text. Confirm in a browser before relying on any of these gaps.
- **API:** `https://pelindung.bandung.go.id:8443/` returns `{"message":"Welcome"}`; the camera list lives under `/api/cek` (per this repo's README). No documented contract.

## Pricing
Free. No tiers.

## Customers & Social Proof
None observed. Usage numbers not published in anything read.

## SEO & Content Strategy
Not available. Third-party blogs and news explainers (Carmudi, CNN Indonesia, Medcom, Romi Saputra) link to it, which suggests it is how people are told to find city CCTV (inferred).

## Strengths & Weaknesses

**Strengths:** the authoritative source; 436 cameras listed; free; owns the streams.
**Weaknesses (observed or from third-party description):** one list, no grouping by area we could see; camera counts differ by source; only ~2/3 of listed cameras serve video at probe time (own measurement); no terms of use found.

## Competitive Implications for CCTV Bandung Macet

- **Where they're strong vs. us:** they own the data and could add a map or routing tomorrow. *Threat.*
- **Where we may be strong vs. them (hypothesis, no user evidence):** grouping, liveness honesty, visitor framing.
- **Question for the owner:** can the city be asked for permission or an agreement before this goes public? Today the wall only works because the API is unauthenticated. **OWNER lane.**

## Raw Data Sources

- `raw/pelindung-bandung/2026-11-30/scrapes/fetch-notes.md` — fetch result (JS-empty page, JSON root), third-party descriptions, own `cams.json` analysis.
- Pages scraped 2026-11-30. SEO data: none. Reviews: none exist for a web page.
