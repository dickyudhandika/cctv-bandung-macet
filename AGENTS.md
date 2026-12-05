# AGENTS.md

Project context for coding agents (Claude Code, opencode, etc.). Read this first; keep it small and evergreen.

## Project

**CCTV Bandung Macet** (repo `cctv-bandung-macet`) — *An anti-macet (anti-traffic-jam) app for people visiting Bandung: live road cameras today, alternative routes planned. Visitors first, locals second.* Today's build is a local wall of Bandung's public CCTV feeds from Pelindung, ATCS Dishub, ATCS KBB, Dishub Kab. Bandung and Cimahi Smart City, grouped by visitor corridor with kecamatan for locals. Why and for whom: [`docs/0-strategy.md`](docs/0-strategy.md).

**Stack:**
- Frontend: one static `index.html` — vanilla JS, CSS custom properties, hls.js 1.5.17 from jsDelivr.
- Backend / data: Python 3, standard library only (`http.server`, `urllib`); JSON files on disk.
- Deploy: none. `python3 server.py` on `127.0.0.1:8765`; upstreams are `pelindung.bandung.go.id`, `atcs-dishub.bandung.go.id`, `atcs.bandungbaratkab.go.id`, `dishub.bandungkab.go.id` and `demo-cctv.cimahikota.go.id`.

## Layout

- `SETUP.md` — which agent and model run each role in this repo. Read by Rule 0 before anything else.
- `server.py` — static page, `/api/cams`, `/hls` proxy. Single process, no database.
- `index.html` — the wall: header controls, region chips, tile grid, players.
- `regions.json` — camera id → kecamatan. `kec_osm.json` — boundary polygons. `cams.json` — cached camera list from the city API.
- `fetch_kec.py`, `build_regions.py` — one-off scripts that rebuild the region map.
- `fetch_atcs.py`, `atcs.json` — one-off ATCS Kota catalog refresh and the committed camera list.
- `fetch_kbb.py`, `kbb.json` — ATCS KBB Lembang/Padalarang subset (42 of 58) and its catalog.
- `fetch_kab.py`, `kab.json` — Dishub Kab. Bandung catalog (12 cameras).
- `fetch_cimahi.py`, `cimahi.json` — Cimahi Smart City catalog (17 channels, hand-maintained coordinates).
- `coverage.py` — prints every wall corridor with camera and live counts; exits 1 on a blind corridor.
- `docs/` — single source of truth for product and strategy. **Read first when the question is "what should we build / how does it work / what does this term mean".** Structure: [`docs/README.md`](docs/README.md).
  - `docs/0-strategy.md` — the bet, rules of the game, risks, glossary, and the **Now** stage (Rule 8).
  - `docs/1-ideas/` — raw ideas in the owner's words, before any plan (`I##-slug.md`).
  - `docs/2-plans/` — build scopes and plans.
  - `docs/3-features.md` — feature catalog (high level); detail per feature in `docs/3-features/<feature>/`.
  - `docs/5-review.md` — what blocks a task in review, and the reviewer brief (Rule 9).
- `competitor-profiles/` — market research from the `competitor-profiling` skill: one profile per competitor, `_summary.md`, `_market-and-feasibility.md`, raw notes under `raw/<slug>/<date>/`. Evidence for triaging ideas; not a spec.
- `.claude/skills/` — local project skills, one folder each, gitignored; read by Claude Code and opencode (Rule 6).

## Lanes — the frontier model builds UI, the cheap model builds the backend

Plans in `docs/` are specs. **Execution runs from [`TASKS.md`](TASKS.md)**, where every task has exactly one owner. Which agent and model run each lane is set in [`SETUP.md`](SETUP.md), never here.

