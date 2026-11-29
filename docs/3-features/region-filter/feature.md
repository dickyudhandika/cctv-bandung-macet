# Region filter
> Kecamatan chips, live counts, search — the wall narrowed to one district.

*Rev 2026-11-30. Plan: none — shipped before the structure landed. Tasks: —.*

**Status:** done

---

## 1. What it is

A strip of chips under the header: `All` plus one per kecamatan, each with the number of cameras currently in the pool. Clicking one filters the grid; the chip stays highlighted while it is active.

## 2. How it works

- `regionNames()` derives the district list from `cams`, with `Tanpa lokasi` for any camera missing a region.
- `buildRegions()` counts the *visible* pool — after the live-only toggle, before the region filter — so the numbers answer "where are the live cameras", not "where are all the cameras".
- The strip is rebuilt on every `applyFilter()`, which keeps counts and highlight in sync. The active chip is scrolled into view.
- `region` is a single string: `'ALL'` or a district name. Search matches `cctv_name` and `dinas`, case-insensitively, as a substring.
- Changing region resets `page` to 0.
- A district with no cameras in the pool is omitted, so with `live only` checked the strip follows reality.

## 3. Surfaces

| Surface | Lane | Notes |
|---|---|---|
| `index.html` — `#regions`, chip build and click | UI | Buttons, not links; no routing. |
| `regions.json` — camera id → district | BACKEND | Written by `build_regions.py`; see [`../region-map/feature.md`](../region-map/feature.md). |

## 4. Decisions

- **Counts from the pool, not the whole list.** A chip that says 12 when only 3 are live would be a lie the user cannot see through.
- **One chip at a time.** Multi-select would need an "any of" search and a clearer active state for little gain on 30 districts.
- **Search includes `dinas`.** The operator name is often how a camera is known ("Dishub", "Satpol PP"), so it is searchable even though it is not displayed.

## 5. Config and ops

None. The district names are whatever `regions.json` contains; `build_regions.py` pretty-prints them (`Astanaanyar` → `Astana Anyar`, camelCase split).

## 6. Attachments

None.
