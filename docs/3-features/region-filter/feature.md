# Corridor and region filter
> Corridor chips first, a kecamatan select for locals — the wall narrowed to one way in or one district.

*Rev 2026-12-02. Plan: none — corridor regroup split from research (`TASKS.md` Log exception); map sync from [`location-map-picker`](../../9-archive/location-map-picker.md). Tasks: UI3, BACKEND7, UI11.*

**Status:** done

---

## 1. What it is

A strip of corridor chips under the header: Tol Pasteur, Tol Buahbatu, Mohamad Toha, Kopo, Ledeng–Setiabudi, Dago, Alun-Alun–Braga–Asia Afrika, Riau, Cibaduyut — in the order `/api/corridors` returns, each with the number of cameras currently in the pool. Clicking one filters the grid; clicking it again clears it. A `Kecamatan` select beside the strip is the second control for locals, listing every district with cameras in the pool. One group is active at a time: a corridor, a kecamatan, or a map pin from the [location map picker](../location-map-picker/feature.md), never two. Picking one clears the others, and the active corridor or kecamatan is highlighted on the map. The pool is the merged Pelindung + ATCS list; an exact ATCS match is one tile, not two.

## 2. How it works

- `boot()` fetches `/api/cams` and `/api/corridors`; each camera carries `corridors` (ids), `kecamatan`, and `streams`. Counts include the 18 ATCS-only cameras and count each matched camera once.
- `poolCameras()` applies the live-only toggle. `countsFor()` counts that pool per corridor and per kecamatan. Counts come from the pool after live-only, before the corridor/region filter and before search, so a chip answers "where are the cameras", not "what matches my search" — the same rule the kecamatan chips used.
- `reconcileFilters()` clears an active group that has no cameras in the pool and enforces one group; a map pin clears both the corridor and the kecamatan. A corridor that disappears can never stay active behind an empty grid.
- `buildCorridors()` iterates the `/api/corridors` order, skips zero counts, and renders `<button class="chip" aria-pressed>`. Clicking the active chip toggles it off; clicking another sets it and clears the kecamatan.
- `buildKecamatan()` rebuilds `<select id="kecamatan">` with `All kecamatan (total)` plus one option per district and its count. Choosing a district clears the corridor.
- `applyFilter()` combines live-only, the active corridor (`c.corridors.includes(id)`), the active kecamatan, and the search term, then sorts by kecamatan then name. Any filter change resets `page` to 0.
- A camera in two corridors appears under both; the Cikapayang pair is in both Dago and Riau. The count on each chip is that corridor's membership in the pool, so the corridor counts can sum above the camera total.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `index.html` — `#corridor-chips`, chip build and click | UI | Buttons with `aria-pressed`, not links. |
| `index.html` — `#kecamatan` select | UI | The second control; keeps locals' district filter out of the visitor's way. |
| `/api/corridors` — ordered `{id, name}` | BACKEND | See [`../corridors/feature.md`](../corridors/feature.md). |
| `/api/cams` — `corridors` array on every camera | BACKEND | `[]` when the camera belongs to none. |
| `corridors.json`, `regions.json` | BACKEND | Data; names and order are edited without UI work. |

## 4. Decisions

- **Corridors first, kecamatan second.** A visitor names the entry, not the district; locals already know their kecamatan. The select keeps 30 districts out of the visitor's way.
- **One group at a time.** Corridor and district are alternatives, never a stack. It matches the existing one-chip decision and avoids empty intersections.
- **Counts from the pool.** Same rule as before: a chip count answers where the cameras are after live-only, not how many exist in the city. The pool is the merged Pelindung + ATCS list, so ATCS-only angles count and an exact ATCS match does not double-count.
- **The active chip toggles off.** There is no `All` chip before the corridors, so the first chip is Tol Pasteur; clicking the highlighted chip again is the clear action.
- **A zero corridor disappears.** A corridor with no cameras in the pool is not a filter you can click into.
- **A hidden active district resets to All.** Keeping a filter whose option is no longer visible would show an empty grid with no explanation.

## 5. Config and ops

None. Corridor names, order, and membership live in `corridors.json`; district names in `regions.json`; ATCS-only districts are baked into `atcs.json`. The server reads all three per request, so there is no restart.

## 6. Attachments

None.
