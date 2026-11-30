# Google Maps and Waze — Competitor Profile

**URLs**: https://maps.google.com · https://www.waze.com
**Generated**: 2026-11-30
**Depth**: deep on pricing and terms of their developer products; shallow on the consumer apps (no Bandung-specific test or review set was found).

These two own "how do I get there and avoid a jam" for almost every visitor. The wall cannot out-route them. The question is what they leave open.

---

## At a Glance

| Metric | Google Maps | Waze |
|---|---|---|
| Job | route, places, reviews, offline | live community-reported traffic and routing |
| Strength (general reviews, not Indonesia-specific) | places and reviews, offline maps | faster reaction to delays |
| Needs data connection | offline available | yes |
| Developer route API | Routes API: Essentials free to 10,000/month then $5 per 1,000; Pro free to 5,000/month then $10; Enterprise free to 1,000/month then $15 | **No** public routing API. Waze for Cities is a free data partnership for governments and transit agencies only |
| SEO metrics | **Not available.** Not estimated. | same |

## Positioning & Messaging
Not scraped; both are household names, which is itself the point. **Not observed:** any Bandung-specific or visitor-specific positioning.

## Product & Features
- Both show live traffic and reroute. Neither shows **video** of the road.
- **Reported failure modes (secondhand, not tested by us):**
  - A Telkom University thesis (via search snippet) says Google Maps tends to route through major roads even when they are jammed.
  - Anecdotes of following Google Maps into bad places: a motorcyclist onto Tol Pasteur and a car into a ditch in Batununggal, Bandung. Elsewhere in Indonesia, buses and cars led onto dirt tracks.
  - Sygic says many central Bandung roads are one-way, which strangers will not know.
- **Waze's own evaluation** reportedly listed Bandung among ten cities with the worst driver experience; the page's date is uncertain, so treat as weak evidence.

## Pricing (developer side)
See table. Google's Routes policy page: cache only as permitted; lat/lng up to 30 consecutive days; "Don't export, extract, or scrape Google Maps Content for use outside the Services"; attribution required unless shown on a Google Map. **Unverified:** whether results must appear on a Google map, whether the free tier may be used in a public app, and which SKU covers traffic-aware alternatives. The terms pages were JS-empty.

## Customers & Social Proof
Not applicable.

## SEO & Content Strategy
Not applicable. Not available.

## Strengths & Weaknesses

**Strengths:** live traffic at scale, routing, places, installed on nearly every phone.
**Weaknesses relevant to a visitor (observed only as reports):** they tell you *that* a road is red, not *what it looks like*; they can send a stranger down roads that are narrow, one-way or illegal for their vehicle.

## Competitive Implications for CCTV Bandung Macet

- **Where they're strong vs. us:** routing, traffic prediction, installed base. Do not compete on turn-by-turn.
- **Hypothesis to test:** a visitor with a Google Maps route open would value one extra check, a live look at the 2 or 3 roads that decide the trip. This is *complementary*, not substitutive. No user evidence yet.
- **Dependency risk:** if we use Google's Routes API, caching, display and attribution terms bind us. See `_market-and-feasibility.md` §5.

## Raw Data Sources

- `raw/google-maps-and-waze/2026-11-30/scrapes/fetch-notes.md`
- Pulled 2026-11-30. SEO: none. Reviews: no Bandung-specific set found.
