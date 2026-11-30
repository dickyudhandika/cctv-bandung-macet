---
tone: bnw
type: dashboard
exclude_components: [Field, Fieldset, Form, RadioGroup, Table, Modal, Tabs, Sidebar]
---

## Colors

### Wall mapping

The wall in `index.html` keeps its existing roles, renamed to tokens:

| Current inline var | Token | Why |
|---|---|---|
| `--bg` | `background` | Canvas behind the video grid. |
| `--panel` | `muted` | Control surfaces and hover fills. |
| `--line` | `border` | Tile and header hairlines. Controls use `border-strong`. |
| `--text` | `foreground` | Names, counts, labels. |
| `--dim` | `muted-foreground` | Kecamatan, stats, placeholders. |
| `--live` | `primary` | Live is ink, not green. Solid dot = live. |
| `--dead` | `muted-foreground` | Offline recedes: hollow dot + "offline". |
| `--accent` | `foreground` | Loading and busy text. No blue exists. |

- **The video is the only color on the wall.** Chrome stays monochrome; never tint a tile, a chip, or the header.
- **Live and offline are shapes, not hues.** Solid ink dot + "live"; 1px hollow dot + "offline". There is no red/green pair in this system.
- **`destructive` is for a real failure only:** stream error, TLS failure, "failed to load camera list". Not for a camera that is simply offline.
- **After the UI2 migration the page reads only `var(--color-*)`.** No `--bg`, `--live`, or raw hex remains in `index.html`.

### Which value wins

- **The frontmatter is the source.** `colors.*` is the light print; `colors.dark.*` is the dark print. The token-roles table above lists the light print only.
- **A prose value is read in the active print.** When this doc says `background`, read the value for the current `data-theme`, not always `#FFFFFF`.
- **One exception, deliberately:** `destructive` is `#A31515` on paper and `#FF7A7A` on ink. Text on it follows `primary-foreground` (white on paper, near-black on ink).

### Mode control

One control in the header cycles `auto → light → dark`. The label names the current state ("Theme: auto"), not the next one. It is a button, not a checkbox; three states do not fit `aria-pressed`.

```html
<script>
  // Before the stylesheet, so the first paint is already the right print.
  const os = matchMedia('(prefers-color-scheme: dark)');
  function applyTheme(choice = localStorage.getItem('wall-theme') || 'auto') {
    const dark = choice === 'dark' || (choice === 'auto' && os.matches);
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    document.documentElement.dataset.themeChoice = choice;
  }
  applyTheme();
  os.addEventListener('change', () => {
    if ((localStorage.getItem('wall-theme') || 'auto') === 'auto') applyTheme('auto');
  });
</script>
```

- **Storage key:** `wall-theme`, values `auto` | `light` | `dark`. Never store the resolved `light`/`dark` under `auto`; that freezes the OS choice.
- **The control calls `applyTheme(next)`** after writing `wall-theme`, and reads `data-theme-choice` for its label. The head script resolves the first paint only.
- **No flash:** the script runs in `<head>` before the `<style>` block and before hls.js. No `transition` on the first paint.
- **Only the attribute changes at runtime.** Do not toggle classes on `<body>` or per component.

## Layout

<!-- replace -->

The wall is a viewport, not a page.

- **Full-bleed, no max-width.** `html, body { height: 100% }`; `main` scrolls; the header is sticky. The dashboard `1200px` content cap does not apply.
- **The grid is the layout.** `repeat(cols, minmax(0, 1fr))` with `grid-auto-rows: minmax(0, 1fr)`. Columns are `ceil(sqrt(tiles))` from the 2×2…6×6 picker.
- **Gaps come from the scale.** Grid gap `spacing.sm` (8px), outer padding `spacing.md` (12px), header padding `spacing.md spacing.lg` (12px 16px). Never 5, 7, 10, or 14px.
- **Every tile is equal.** No hero tile, no featured tile. Solo mode is the only size change: one tile fills the grid.
- **The header wraps; it never scrolls sideways as a whole.** Region chips get their own row and scroll horizontally inside it.
- **Minimum tile height is 90px.** Below 700px viewport the gap drops to `spacing.xs` (4px) and search narrows; the grid still fills the viewport.

## Do's and Don'ts

### The wall

- ✅ **Do** use `label-xs` uppercase with 0.06–0.14em tracking for kecamatan names, stats, and status words.
- ✅ **Do** use `font-variant-numeric: tabular-nums` for live counts, camera counts, and page numbers.
- ✅ **Do** give every button, input, and chip a `:focus-visible` ring: `2px solid var(--color-primary)`, `outline-offset: 2px`.
- ✅ **Do** treat region chips as toggle buttons (`<button aria-pressed>`), not badges. Pills are geometry, not semantics. Selected = `primary` fill with `primary-foreground`; unselected = transparent with a `border` hairline and `muted-foreground`. The count is tabular at `opacity: 0.65`.
- ✅ **Do** give the search input an `aria-label`; it has no visible label, and the placeholder is a hint, not the name.
- ✅ **Do** give header icon buttons (`←`, `→`, `⟳`, page, theme) a persistent 1px `border-strong` edge on the `ghost` variant. In a dense control bar a hover-only border reads as plain text; the boundary is the affordance.
- ✅ **Do** keep the video frame and its label bar out of the theme: black letterbox and a dark gradient over the video in both prints. They sit on the image, not on the page; the tile's border is the only themed edge.
- ✅ **Do** tint the sticky header from the token: `color-mix(in srgb, var(--color-background) 92%, transparent)` with backdrop blur. A fixed dark rgba leaves a black band in light mode.
- ❌ **Don't** add an accent color. There is no accent token; `primary` is ink.
- ❌ **Don't** use `destructive` for an offline camera. Offline is quiet; only a broken stream is an error.
- ❌ **Don't** set text below 11px, and don't keep the current 8.5px labels.
- ❌ **Don't** add shadows to tiles. A tile is a flush card with a hairline; on ink a shadow is invisible anyway.

### Modes

- ❌ **Don't** branch on `data-theme` inside a component. Read tokens.
- ❌ **Don't** duplicate the dark palette inside a `prefers-color-scheme` media query. The head script sets `data-theme`; CSS has exactly two blocks.
