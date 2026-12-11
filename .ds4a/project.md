---
tone: terminal
type: dashboard
exclude_components: [Field, Fieldset, Form, RadioGroup, Table, Modal, Tabs, Sidebar]
---

## Colors

### Wall mapping

The wall in `index.html` reads these tokens:

| Role on the wall | Token | Why |
|---|---|---|
| Canvas behind the grid | `background` | Pure black in the default print. |
| Control surfaces, hover fills | `muted` | Barely lifted; never a tint. |
| Tile frames, header bottom rule | `border` | Hairline. Controls use `border-strong`. |
| Names, counts, labels | `foreground` | Off-white mono. |
| Kecamatan, stats, placeholders | `muted-foreground` | Recedes without dropping below 7:1. |
| `[LIVE]` | `primary` | Live is ink, not green. |
| `[OFFLINE]` | `muted-foreground` | Offline recedes, and the tile frame turns dashed. |
| `[UNREACHABLE]` | `muted-foreground` | The camera's source did not answer the probe. Not offline and not an error: the frame stays solid in `border-strong` and the tile says `source unreachable`. |
| `[LOADING]`, busy text | `foreground` | No blue exists. |
| `[ERR]` | `destructive` | Only a broken stream or a failed request. |

- **The video is the only color on the wall.** Chrome stays monochrome; never tint a tile, a chip, or the header.
- **Status is a bracketed word, not a dot.** `[LIVE]` in ink, `[OFFLINE]` and `[UNREACHABLE]` in `muted-foreground`, `[ERR]` in `destructive`. The solid/hollow dot pair from the bnw build is retired; there are no round shapes in this system.
- **`destructive` is for a real failure only:** stream error, TLS failure, "failed to load camera list". Not for a camera that is simply offline.
- **The page reads only `var(--color-*)`.** No raw hex in `index.html` outside the two token blocks.

### Which value wins

- **The frontmatter is the source.** `colors.*` is the paper print; `colors.dark.*` is the black print, which is the default on this wall.
- **A prose value is read in the active print.** When this doc says `background`, read the value for the current `data-theme`.
- **`destructive` differs by print on purpose:** `#A31515` on paper, `#FF6B6B` on black. Text on it follows `primary-foreground`.

### Mode control

One control in the header cycles `auto → light → dark`. The label names the current state ("Theme: dark"), not the next one. It is a button, not a checkbox; three states do not fit `aria-pressed`. With no stored choice the wall starts on `dark`, so the first press goes to `auto`.

```html
<script>
  // Before the stylesheet, so the first paint is already the right print.
  const os = matchMedia('(prefers-color-scheme: dark)');
  function applyTheme(choice = localStorage.getItem('wall-theme') || 'dark') {
    const dark = choice === 'dark' || (choice === 'auto' && os.matches);
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    document.documentElement.dataset.themeChoice = choice;
  }
  applyTheme();
  os.addEventListener('change', () => {
    if ((localStorage.getItem('wall-theme') || 'dark') === 'auto') applyTheme('auto');
  });
</script>
```

- **Storage key:** `wall-theme`, values `auto` | `light` | `dark`. A missing key means `dark`. Never store the resolved print under `auto`; that freezes the OS choice.
- **The control calls `applyTheme(next)`** after writing `wall-theme`, and reads `data-theme-choice` for its label. The head script resolves the first paint only.
- **No flash:** the script runs in `<head>` before the `<style>` block and before hls.js. No `transition` on the first paint.
- **Only the attribute changes at runtime.** Do not toggle classes on `<body>` or per component.

## Layout

<!-- replace -->

The wall is a viewport, not a page.

- **Full-bleed, no max-width.** `html, body { height: 100% }`; `main` scrolls; the header is sticky. The dashboard `1200px` content cap does not apply.
- **The grid is the layout.** `repeat(cols, minmax(0, 1fr))` with `grid-auto-rows: minmax(0, 1fr)`. Columns are `ceil(sqrt(tiles))` from the 2×2…6×6 picker.
- **Gaps come from the scale.** Grid gap `spacing.sm` (8px), outer padding `spacing.md` (12px), header padding `spacing.md spacing.lg` (12px 16px). Never 5, 7, 10, or 14px.
- **Every tile is equal.** No hero tile, no featured tile. Solo mode is the only size change: one tile fills the grid, framed in `primary`.
- **The header wraps; it never scrolls sideways as a whole.** Corridor and region chips get their own row and scroll horizontally inside it.
- **Minimum tile height is 90px.** Below 700px viewport the gap drops to `spacing.xs` (4px) and search narrows; the grid still fills the viewport.

## Do's and Don'ts

### The wall

- ✅ **Do** set the header title as a prompt: `> cctv bandung macet` with the `> ` in `muted-foreground`. An optional `▌` cursor may follow it, blinking only under `prefers-reduced-motion: no-preference`.
- ✅ **Do** use `label-xs` uppercase with 0.08–0.12em tracking for kecamatan names, stats, and status words.
- ✅ **Do** use `font-variant-numeric: tabular-nums` for live counts, camera counts, and page numbers.
- ✅ **Do** give every button, input, and chip a `:focus-visible` ring: `1px solid var(--color-primary)`, `outline-offset: 2px`.
- ✅ **Do** treat corridor and region chips as square toggle buttons (`<button aria-pressed>`). Selected = `primary` fill with `primary-foreground`; unselected = transparent with a `border-strong` edge and `muted-foreground` text. The count follows in brackets at `opacity: 0.65`, e.g. `DAGO [12]`.
- ✅ **Do** frame each tile with a 1px `border` hairline and square corners. An offline tile's frame turns `1px dashed var(--color-border-strong)`; an unreachable tile's frame stays solid but turns `border-strong`, with `source unreachable` centered in the tile; an error tile's frame stays solid and only its `[ERR]` label is red.
- ✅ **Do** keep the header opaque: solid `background` with a 1px `border` bottom rule. No blur, no translucency.
- ✅ **Do** give the search input an `aria-label`; it has no visible label, and the placeholder is a hint, not the name.
- ✅ **Do** give header icon buttons (`←`, `→`, `⟳`, page, theme) a persistent 1px `border-strong` edge. In a dense control bar a borderless mono glyph reads as plain text.
- ✅ **Do** keep the video frame and its label bar out of the theme: black letterbox and a dark gradient over the video in both prints. They sit on the image, not on the page; the tile frame is the only themed edge.
- ✅ **Do** use corner ticks for the empty-grid and "no cameras match" states, not on live tiles.
- ❌ **Don't** add an accent color or a green "live". There is no accent token; `primary` is ink.
- ❌ **Don't** use `destructive` for an offline camera. Offline is quiet; only a broken stream is an error.
- ❌ **Don't** draw an unreachable source as offline or as an error. Its host did not answer, so nobody knows whether the camera is on: no dashed frame, no red.
- ❌ **Don't** set text below 11px.
- ❌ **Don't** add shadows, glow, or scanlines to tiles. A tile is a flush frame with a hairline.

### Modes

- ❌ **Don't** branch on `data-theme` inside a component. Read tokens.
- ❌ **Don't** duplicate the dark palette inside a `prefers-color-scheme` media query. The head script sets `data-theme`; CSS has exactly two blocks.