| Lane | Who runs it | Owns |
|---|---|---|
| **UI** | the UI row in [`SETUP.md`](SETUP.md) (frontier model) | `index.html`, `DESIGN.md`, `.ds4a/` — markup, styles, the design system, client-side state, animations, page copy, tile and control behavior. |
| **BACKEND** | the BACKEND row in [`SETUP.md`](SETUP.md) (cheap model) | `server.py`, `fetch_kec.py`, `build_regions.py`, `fetch_atcs.py`, `fetch_kbb.py`, `fetch_kab.py`, `fetch_cimahi.py`, `coverage.py`, `cams.json`, `atcs.json`, `kbb.json`, `kab.json`, `cimahi.json`, `kec_osm.json`, `regions.json`, `.gitignore`, any new config. |
| **OWNER** | the human | Upstream decisions: whether to use the feeds at all, what to ask the city, repo visibility, which kecamatan matter. Agents never execute these. |
| **Extra roles** | their rows in `SETUP.md` | What each row's **Owns** column says. |

`docs/**`, `TASKS.md`, `README.md`, `SETUP.md`, `AGENTS.md`, `CLAUDE.md`, and tests are shared: update the docs/tests for your own change; never rewrite the other lane's tests to make them pass. A new dependency or config change is BACKEND's call — file a request. The owner can override any rule; record the exception in the `TASKS.md` Log.

### Rule 0 — Setup (before Rule 1)

Read [`SETUP.md`](SETUP.md). Stop all work and run the setup interview with the `grilling` skill (install it locally first — Rule 6) when any of these is true:

- a cell in `SETUP.md` still says `FILL:` — an unfilled role;
- `git config user.name` is not the name in **Confirmed by** — a new person inherited someone else's models;
- the work needs a role that is not in `SETUP.md` (e.g. captions with no `CAPTION` row). Never hand it to UI or BACKEND instead.

The interview asks, per role: the agent, the model ID, the effort, the switch command, and for an extra role what it owns and which skill it must load. Write the answers into `SETUP.md`, set **Confirmed by** to the current `git config user.name` and today's date, log it in `TASKS.md`, then continue with Rule 1.

### Rule 1 — Pre-flight (before any work)

1. **Who am I?** A session started by a review or escalation brief (Rule 9) takes that role and skips the rest of this rule. Otherwise: Find the row in `SETUP.md` whose agent and model match the ones you are running on — that row's role is your lane. No row matches → you are nobody for task work; stop and say: "`<ROLE>` work runs on `<agent>` + `<model>`. Switch with `<switch command>`." Non-task work — capturing an idea, editing docs, answering a question — runs on any agent.
2. **Read `TASKS.md`.** If a task of yours is `[~]`, resume it.
3. **Otherwise take the first `[ ]` task, top to bottom, whose `Needs` are all `[x]`.** The queue is newest-first, so that is the newest ready task. Rows under **Parked — not blocking** are not in the queue.
4. **Owner check.** If it is not yours, **stop before touching code**:
   > Next task is `<ID> <title>`, owned by `<ROLE>`. Run it in `<agent>` on `<model>` (`<switch command>`).

   An `OWNER` task is a human task — say so and stop. Exception: a ready task of your own lane further down may run in parallel; say so, then take it.
5. **Announce** `Starting <ID> <title> as <ROLE>` and mark it `[~]`.

### Rule 2 — Stay in your lane

- Edit only files your lane owns. Never edit the other lane's files, even for a "quick fix".
- UI needs data, an endpoint, a field, or a BACKEND fix → add a line to [`docs/4-contract-requests.md`](docs/4-contract-requests.md), mock/continue, and let BACKEND clear it before its next task. Do not build the BACKEND side yourself.
- BACKEND needs a visual, copy, or interaction change → queue it as a `UI` task. Do not edit UI files.
- Work that belongs to an extra role → queue it as that role's task. If the role does not exist yet, Rule 0 sets it up first.
- A task that crosses lanes is split before it starts: BACKEND contract first, then the UI task with `Needs:` pointing at it.

### Rule 3 — Plans are grilled, then become tasks before code

A doc in `docs/` is a spec, not a work order.

