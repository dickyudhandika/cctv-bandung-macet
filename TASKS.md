# TASKS — pelindung-wall

Execution queue. Rules: [`AGENTS.md`](AGENTS.md). Specs: [`docs/`](docs/README.md).
**Newest first:** add each new task at the top of its phase and each new phase above the older ones; move completed rows to **Done** at the bottom. Take the first `[ ]` task, top to bottom, whose **Needs** are all `[x]`. If its owner is not your lane, stop and hand off (Rule 1 in [`AGENTS.md`](AGENTS.md)). `Needs` ranges are inclusive.

`[ ]` todo · `[~]` in progress · `[x]` done · `[!]` blocked

**Lanes:** `UI` (frontier model) · `BACKEND` (cheap model) · any extra role · `OWNER` = human. Which agent and model run each one: [`SETUP.md`](SETUP.md). A lane not listed there is set up first (Rule 0).

**Queue source:** [`docs/0-strategy.md`](docs/0-strategy.md), seeded 2026-11-30 from the shipped code (see Done: BACKEND1).

Row format:

```
- [ ] **<ID>** · <LANE> · <what to do> · Needs: <IDs or —> · Done when: <observable check>
```

IDs are `<LANE><n>`, one counter per lane: `UI3`, `BACKEND12`, `OWNER2`, `CAPTION1`.

---

## Phase 3 — Visitor corridors

Slice of [`I01`](docs/1-ideas/I01-reroute-around-jams.md): regroup the wall by the entry corridors visitors recognise, instead of kecamatan. Evidence: [`competitor-profiles/_market-and-feasibility.md`](competitor-profiles/_market-and-feasibility.md) §2, §4 and §7. This is **not** rerouting; I01 itself stays raw. Added straight from research at the owner's request, without a plan doc or grilling: see the Log exception.

- [ ] **OWNER1** · OWNER · Review the draft corridor list from BACKEND5: are these the right names, in the right order, with the right cameras? Names are data in `corridors.json`, so renaming or reordering needs no UI work. Add anything a visitor would say that is missing, and remove cameras that don't belong. · Needs: BACKEND5 · Done when: the owner has edited or approved `corridors.json` and said so in the Log. Not a blocker for UI3.

## Phase 2 — Hardening

- [ ] **BACKEND3** · BACKEND · Verify the origin's TLS chain and enable certificate verification if it holds. `server.py` currently sets `CERT_NONE` and disables hostname checks, so the proxy trusts any certificate. · Needs: — · Done when: `/api/cams` and playback through `/hls` both work with a default `ssl.create_default_context()`, or the feature doc records the exact chain gap and why verification stays off.
- [ ] **BACKEND4** · BACKEND · Add `unittest` coverage for the pure helpers: `_fix_url`, the manifest-rewrite branch of `/hls`, and `in_ring`/`inside` in `build_regions.py`. · Needs: — · Done when: `python3 -m unittest` passes and the test command is in `AGENTS.md`.
- [ ] **UI1** · UI · Respect `prefers-reduced-motion` — the live dot pulses forever — and give every button, input, and chip a visible `:focus-visible` ring. · Needs: — · Done when: with reduced motion on there is no pulse, tabbing shows a focus ring on every control, and the 6 × 6 grid still fills the viewport.

## Parked — not blocking

- [ ] **OWNER2** · OWNER · Ask the city (Diskominfo, and Dishub for the ATCS side) whether cameras exist or are planned for the entries the wall cannot see: **Cibiru and Cileunyi (east) and the Lembang road (north)**. No camera name contains them, and Cibiru was the second busiest inbound corridor on the measured day (13,177 vehicles). Use the same conversation to ask whether public re-streaming of the feeds is permitted, which `_market-and-feasibility.md` §6 leaves open. · Needs: — · Done when: the owner has an answer, or a decision not to ask, recorded in the Log.

## Done

- [x] **UI4** · UI · Rebuild a tile's player on a fatal media error instead of calling `recoverMediaError()`. A forced `bufferAppendError` rebuilt the tile and it played; network errors keep `startLoad()`; paging leaves no detached player; 6 × 6 still fills. · Needs: — · Done when: verified. — done 2026-11-30
- [x] **UI3** · UI · Make corridors the first-level filter. `#corridor-chips` renders `/api/corridors` in file order with live-pool counts; clicking filters, clicking again clears, and the page resets to 1. `#kecamatan` is the second control and clears the corridor; zero-count corridors are hidden. Docs updated. · Needs: BACKEND5, UI2 · Done when: all checks pass. — done 2026-11-30
- [x] **UI2** · UI · Apply the bnw system to `index.html`. Replaced the inline palette with two `--color-*` token blocks, added the head theme resolver (`wall-theme`, auto/light/dark, no flash) with a three-state header control, kept video chrome on a fixed dark palette, and updated the strategy and camera-wall docs to the ink/hollow dot. · Needs: — · Done when: no raw hex outside tokens, both OS and control switch, 6 × 6 fills in both prints, docs updated. — done 2026-11-30
- [x] **BACKEND5** · BACKEND · Add the corridor grouping as data. `corridors.json` has nine ordered corridors seeded by camera-name match from `cams.json`; `/api/cams` adds `corridors` per camera and `/api/corridors` returns the order; `docs/3-features/corridors/feature.md` (draft) and the catalog/glossary entries are in. · Needs: — · Done when: all API checks pass. — done 2026-11-30
- [x] **BACKEND2** · BACKEND · Baseline feature docs for what already ships: camera wall, region filter, liveness probe, HLS proxy, region map — one folder each plus a catalog entry. · Needs: — · Done when: `docs/3-features.md` lists every shipped feature and each link resolves. — done 2026-11-30
- [x] **BACKEND1** · BACKEND · Adopt the lockedin project structure: `AGENTS.md`, `CLAUDE.md`, `SETUP.md`, `TASKS.md`, `docs/`, `.claude/skills/`, merged `.gitignore`, project README. · Needs: — · Done when: `grep -rn "\[FILL" SETUP.md AGENTS.md docs/` returns nothing and `python3 server.py` still serves the wall. — done 2026-11-30

