# I03 — Small floating map

- **Status:** `[x]` done — built as a floating card in `UI12` (2026-12-02)
- **Captured:** 2026-12-02
- **From:** owner
- **Said:** "thinking the map its a small floating here."
- **One sentence:** At 1280 × 800 the map drawing fills only the middle ~40% of its 630px-tall right-hand panel, so it reads as a small thumbnail floating in empty space while still costing the grid 280px of width.

## Problem

The map added by `UI11` is a fixed right-hand column the full height of `<main>`. Measured on `localhost:8765` at 1280 × 800:

- panel `280 × 630`, map view `279 × 496`;
- the Bandung Raya drawing is `223 × 218`, centred, with roughly `140px` of empty black above and below;
- the same panel takes `280px` from the grid, so `6 × 6` tiles are `156px` wide instead of `203px`.

The owner annotated the map area in the running page and wrote the line above. The annotation is at [`assets/map-floating-annotation.png`](assets/map-floating-annotation.png).

## Idea as told

The map should read as a small floating element, not a full-height column with a thumbnail in the middle. The note does not say whether the panel itself should float over the grid or whether the drawing should simply fill the panel it has.

Directions floated, kept unresolved:

1. **Floating card over the grid** — a fixed ~`280 × 280` map at a corner of the grid, toggled by `[MAP]`; gives the grid its width back, but covers tiles and complicates the phone drawer.
2. **Fill the existing panel** — size the map view to the square Bandung Raya frame and use the freed height for the readout/legend instead of empty black; no new interaction, but the column still costs `280px`.

Out of scope by prior decision: third-party tile basemaps, an extra road dataset, and a full-screen map replacement ([`../9-archive/location-map-picker.md`](../9-archive/location-map-picker.md) §2).

## Why it might matter

- **It looks broken.** A small drawing in a tall empty panel reads as a rendering failure, which is how the owner first reported it.
- **It costs the grid width.** A floating map would return `6 × 6` tiles from `156px` to `203px` at 1280 × 800.
- **It touches existing guarantees.** A floating overlay must not break `6 × 6` fill, the `390px` drawer, or the one-spatial-filter rule (`[PIN]`, `#corridor-chips`, `#kecamatan`).

## Open questions

- **Which reading is meant?** A floating panel card over the grid, or a map that fills the panel instead of floating inside it? The annotation covers the whole panel width, which fits either.
- **If floating:** which corner, what size, draggable or resizable, and does `[MAP]` hide it or collapse it to a tab?
- **Default state:** does a floating map stay open by default at `>= 1024px`, or become on-demand?
- **If the column stays:** what fills the empty height — legend, readout history, or a shorter panel?
- **Measurement:** the same 1280 × 800 and 390px checks in `UI11` should gate the change.

## Triage

> Filled by BACKEND or the owner at triage time. Leave empty while raw.

- **Verdict:** `build`
- **Why:** The owner saw the built map and asked to split it straight to a task. The map draws `223 × 218` inside a `279 × 496` view, so it reads as a small floating thumbnail with ~`140px` empty bands, while the panel still costs the grid `280px`. A floating card fixes both.
- **Plan doc:** none — owner exception to Rule 3 (no plan, no grilling)
- **Task IDs:** `UI12`
- **Decided on:** 2026-12-02