- **Grill before review.** A plan in `docs/2-plans/` moves from `draft` to `reviewed` only after a grilling session with the owner (the `grilling` skill, installed locally; the owner can type `/grill-me`). The plan then carries `**Grilled:** YYYY-MM-DD` and its **Decisions** table is filled from the session. No `Grilled` line → still `draft`.
- When the user says **execute**, **run**, or **build** a plan:
  1. Check the plan has a `**Grilled:**` date. If not, grill it first.
  2. Check `TASKS.md` has a task for every plan item you'll touch.
  3. If not, add them — one lane per task, with `Needs` and `Done when`, at the top of their phase — **before writing code**. A mixed item becomes a BACKEND task plus a UI task. A new phase gets its `**For:**` line (Rule 8).
  4. Only then run the pre-flight and start.

A plan stays `**Status:** reviewed` until all its tasks are `[x]`; then mark it `done` (and archive it unless it's evergreen).

### Rule 4 — Flag done so the next task can start

A task Rule 9 covers is done only after its fresh review returns `pass`.

Done means the task's **Done when** is true (tests pass, flow verified, evidence in the Log). Then, in the same session:

1. `[~]` → `[x]` in `TASKS.md`, append `— done YYYY-MM-DD`, and move the row to **Done** at the bottom.
2. Add one line to the **Log**: `YYYY-MM-DD <ID> <LANE>: <what changed, what the other lane must know>`.
3. Run Rule 1 again. Yours → continue. Other lane → stop with the handoff message.

Never mark `[x]` if checks fail. Blocked outside your lane → `[!]` with the reason and stop.

**Status markers:** `[ ]` todo · `[~]` in progress · `[x]` done · `[!]` blocked.

### Rule 5 — Ideas are captured, then checked against Now

A new idea, request, or complaint from the owner goes into [`docs/1-ideas/`](docs/1-ideas/README.md) as the next `I##-slug.md` (copy [`_template.md`](docs/1-ideas/_template.md)), status `[ ] raw`, with the owner's words kept verbatim under **Said**.

- Capture only. Do not plan, design, or code it, and do not add it to `TASKS.md`.
- **Then ask the owner once:** "Is this for **Now: <stage>**?", naming the stage on the **Now** line of [`docs/0-strategy.md`](docs/0-strategy.md). The answer is the idea's **Verdict**:

  | Verdict | What happens next |
  |---|---|
  | `milestone` | Build it: a plan in `docs/2-plans/`, grilled, split into tasks (Rule 3). Its phase gets `**For:** milestone`. |
  | `side quest` | Build it the same way. Its phase gets `**For:** side quest`. |
  | `later` | Park it. It stays in `docs/1-ideas/` as `[~] triaged`. |
  | `new direction` | The owner wants a different Now stage: run the `change-direction` skill first (Rule 8). |

- **Never block.** If the owner says "just build it" without choosing, the verdict is `side quest`. The owner can `drop` an idea at any time.
- **Skip the question** for a fix to work already in `TASKS.md`, and while the **Now** line is empty (`—` or `[FILL`). Then triage as before: the owner or BACKEND sets `build`, `park`, or `drop`.
- An idea never jumps straight to code.

### Rule 6 — Skills live in one place

A skill is an optional how-to an agent loads on demand. It is not a rule: anything every agent must follow belongs in this file or in tests.

- **One folder:** `.claude/skills/<name>/SKILL.md`. Claude Code and opencode both read it. The folder is **local only**: `.gitignore` excludes `.claude/`, so a clone stays lean and each person installs only the skills they use. Never copy a skill into another tool's folder (`.opencode/skills/`, `.agents/skills/`). If a new agent reads somewhere else, point that folder here with a symlink.
- **Only skill folders in it.** Every subfolder is scanned as a skill, so no `_template/` folder; use the skeleton below.
- **Write for the strictest reader.** `name` equals the folder name (lowercase letters, digits, single hyphens; at most 64 characters). `description` says what it does and when to use it (at most 1024 characters, in quotes). `SKILL.md` stays under 500 lines; the rest goes in `references/` or `scripts/`. No tool-specific frontmatter such as `disable-model-invocation` in a skill written here.
- **Vendored skills stay verbatim.** A skill copied from another repo is kept byte-for-byte as upstream ships it, tool-specific keys included, and its source is listed below. Update it by copying the new upstream version, never by editing it here.
- **Lane-specific skills** still go in this folder; say the lane in the description.
- **Name the must-use skills.** Whether a skill triggers from its description varies by tool and model, so when a task must use one, say so here or in the task row ("use the `<name>` skill").
- **Done check.** After adding a skill, ask every agent in `SETUP.md` "what skills are available?". All must list it; if not, fix it before marking the task `[x]`.

**Must-use skills:**

| Skill | Source | Use it for |
|---|---|---|
| `grilling` | vendored locally from [`mattpocock/skills`](https://github.com/mattpocock/skills) `skills/productivity/grilling` | Every plan before `reviewed` (Rule 3) and every setup interview (Rule 0). Any agent, any role. |
| `grill-me` | vendored locally from [`mattpocock/skills`](https://github.com/mattpocock/skills) `skills/productivity/grill-me` | The owner's `/grill-me` command; it only calls `grilling`. |
| `change-direction` | copied locally from the [lockedin template](https://github.com/dickyudhandika/lockedin-project-structure) `.claude/skills/change-direction` | Every change of the **Now** stage (Rule 8). Any agent, any role; the owner answers. |

None of the three is committed. Install `grilling` and `grill-me` from [`mattpocock/skills`](https://github.com/mattpocock/skills) with `npx skills add` when you use an agent for planning, and copy `change-direction` from the template's `.claude/skills/change-direction/`.

**Other vendored skills** (optional, load on demand — not must-use): the 53 marketing skills installed locally under `.claude/skills/` other than the three above, from [`coreyhaines31/marketingskills`](https://github.com/coreyhaines31/marketingskills), installed with `npx skills add coreyhaines31/marketingskills --skill '*' -a claude-code --copy`. Pins are in `skills-lock.json`; the skills themselves are gitignored. Update by re-running that command, never by editing them here.

```md
---
name: example-skill
description: "What it does. Use when the user asks for X, Y, or Z."
---

# example-skill

Instructions.
```

### Rule 7 — Delegate inside the session

When a task needs another role's agent or model, look it up in `SETUP.md` and delegate it inside the current session with the tool's own delegation (a subagent, a delegate task, or a worker) so the brief, the work and the evidence stay together, and say so in the reply ("delegated inside this session/thread"). Before you hand off, check what the harness can spawn; hand off only when that role's agent or model is not reachable, and name the missing piece. Open a separate session, thread or worktree only when the owner asks for one; if you replace one, say the old one is closed. A delegated task keeps its owner lane — the delegating agent does not edit the other lane's files — and the delegation is recorded in the `TASKS.md` Log.

### Rule 8 — One Now stage, changed on purpose

[`docs/0-strategy.md`](docs/0-strategy.md) names one **Now** stage under "Stages and gates". It is the milestone every new idea is checked against (Rule 5).

- **Only the `change-direction` skill changes the Now line.** Run it when the owner says "change direction", when an idea's verdict is `new direction`, or when the owner asks to set an empty Now line.
- **Every phase says who it serves.** The line under each `## Phase` heading in `TASKS.md` is `**For:** milestone` or `**For:** side quest`. A phase without one is unsorted; the next direction change sorts it.
- **Changing direction never deletes work.** Open rows that no longer serve the Now stage move, unchanged, to **Parked — not blocking**, and the change is one `DIRECTION` line in the Log.

### Rule 9 — Code gets a fresh review before done

The session that builds a task never approves it. What blocks, the evidence it needs, and the reviewer brief are in [`docs/5-review.md`](docs/5-review.md). The REVIEW, BACKUP and ESCALATE rows are in [`SETUP.md`](SETUP.md).

**Which tasks.** Every task that changes code, config, a migration, or a build. Skip it for docs-only work, a copy, spacing, or timing tweak, content the owner reads before it ships, and `OWNER` tasks. Anything that touches sign-in, user data, payments, secrets, migrations, or deploy is always reviewed, however small.

**The loop.** The task stays `[~]` until it ends.

1. **Build,** then run the checks under "Common commands" until they are green.
2. **Commit locally:** this task's files only, staged by path, message starting with the task ID. Leave `TASKS.md` out, so the diff carries no account from the builder. Never push.
3. **Delegate a fresh REVIEW session** (Rule 7) with the brief in `docs/5-review.md`.
4. `pass` → Rule 4. The `TASKS.md` update may be its own local commit.
5. `block` → the builder fixes, runs the checks, commits, and a **new** REVIEW session checks.
6. **Second `block`** → ESCALATE gets one fix attempt, briefed with the task row, the commits, and the open findings. For that attempt it may edit the files of the task's lane. It runs the checks and commits, then a new REVIEW session checks.
7. **Still `block`** → `[!]`, with the open findings, for the owner.

- **Owner decisions skip the queue.** A finding that needs a product choice, legal wording, or accepting a risk goes straight to the owner, at any step.
- **Backup reviewer.** REVIEW can't be reached when its delegate fails to start, or ends with no verdict because of a usage limit, a sign-in problem, or an outage. Then delegate to BACKUP with the same brief. A `block` or a slow answer from REVIEW is no reason to switch, and BACKUP never stands in for ESCALATE. A BACKUP `block` counts as a round like any other. A BACKUP `pass` finishes the task (Rule 4) until REVIEW rechecks it.
- **Recheck backup passes.** Before a session takes a task, it looks in the Log for a `BACKUP: pass` with no later `REVIEW:` line for that ID, and delegates each one to REVIEW with the same brief and commits. `pass` → log it. `block` → set the row back to `[ ]`, put the open findings in the Log, and tell the owner, at once if it is security, privacy, or data loss. If REVIEW still can't be reached, carry on and try next session.
- **No reviewer, no done.** If the harness can reach neither REVIEW nor BACKUP, leave the task `[~]` and stop: "Review for `<ID>` runs on `<agent>` on `<model>` (`<switch command>`)." The builder never reviews its own work instead. The owner can waive a review for one task; record it in the Log.
- **Log every round,** naming who reviewed: `YYYY-MM-DD <ID> <REVIEW | BACKUP>: <pass | block>, round <n>, <count> blocking, commits <first>..<last>`.

## Naming

One format for every role, so any agent reads any file. Based on the Google [JavaScript](https://google.github.io/styleguide/jsguide.html), [HTML/CSS](https://google.github.io/styleguide/htmlcssguide.html) and [JSON](https://google.github.io/styleguide/jsoncguide.html) style guides. Where a framework, language, or an upstream API fixes a name (`index.html`, `__init__.py`, `cctv_name`), that name wins. New code follows this; existing names are fixed only when a task already touches the file.

| Thing | Format | Example |
|---|---|---|
| Task ID | `<ROLE><n>`, one counter per role | `UI3`, `BACKEND12`, `OWNER2` |
| Files and folders | lowercase ASCII kebab-case, no spaces — except Python modules, which stay snake_case (PEP 8) | `index.html`, `build_regions.py` |
| Ideas · plans · features | `I##-slug.md` · `2-plans/<slug>.md` · `3-features/<feature>/` | `I04-offline-mode.md` |
| Attachments | `assets/<what>-<variant>.<ext>` in the feature folder | `assets/wall-6x6.png` |
| **UI** — JS functions, variables | lowerCamelCase, no one-letter names | `applyFilter`, `regionNames` |
| **UI** — CSS classes | kebab-case, named for the role, not the look | `.error-status`, not `.red-text` |
| **UI** — HTML `id` | kebab-case, always with a hyphen | `user-profile` |
| **UI** — design tokens | kebab-case, `<group>-<name>` | `color-action`, `space-4` |
| **BACKEND** — API paths | lowercase kebab-case, plural nouns | `/api/cams` |
| **BACKEND** — Python modules, functions | snake_case | `build_regions.py`, `check_live` |
| **BACKEND** — database tables, columns | snake_case, tables plural | `order_items.created_at` |
| **BACKEND** — env vars | UPPER_SNAKE | `WALL_PORT` |
| Constants | UPPER_SNAKE at module level only; lowerCamelCase inside a function | `MAX_RETRIES` |
| JSON keys | lowerCamelCase; keys that mirror the city API keep its spelling | `cctv_name`, `stream_cctv`, `kecamatan` |

## Common commands

```bash
python3 server.py                 # → http://localhost:8765
python3 server.py 9000            # different port
python3 fetch_kec.py              # refresh OSM boundaries (~35 s, 1 request/s → kec_osm.json)
python3 build_regions.py          # re-assign every camera → regions.json
python3 fetch_atcs.py             # refresh ATCS Kota catalog (~45 requests, ~20 s → atcs.json)
python3 fetch_kbb.py              # refresh the KBB Lembang/Padalarang subset → kbb.json
python3 fetch_kab.py              # refresh Dishub Kab. Bandung → kab.json
python3 fetch_cimahi.py           # refresh Cimahi Smart City → cimahi.json
python3 coverage.py               # every corridor: camera and live counts
python3 -m unittest               # region geometry contract and /api/regions
```

No install step, no build step, no dependencies. Tests: `python3 -m unittest` (`test_server.py`, stdlib only).

## Conventions

- **Standard library only.** `server.py` must run on a clean `python3`; a new dependency is BACKEND's call and needs an owner reason first.
- **The wall is read-only.** No accounts, no writes from the browser, no video recorded or stored. `server.py` keeps state in memory and reads the committed JSON; the only file it writes is the camera-list cache.
- **Be a polite client of the city.** Cache the camera list for an hour and liveness for five minutes; keep probing at 20 workers or fewer. Don't raise those without an owner decision.
- **Source of truth for product decisions is `docs/`.** If code and `docs/` disagree, fix the code, then update `docs/`.
- **`DESIGN.md` is generated.** The visual source of truth is `DESIGN.md`, produced by ds4a from `.ds4a/project.md` plus the `terminal` tone (in the ds4a skill library). Edit the overlay or the tone, then re-run `/ds4a resolve`; never hand-edit `DESIGN.md`.
- **Keep `docs/` current with every change.** Don't let code land ahead of docs. A new feature → a `docs/3-features/<feature>/` doc plus a `3-features.md` entry; changed behavior → edit that feature doc (and its `**Status:**`); a new secret, env var, or ops step → the relevant feature doc.
- **Archive finished docs.** When a plan/feature doc is fully implemented (or only describes completed one-off work), move it to `docs/9-archive/` instead of deleting it. Evergreen docs (strategy, the feature catalog) stay in `docs/`.
- **Plan docs carry a status.** Every plan/feature doc has a status line under the title: `**Status:** draft | reviewed | done`. `draft` = written, not grilled; `reviewed` = grilled and agreed, not yet executed; `done` = executed. Only `done` docs get moved to `docs/9-archive/`, except feature docs that describe a feature that still ships.
- **Keep this file small.** If a rule only matters for one folder, put it in that folder's `AGENTS.md`. Only project-wide rules belong here.
- **No secrets in this file.** This project needs none: the city API is public and unauthenticated. If that changes, the key goes in a gitignored `.env` and the shape in `.env.example`.
- **Don't add comments to code unless asked.** Match existing style.
- **No commits unless explicitly asked,** except the local task commits in Rule 9. Never push unless asked.