## Log

- 2026-11-30 SETUP OWNER: Project created from the project-structure template.
- 2026-11-30 SETUP OWNER: Queue order flipped to newest-first; new tasks go on top and completed rows move to **Done**.
- 2026-11-30 BACKEND1 BACKEND: Structure adopted. Lanes: UI owns `index.html` only; BACKEND owns `server.py`, the region scripts, and the JSON data; OWNER keeps upstream and repo decisions. `python3 server.py` still serves the wall; no code changed.
- 2026-11-30 BACKEND1 BACKEND: Roles recorded in `SETUP.md` from the session that did this work — both lanes on T3 Code + `ollama-cloud/deepseek-v4.1-flash:1017`. UI should move to a frontier model before real UI work.
- 2026-11-30 BACKEND2 BACKEND: Five baseline feature docs written from the code. Open queue is BACKEND3 (TLS), BACKEND4 (tests), UI1 (reduced motion, focus).
- 2026-11-30 OWNER (non-task, any agent): Product purpose recorded as "anti-macet app for Bandung visitors, outsiders first" in `docs/0-strategy.md` (§1, glossary), the `AGENTS.md` project line and `README.md`. Route-finding captured as idea `I01` (raw, not planned); no code or tasks changed. Strategy rules and risks still describe the local-wall build — I01 lists what the visitor direction puts in question.
- 2026-11-30 OWNER (non-task, any agent): Vendored the 53 skills from `coreyhaines31/marketingskills` into `.claude/skills/` (verbatim, claude-code only, copied not symlinked) plus `skills-lock.json`. No code or lane files changed. Rule 6 "done check" (every agent in `SETUP.md` lists them) not yet run on the opencode + deepseek rows.
- 2026-11-30 OWNER (non-task, any agent): Pre-build market research with `competitor-profiling` → `competitor-profiles/` (5 profiles, `_summary.md`, `_market-and-feasibility.md`, raw notes). Evidence only; no code, tasks or strategy rules changed. No SEO data source was connected, so no traffic metrics. Unresolved and OWNER-lane: whether the city allows public re-streaming, and the TomTom/Google terms.
- 2026-11-30 DESIGN (non-task, any agent): `/ds4a init` on the new `bnw` tone — `DESIGN.md` + `.ds4a/project.md`, light and dark prints, type `dashboard`, 5 contracts. UI now owns `DESIGN.md` and `.ds4a/`. UI2 queued; `SETUP.md` still requires the UI row to move to a frontier model before page work.
- 2026-11-30 OWNER (non-task, any agent): **Exception to Rules 3 and 5** — the owner asked for Phase 3 (BACKEND5, OWNER1, UI3, parked OWNER2) to be split straight from the research, with no plan doc and no grilling. Scope is only the corridor regroup; reroute stays raw in I01. Split follows Rule 2: BACKEND5 is the data contract, UI3 `Needs` it, so no line was added to `docs/4-contract-requests.md`. UI3 also `Needs` UI2 because both edit `index.html` chip styling. The new feature doc will be `draft` until it is grilled.
- 2026-11-30 BACKEND5 BACKEND: Nine corridors in `corridors.json`, 91 cameras, Cikapayang in both `dago` and `riau`; `/api/cams` now carries `corridors` and `/api/corridors` serves the file order. UI3 can build the chip strip: corridor ids/names only, counts from the pool. `corridors.json` is hand-editable data; no restart needed.
- 2026-11-30 UI2 UI: `index.html` now reads only `--color-*` tokens in two prints; the head resolver sets `data-theme` before the stylesheet and the header button cycles auto/light/dark via `wall-theme`; video chrome stays fixed dark. Docs updated to the ink/hollow dot and the theme behaviour. BACKEND: no API change.
- 2026-11-30 UI3 UI: `#corridor-chips` renders `/api/corridors` in file order with live-pool counts; one active group at a time, and the `#kecamatan` select is the second control. Clicking a corridor shows exactly its cameras, resets to page 1, and toggles off; a zero-count corridor is hidden. Docs: region-filter and camera-wall updated, corridors doc now says the feature is built. BACKEND: no API or data change; `corridors.json` is untouched.
- 2026-11-30 UI4 UI: fatal media errors now destroy the Hls instance, reset the `<video>`, and start a fresh player (up to three rebuilds) instead of calling `recoverMediaError()`; no snapshot fallback. Network errors still use `startLoad()`, and paging guards against detached rebuilds. Camera-wall doc updated. The Alun-Alun 02 camera still ends in `stream error`: its upstream playlist is non-monotonic and its H.264 segments throw decode errors, so no client-side change makes that feed stable.
