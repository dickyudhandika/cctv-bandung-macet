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

## Phase 2 — Hardening

- [ ] **BACKEND3** · BACKEND · Verify the origin's TLS chain and enable certificate verification if it holds. `server.py` currently sets `CERT_NONE` and disables hostname checks, so the proxy trusts any certificate. · Needs: — · Done when: `/api/cams` and playback through `/hls` both work with a default `ssl.create_default_context()`, or the feature doc records the exact chain gap and why verification stays off.
- [ ] **BACKEND4** · BACKEND · Add `unittest` coverage for the pure helpers: `_fix_url`, the manifest-rewrite branch of `/hls`, and `in_ring`/`inside` in `build_regions.py`. · Needs: — · Done when: `python3 -m unittest` passes and the test command is in `AGENTS.md`.
- [ ] **UI1** · UI · Respect `prefers-reduced-motion` — the live dot pulses forever — and give every button, input, and chip a visible `:focus-visible` ring. · Needs: — · Done when: with reduced motion on there is no pulse, tabbing shows a focus ring on every control, and the 6 × 6 grid still fills the viewport.

## Parked — not blocking

_none_

## Done

- [x] **BACKEND2** · BACKEND · Baseline feature docs for what already ships: camera wall, region filter, liveness probe, HLS proxy, region map — one folder each plus a catalog entry. · Needs: — · Done when: `docs/3-features.md` lists every shipped feature and each link resolves. — done 2026-11-30
- [x] **BACKEND1** · BACKEND · Adopt the lockedin project structure: `AGENTS.md`, `CLAUDE.md`, `SETUP.md`, `TASKS.md`, `docs/`, `.claude/skills/`, merged `.gitignore`, project README. · Needs: — · Done when: `grep -rn "\[FILL" SETUP.md AGENTS.md docs/` returns nothing and `python3 server.py` still serves the wall. — done 2026-11-30

## Log

- 2026-11-30 SETUP OWNER: Project created from the project-structure template.
- 2026-11-30 SETUP OWNER: Queue order flipped to newest-first; new tasks go on top and completed rows move to **Done**.
- 2026-11-30 BACKEND1 BACKEND: Structure adopted. Lanes: UI owns `index.html` only; BACKEND owns `server.py`, the region scripts, and the JSON data; OWNER keeps upstream and repo decisions. `python3 server.py` still serves the wall; no code changed.
- 2026-11-30 BACKEND1 BACKEND: Roles recorded in `SETUP.md` from the session that did this work — both lanes on T3 Code + `ollama-cloud/deepseek-v4.1-flash:1017`. UI should move to a frontier model before real UI work.
- 2026-11-30 BACKEND2 BACKEND: Five baseline feature docs written from the code. Open queue is BACKEND3 (TLS), BACKEND4 (tests), UI1 (reduced motion, focus).
