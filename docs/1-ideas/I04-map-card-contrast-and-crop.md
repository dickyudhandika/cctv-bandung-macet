# I04 — Map card is too dim and crops tiles

- **Status:** `[x]` done (`UI13`, 2026-12-02)
- **Captured:** 2026-12-02
- **From:** owner
- **Said:** "turns out this map is really sublte i cant see it clearly. maybe add border to highlight it?" · "this map really make camera cropped at behind, any idea to fix this?"
- **One sentence:** The floating map card reads as a faint rectangle because its border and district strokes are `#262626` on `#000`, and it permanently covers about two columns of live tiles at its default open state.

## Problem

Two separate costs of the `UI12` card, both seen on `localhost:8765`:

1. **Contrast.** The card's border is `1px solid var(--color-border)` = `#262626` on `#000` (about `1.5:1`). The kecamatan outlines use the same token, so the whole map reads as a dim sketch; only the dashed outer zones (`--color-border-strong`) and the `PASTEUR`-style labels are easy to see. The owner's annotation asks for a border to make the card itself legible.
2. **Crop.** The card is `280 × 408` at the bottom-right and covers roughly two columns over four rows of the `6 × 6` grid. The screenshots show the tiles behind it cut off. `[MAP]` hides the card, but it is open by default at `>= 1024px`, so the crop is the default state.

Attachments: [`assets/map-card-subtle.png`](assets/map-card-subtle.png) and [`assets/map-card-crop.png`](assets/map-card-crop.png).

## Idea as told

Add a border to highlight the map card. The second note asks for any fix to the cropped cameras and does not pick a mechanism.

Directions floated, kept unresolved:

1. **On-demand card.** Default closed; `[MAP]` opens it, closing restores all 36 tiles. No crop at rest. Changes the earlier "open by default on desktop" decision from the archived plan.
2. **Collapse after a pick.** Keep it open by default; after a pin or area click, collapse the card to a `[MAP]` tab so the filtered tiles are visible; reopen to adjust.
3. **Reserve a gutter.** Put the card in a right-hand gutter so it never overlaps; the grid loses `280px` again (`6 × 6` tiles `156px`) — this reopens the problem `UI12` fixed.
4. **Smaller or draggable card.** Reduce it to ~`220 × 330`, or let the owner drag it; it still covers something.

Border options:

- card border to `var(--color-border-strong)` (`#6B6B6B`) or `var(--color-foreground)` (`#E8E8E8`);
- the design system's corner-tick frame instead of a plain 1px rule;
- kecamatan strokes from `var(--color-border)` to `var(--color-border-strong)` so the districts read too, not just the card.

Recommended for triage: **border to `--color-border-strong` plus corner ticks, district strokes to `--color-border-strong`, and the card on demand (option 1)**. Option 2 is the fallback if the owner wants it always visible.

## Why it might matter

- **Legibility.** A `1.5:1` boundary is below the contrast of every other control; the owner cannot tell where the card starts.
- **Hidden product.** The grid is the reason the app exists; hiding ~8 of 36 tiles by default makes cameras easy to miss.
- **No new dependency.** Both fixes are CSS/token changes and a default-state change.

## Open questions

- **Default state:** on demand (closed until `[MAP]`), or open with auto-collapse after a pick?
- **Border strength:** `--color-border-strong` or `--color-foreground`? Corner ticks as well?
- **District strokes:** raise them to `--color-border-strong` too, or only frame the card?
- **Measuring:** `[MAP]` closed should leave 36 tiles at `>= 200px` and no scroll; open should keep the `280 × 408` card within `<= 420px`.

## Triage

> Filled by BACKEND or the owner at triage time. Leave empty while raw.

- **Verdict:** `build`
- **Why:** The owner asked to execute it directly. The border goes to `--color-border-strong` with 8px corner ticks, district strokes to the same token, and the card becomes on-demand (closed on every load), so no cameras are cropped until the map is opened.
- **Plan doc:** none — owner exception to Rule 3 (no plan, no grilling)
- **Task IDs:** `UI13`
- **Decided on:** 2026-12-02
