# Raw notes — Google Maps, Waze, and routing-data options

Pulled 2026-11-30. Source: web-fetch subagent reports and web search snippets. Summaries, **not** verbatim captures. Where a page was JavaScript-empty it says so; nothing was guessed.

## Navigation apps (search snippets only — no Bandung-specific test found)
- Android Authority / TechRadar (general, not Indonesia): Waze reacts faster to delays; Google Maps stronger for places, reviews, offline.
- detikInet: Google Maps has the larger business database; Waze needs a data connection, Google Maps works offline.
- Suara Surabaya (page dated 2026, photo from 2015, so publication date uncertain): Waze's own evaluation listed Bandung, Bogor and Denpasar among the 10 worst cities for drivers.
- Academic thesis snippet (Telkom University): "Google Maps tends to route through major roads even when those roads are jammed." Secondhand; not read in full.
- Wrong-route anecdotes: motorcyclist entered Tol Pasteur following Google Maps (inews.id); car into a ditch in Batununggal, Bandung, driver watching Google Maps (RCTI+). Not systematic evidence.
- Sygic guide: many central Bandung roads are one-way.

## Google Maps Platform (developers.google.com, no date shown)
- Routes API per 1,000 requests, first tier: Essentials free cap 10,000/month then $5.00; Pro free cap 5,000/month then $10.00; Enterprise free cap 1,000/month then $15.00. Which SKU covers traffic-aware routing and alternatives was **not stated**.
- `routingPreference: TRAFFIC_AWARE`, `computeAlternativeRoutes` exist. Modifiers (`avoidTolls`, `avoidHighways`) "bias the result", not guarantee.
- Policies: cache "only as expressly permitted"; lat/lng may be cached up to 30 consecutive days; "Don't export, extract, or scrape Google Maps Content for use outside the Services"; follow attribution rules. Map-display requirement and free/commercial use **not stated** on this page. cloud.google.com terms pages were JS-empty.
- Maps Embed API: "available at no charge with unlimited usage". Traffic layer in Embed not confirmed.

## TomTom (docs.tomtom.com/pricing, 2026)
- Routing API free 20K/month ("with traffic"); Traffic Flow Segment Data free 20K/month; Flow & Incidents tiles free 200K/month; Incidents API free 2.5K/month. Paid prices not shown. Terms/attribution **not retrievable** (404 and an empty page).
- Bandung traffic index page: JS-rendered, no data captured.

## Waze for Cities
- "a free data-sharing partnership between waze and municipal governments or transit agencies". Governments and transit agencies only.

## Open-source routing
- OSRM: BSD 2-clause. Demo server: "reasonable, non-commercial use… Do not exceed 1 request per second… no guarantees" (wiki edited Dec 2020). Traffic: "experimental support", speeds fed as CSV (wiki edited Jan 2022).
- Valhalla: MIT. Supports live and historical traffic but "Live traffic data is produced externally"; no feed bundled.
- GraphHopper: Apache 2.0 engine; hosted Free plan 500 credits/day, "non-commercial use only"; paid from €69/month.
- Nominatim: max 1 request/second for the whole app, identifying User-Agent, cache, attribution. OSM tile server: no SLA, no prefetch/offline, "heavy use harms others", commercial access may be withdrawn.

## Bandung city's own stance on traffic data
- Metro TV, 23 Jul 2025: Mayor says devices are ready but the city lacks green/red timing data by time and day, "Kita perlu big data dari perusahaan"; seeking a data-provider cooperation using GPS movement data. No provider named; no follow-up found.
