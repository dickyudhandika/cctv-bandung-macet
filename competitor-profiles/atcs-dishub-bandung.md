# ATCS Dishub Kota Bandung — Competitor Profile

**URL**: https://atcs-dishub.bandung.go.id
**Generated**: 2026-11-30
**Depth**: deep profile (the site is small)

---

## At a Glance

| Metric | Value |
|---|---|
| Publisher | Dinas Perhubungan (Dishub) Kota Bandung |
| Tagline | "Selamat Datang di Website Resmi ATCS Dishub Kota Bandung" |
| Language | Indonesian only |
| Cameras shown on the live page | **29** across 15 intersections (public Ajax); **22 online** at check (2026-11-30) |
| Cameras the agency reports | 293 managed at major intersections, **155 active, 138 inactive** (Pemkot news, 22 Nov 2022). Carmudi counted 57 public links (Jan 2024). |
| SEO metrics | **Not available.** Not estimated. |

## Positioning & Messaging

**Observed:** official ATCS (Area Traffic Control System) site with four sections: Tentang, Peta, Live, Grafik Pelanggaran. Footer "© 2026 ATCS Dishub Kota Bandung".

**Inferred (medium):** an agency site first, not a public product. The violation-chart section suggests enforcement is part of what ATCS is for; the live list is one section among four.

## Product & Features

- **Observed:** 15 intersections and 29 cameras through three public Ajax endpoints: `/ajax/lokasi` (coordinates), `/ajax/cctv-list` (cameras per intersection), `/ajax/cctv-info` (name and `src`). The stream is HLS on `https://atcs-dishub.bandung.go.id:1990/<name>/index.m3u8`; mediamtx serves 2 s fMP4 segments behind a master playlist, over a valid TLS certificate.
- **Observed:** 22 of the 29 media playlists were online at check; 7 returned 404. Three test cameras (Buahbatu, SimpangLima, Pahlawan) played at 640 × 480 through the wall's proxy once `#EXT-X-MAP` was rewritten.
- **Observed:** the map is populated by `/ajax/lokasi` with Leaflet markers; violation charts are still empty headings. The live list is one section among four.
- **Not observed on this page, as of 2026-11-30:** traffic-status colors, routing, search, landmark names, terms of use.
- **Official statement, 2022:** footage requests go by letter to the Transportation Department; footage kept two weeks to a month. Cameras monitored 24 h by 17 officers in three shifts.

## Pricing
Free. No tiers.

## Customers & Social Proof
None observed.

## SEO & Content Strategy
Not available.

## Strengths & Weaknesses

**Strengths:** official; intersection-level cameras, the kind that matter for signal timing; Dishub also runs the traffic engineering.
**Weaknesses (observed):** small public surface (29 streams, 22 online); names are intersection pairs a stranger cannot place; Indonesian only; 47% of managed cameras were reported inactive in 2022 (old figure).

## Competitive Implications for CCTV Bandung Macet

- **Strong vs. us:** the traffic authority. If the city ever publishes jam status or signal data it will come from here (inferred; not announced).
- **Opportunity:** the gap is presentation for strangers, not camera count.
- **Data source (Phase 4):** the public Ajax endpoints expose 29 cameras and mediamtx fMP4 HLS on `:1990`; 11 names exact-match a Pelindung camera and become alternate streams, 18 are new angles. See [`docs/3-features/combined-sources/feature.md`](../docs/3-features/combined-sources/feature.md) and [`I02`](../docs/1-ideas/I02-atcs-upstream.md).

## Raw Data Sources

- `raw/atcs-dishub-bandung/2026-11-30/scrapes/fetch-notes.md`
- Scraped 2026-11-30. SEO: none. Reviews: none.
