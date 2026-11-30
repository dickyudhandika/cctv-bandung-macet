# Competitive Landscape Summary — anti-macet for Bandung visitors

**Generated**: 2026-11-30
**Your product**: CCTV Bandung Macet, repo `cctv-bandung-macet` (today: local CCTV wall; direction: visitors-first anti-macet app, see [`docs/0-strategy.md`](../docs/0-strategy.md))
**Competitors profiled**: 5 (plus one noted, not profiled). Depth: deep where pages loaded, quick where only snippets were available.
**Market and feasibility evidence**: [`_market-and-feasibility.md`](_market-and-feasibility.md)
**Renamed**: the research was gathered under the working name `pelindung-wall`; the product is now CCTV Bandung Macet (repo `cctv-bandung-macet`). Raw notes keep the old name.

## Landscape overview

A visitor to Bandung already has four kinds of help: the city's own camera pages (Pelindung, ATCS), independent apps that re-stream those cameras across Indonesian cities, a toll-road app with CCTV up to the toll gate (Travoy), and the two big navigation apps. None of those, as far as I could observe, puts live road video together with a suggested way around the jam for someone who doesn't know the city. That gap is real on the evidence I could see but unproven for demand: nobody has asked visitors.

## Side-by-side

| Dimension | CCTV Bandung Macet | Pelindung | ATCS Dishub | CCTV ATCS apps | Travoy | Google Maps / Waze |
|---|---|---|---|---|---|---|
| **Audience** | visitors first (intended) | residents (portal wording) | agency / public | Indonesians, many cities | toll-road drivers | everyone |
| **Live road video** | yes (~289 of 436 live) | yes | 14 streams on page | yes (re-streamed) | yes, toll roads only | no |
| **Grouped for a stranger** | by kecamatan (wrong frame) | list + search | intersection pairs | map and nearby (one app) | by toll segment | n/a |
| **Jam status / colors** | liveness dot only | not observed | not observed | notifications (one app) | not observed | yes |
| **Alternative route** | planned, none | not observed | not observed | not observed | route info on tolls | yes |
| **Bandung-specific** | yes | yes | yes | no | no | no |
| **Price** | free | free | free | ads or $0.99–$17.99 | free | free (consumer) |
| **Official** | no | yes | yes | no, some say so | operator | no |
| **Domain rank / traffic** | not available | not available | not available | not available | not available | not available |

## Positioning map

**Axes**: raw feed ↔ decision help (vertical), national or generic ↔ Bandung and visitor-specific (horizontal).

```
                 decision help (route, status)
                           │
        Google Maps / Waze │
        Travoy (toll only) │        ??? whitespace:
                           │        visitor-first, live video,
                           │        "try this instead"
    ───────────────────────┼──────────────────────────────
     national / generic    │       Bandung + visitor-specific
                           │
       CCTV ATCS apps      │   Pelindung   ATCS Dishub
                           │   CCTV Bandung Macet (today)
                 raw feed (look and judge)
```

**Interpretation (inferred):** the whitespace is upper-right. The incumbents above are strong at deciding but blind to the road, and the ones that show the road below leave the deciding to a stranger.

## Key takeaways

1. **Do not compete on routing.** Google and Waze win it; Waze's data is closed to us. The wedge is what they can't do: show the road, and speak to a stranger.
2. **The city has no free traffic signal to hand us.** The Mayor says it lacks the data and wants a GPS partner. The reroute job needs a data decision (TomTom/Google terms, or an editorial approach) before any build.
3. **Visitors jam at gates, not districts.** Police and press talk in entry corridors (Pasteur, Buahbatu, Mohamad Toha, Cibiru, Dago). The wall groups by kecamatan, which a stranger doesn't know.
4. **Our cameras have a hole on the east and north entries**: no camera name matches Cibiru, Cileunyi or Lembang, yet Cibiru is the second busiest inbound corridor on one measured day.
5. **Legal and hosting are unresolved and gate going public.** Third-party apps re-serve city feeds and are tolerated, but that is precedent, not permission. Asking the city is an OWNER task.

## Gaps and opportunities

- No named in-city alternate routes appear in any city or police advice read. A curated, vetted guide per entry corridor would fill that, without needing licensed traffic data. *(Hypothesis; needs a local expert and visitor interviews.)*
- Camera names are often already landmarks (`BRAGA`, `ALUN-ALUN`, `TERMINAL DAGO`), so a visitor-friendly index is mostly relabelling, not new data.
- Nobody observed explains Bandung's one-way centre to strangers. Reported navigation mishaps in Bandung are anecdotes, not statistics.

## What I could not establish

SEO and traffic data (no source connected); any visitor-demand evidence beyond volumes; Pelindung's own feature set (page is JS-only); TomTom and Google display and caching terms; legal status of re-streaming. Details and sources are in the market doc §9.
