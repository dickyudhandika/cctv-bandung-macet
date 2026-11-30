# I01 — Reroute visitors around traffic jams

- **Status:** `[ ]` raw
- **Captured:** 2026-11-30
- **From:** owner
- **Said:** "it's a 'anti macet bandung' app that people can stream and find another way to route inside bandung. So its basically avoid traffic jam for people who visit bandung (not local first, but for outsider first)."
- **One sentence:** A visitor to Bandung can see live roads but has no help choosing a different way when one is jammed.

## Problem

The wall shows live camera tiles grouped by kecamatan. That answers "what does this road look like right now" for someone who already knows which road to look at. A visitor from outside Bandung does not know the districts, the one-way streets, or which roads jam, so a grid of cameras does not tell them what to do. Nothing in the product suggests a route, and nothing marks a road as jammed.

## Idea as told

An app where people stream the live feeds and find another way to travel inside Bandung, so they avoid traffic jams. Aimed at outsiders first, locals second. The mechanism was left open.

Directions floated, kept unresolved:

1. **Cameras only** — show the live feeds around a place the visitor names and let them judge the jam. Needs area or landmark names a visitor recognises; no routing data.
2. **Cameras plus a routing source** — suggest an alternative route and show the cameras along it. Needs a routing data source and a way to decide a road is jammed.

Out of scope by prior decision: recording or storing video, and bypassing the stream host's origin restriction ([`0-strategy.md`](../0-strategy.md) rules 2 and 4).

## Why it might matter

- **Outsiders are the people hurt most:** they have no local shortcuts and no one to ask.
- **The feeds already exist:** 436 listed, about 289 live, so the first job (see the road) is built.

## Open questions

- **How is "jammed" decided?** Someone reading the video, a traffic data source, or cameras alone. This decides whether any data besides the city's feeds is needed.
- **Where does a visitor get a route from?** No routing source is chosen. A third-party map or routing service changes the "standard library only" and "public feeds only" rules.
- **Where does it run?** Today it binds to `127.0.0.1` with TLS verification off. A public visitor app cannot ship like that, and many visitors would multiply load on the city's servers.
- **What names does a visitor know?** Kecamatan are the wall's grouping; a visitor thinks in landmarks, neighbourhoods, or routes in and out of the city.
- **How would we measure it?** For example, whether a visitor who opens the app changes their route or departure time.

## Research

Pre-triage evidence, 2026-11-30: [`competitor-profiles/_summary.md`](../../competitor-profiles/_summary.md) and [`competitor-profiles/_market-and-feasibility.md`](../../competitor-profiles/_market-and-feasibility.md) (§7 answers the questions above question by question). Still open: where it runs, how to measure it, and whether the city allows public re-streaming. Demand from visitors themselves is unresearched.

One slice has been split into tasks on the owner's instruction (2026-11-30): regrouping the wall by entry corridor, `BACKEND5` and `UI3` in [`TASKS.md`](../../TASKS.md) Phase 3. Rerouting itself is still raw.

## Triage

> Filled by BACKEND or the owner at triage time. Leave empty while raw.

- **Verdict:** —
- **Why:** —
- **Plan doc:** —
- **Task IDs:** —
- **Decided on:** —
