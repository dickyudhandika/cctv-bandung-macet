---
version: 1
name: bnw
description: >-
  Black and white. Ink on paper in light, paper on ink in dark, one deep red for
  errors and nothing else in chroma. Hairline rules, strong control edges, system
  fonts, small radii, uppercase micro-labels. The same plate printed twice.
colors:
  background: "#FFFFFF"            # Light canvas. Paper.
  foreground: "#0A0A0A"            # Light ink. 19.8:1 on background.
  secondary: "#525252"             # Mid gray. Secondary text and subtle elements.
  muted: "#F4F4F4"                 # Subtle background. Hover, selected, inset panels.
  border: "#DEDEDE"                # Hairline separation. Never a control boundary.
  border-strong: "#8A8A8A"         # Control boundaries. 3.4:1 on background.
  muted-foreground: "#595959"      # Secondary text, placeholders. 7.0:1 on background.
  primary: "#0A0A0A"               # The action color is ink. No accent hue exists.
  primary-foreground: "#FFFFFF"    # Text on primary. 19.8:1.
  destructive: "#A31515"           # The only chroma. Errors and destructive actions. 7.9:1 with white.
  dark:
    background: "#0A0A0A"          # Dark canvas. Ink.
    foreground: "#F5F5F5"          # Dark ink. 18.2:1 on background.
    secondary: "#A3A3A3"
    muted: "#171717"
    border: "#2E2E2E"              # Hairline separation on ink.
    border-strong: "#5C5C5C"       # Control boundaries. 3.2:1 on background.
    muted-foreground: "#A3A3A3"    # 7.9:1 on background.
    primary: "#F5F5F5"             # Action color is paper in the dark print.
    primary-foreground: "#0A0A0A"  # 18.2:1.
    destructive: "#FF7A7A"         # Light red on ink. 7.8:1 with dark text.
typography:
  # ── Titles (600) ──
  title-h1:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 48px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: -0.02em
  title-h2:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 40px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: -0.02em
  title-h3:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 32px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.01em
  title-h4:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: -0.01em
  title-h5:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  title-h6:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  # ── Labels (500) ──
  label-xl:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: -0.01em
  label-lg:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: -0.005em
  label-md:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: 0
  label-sm:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.43
    letterSpacing: 0
  label-xs:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.33
    letterSpacing: 0
  # ── Paragraphs (400) ──
  paragraph-xl:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: -0.01em
  paragraph-lg:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: -0.005em
  paragraph-md:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
  paragraph-sm:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    letterSpacing: 0
  paragraph-xs:
    fontFamily: "ui-sans-serif, -apple-system, \"SF Pro Text\", Inter, system-ui, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.33
    letterSpacing: 0
rounded:
  xs: 2px     # Badges, small inline elements
  sm: 4px     # Inputs, small controls
  md: 6px     # Cards, buttons
  lg: 8px     # Modals, large surfaces
  full: 9999px  # Pills, avatars
spacing:
  xs: 4px     # Tight gaps, badge padding
  sm: 8px     # Button gap, field gap, radio gap
  md: 12px    # Input padding, fieldset gap
  lg: 16px    # Input padding, card gap, radio-card padding
  xl: 24px    # Card padding, form gap, minimum section gap
  2xl: 32px   # Section spacing
  3xl: 48px   # Page-level spacing
  4xl: 64px   # Hero spacing, major page divisions
components:
  button:
    radius: 6px
    padding-sm: "8px 12px"
    padding-md: "10px 16px"
    padding-lg: "12px 24px"
    font-size-sm: 14px
    font-size-md: 16px
    font-size-lg: 24px
    font-weight: 500
    gap: 8px
    variants: [primary, secondary, ghost]
  input:
    radius: 6px
    padding-sm: "8px 12px"
    padding-md: "12px 16px"
    padding-lg: "16px 24px"
    font-size-sm: 14px
    font-size-md: 16px
    font-size-lg: 24px
    font-weight: 400
    border: "1px solid var(--color-border-strong)"
    variants: [default, error]
  card:
    radius: 6px
    padding: 24px
    border: "1px solid var(--color-border)"
    variants: [default, elevated, flush]
  badge:
    radius: 9999px
    padding: "4px 10px"
    font-size: 12px
    font-weight: 500
    gap: 4px
    variants: [default, primary, destructive]
  field:
    label-font-size: 14px
    label-font-weight: 500
    description-font-size: 14px
    description-color: muted-foreground
    error-font-size: 14px
    error-color: destructive
    gap: 8px
  fieldset:
    legend-font-size: 16px
    legend-font-weight: 500
    gap: 12px
  form:
    gap: 24px
  select:
    radius: 6px
    padding: "12px 16px"
    font-size: 16px
    font-weight: 400
    popup-radius: 6px
    popup-padding: 4px
    popup-max-height: 280px
    icon-rotation: 180deg
  radio-group:
    gap: 8px
    radio-card-padding: 16px
    radio-card-gap: 16px
    radio-card-padding-mobile: 14px
    checked-background: "color-mix(in srgb, var(--color-foreground) 6%, transparent)"
  modal:
    radius: 8px
    padding: 24px
    width-sm: 320px
    width-md: 480px
    width-lg: 640px
    backdrop: "rgba(0, 0, 0, 0.55)"
    shadow: elevated
    header-gap: 8px
    footer-gap: 16px
    variants: [sm, md, lg]
  tabs:
    radius: 4px
    trigger-padding: "8px 12px"
    trigger-font-size: 16px
    trigger-font-weight: 500
    indicator-height: 2px
    indicator-color: primary
    list-border: "1px solid var(--color-border)"
    variants: [underline]
  table:
    radius: 4px
    row-padding: "12px 16px"
    header-font-size: 14px
    header-font-weight: 500
    header-color: muted-foreground
    cell-font-size: 14px
    cell-font-weight: 400
    row-border: "1px solid var(--color-border)"
    hover-background: muted
    selected-background: "color-mix(in srgb, var(--color-foreground) 6%, transparent)"
    variants: [default]
  sidebar:
    radius: 4px
    width: 240px
    item-padding: "12px"
    item-font-size: 14px
    item-font-weight: 500
    item-gap: 8px
    section-header-padding: "8px 12px"
    section-header-font-size: 12px
    active-indicator: "2px solid var(--color-primary)"
    container-border: "1px solid var(--color-border)"
    variants: [default]
---

<!--
Generated by ds4a resolve — do not edit by hand. Edit .ds4a/project.md or the tone, then run /ds4a init.
Layers: core v1 + tone bnw v1 + project overlay
Project type: dashboard
Components excluded by overlay: Field, Fieldset, Form, RadioGroup, Table, Modal, Tabs, Sidebar
Sections replaced by overlay: Layout
Output: 721 lines (100% of the full resolved library)
-->

## Overview

Black and white, in two prints. The same plate, once on paper and once on ink.

**Structure is the style.** No accent hue, no tinted surfaces, no gradient decoration. Hierarchy comes from scale, weight, rules, and the whitespace between them.

- **One ink, two papers.** Light is `#FFFFFF` paper with `#0A0A0A` ink. Dark inverts the same pair. Every token keeps its name; no component knows which mode it is in.
- **Chroma is a signal, not a style.** `#A31515` is the only color in the system, and it is only for errors and destructive actions. Live, active, and selected states are ink, not green.
- **Borders carry structure.** On paper a hairline separates. On ink a shadow disappears, so hairlines and `border-strong` do the work instead of gray fills.
- **Small radii, hard edges.** `2px`–`8px`, with pills reserved for chips and status.
- **System fonts, tight micro-labels.** No web font. Uppercase is a metadata voice, not a headline voice.

**Growing it:** change values in `.ds4a/project.md` for this project only, or run `/ds4a tone new <name>` to fork the look.

**Principles:** clarity over decoration, hierarchy over noise, rhythm over randomness. Every value exists for a reason. Every rule prevents a category of mistakes.

**Philosophy:** The system is opinionated so the output doesn't need to be. Follow the rules and the result is consistent, professional, and accessible. Break the rules and the output degrades visibly.

## Colors

### Two prints

| Token | Light | Dark | Role |
|---|---|---|---|
| `background` | `#FFFFFF` | `#0A0A0A` | Canvas. |
| `foreground` | `#0A0A0A` | `#F5F5F5` | Primary text and ink. |
| `secondary` | `#525252` | `#A3A3A3` | Mid gray. |
| `muted` | `#F4F4F4` | `#171717` | Hover, selected, inset panels. |
| `border` | `#DEDEDE` | `#2E2E2E` | Hairline separation. |
| `border-strong` | `#8A8A8A` | `#5C5C5C` | Control boundaries. |
| `muted-foreground` | `#595959` | `#A3A3A3` | Secondary text, placeholders. |
| `primary` | `#0A0A0A` | `#F5F5F5` | Action color. Ink in light, paper in dark. |
| `primary-foreground` | `#FFFFFF` | `#0A0A0A` | Text on primary. |
| `destructive` | `#A31515` | `#FF7A7A` | The only chroma. Errors only. |

### Rules

- **Both modes define every token.** A component reads `var(--color-background)`, never a mode-specific name and never a raw hex. If a value must change between modes, it changes in the token, not in the component.
- **`primary` is ink, not a brand hue.** In light it is near-black, in dark near-white. Buttons, active filters, and focus rings use it. There is no separate accent color.
- **`border` separates; `border-strong` identifies controls.** Use the hairline for dividers and tile edges; use `border-strong` for input, select, and button boundaries so they meet the 3:1 non-text contrast requirement in both modes.
- **Selection tints are derived, never tinted.** Use `color-mix(in srgb, var(--color-foreground) 6%, transparent)` for selected and hover fills. A hardcoded gray breaks in the other print.
- **Contrast, measured:** light `foreground` 19.8:1, `muted-foreground` 7.0:1, `destructive` 7.9:1; dark 18.2:1, 7.9:1, 7.8:1. White text on light `destructive` is 7.9:1; dark text on dark `destructive` is 7.8:1.

### Switching modes

```css
:root {
  color-scheme: light;
  --color-background: #FFFFFF;
  /* …light values… */
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --color-background: #0A0A0A;
  /* …dark values… */
}
```

- **One resolved attribute, not two CSS blocks.** A short script in `<head>`, before the stylesheet, resolves the stored choice (`auto` / `light` / `dark`) plus `prefers-color-scheme` into `data-theme` on `<html>`. CSS then needs one dark block, and the first paint is correct — no flash of the wrong print.
- **`color-scheme` follows the print.** It makes native controls, scrollbars, and form widgets match instead of staying light on ink.
- **`auto` is the default.** The OS decides until the person chooses. The choice persists; `auto` keeps following the OS.
- **JS off falls back to light.** Acceptable here: the product cannot stream without JS. Do not duplicate the dark block inside a media query just for that case.
- **No third print.** Do not add a "dim" or "sepia" mode. Two is the contract.

### Token roles

| Token | Value | Role |
|---|---|---|
| `background` | `#FFFFFF` | Main canvas. |
| `foreground` | `#0A0A0A` | Primary text. |
| `secondary` | `#525252` | Secondary gray. Mid-tone for subtle elements. |
| `muted` | `#F4F4F4` | Subtle background. Sections, cards, hover states. |
| `border` | `#DEDEDE` | Separating content only. Never decorative. |
| `muted-foreground` | `#595959` | Secondary text, placeholders. Must pass AA. |
| `primary` | `#0A0A0A` | The action color. CTAs and active states only. |
| `primary-foreground` | `#FFFFFF` | Text on primary. Must pass AA on `primary`. |
| `destructive` | `#A31515` | Errors and destructive actions only. |
| `border-strong` | `#8A8A8A` | Control boundaries. 3.4:1 on background. |

### Rules

- **`primary` is for CTAs and active states only.** Not for decoration. Not for large surfaces. Not for borders. If it's not the single most important action on the screen, it's not primary.
- **`destructive` is for errors and destructive actions only.** Delete, remove, error messages, validation errors. Never for emphasis. Never for general styling.
- **`background` is the canvas.** Don't override it per component with a raw value.
- **`border` is for separating content, not decoration.** If a border doesn't separate two distinct content areas, it doesn't exist. Don't add borders for visual interest.
- **`muted` is for subtle backgrounds.** Sections that need to feel slightly different from the canvas. Card hover states. Selected item backgrounds. Not for text.
- **`muted-foreground` is for secondary text and placeholders.** Must pass WCAG AA contrast (4.5:1) against `background`. `ds4a resolve` checks this and warns on failure.
- **Semantic naming over appearance.** Use `color.primary`, not `color.blue`. The name encodes intent. An AI agent reading `color.primary` knows this is the action color. Reading `color.blue` it has to guess.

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

## Typography

### Micro-labels and numerals

- **One system stack** for titles, labels, and paragraphs: `ui-sans-serif, -apple-system, "SF Pro Text", Inter, system-ui, sans-serif`. No web font.
- **Uppercase is metadata, tracked at the text layer.** Region names, counts, timestamps, and status words may be uppercased at `label-xs` with `letter-spacing: 0.06em–0.14em`. This is the one positive tracking in the system, applied to a transformed string — never baked into a type token, whose values stay negative or zero. Never uppercase a paragraph, a button label, or a title.
- **Tabular numerals for anything that moves.** Counts, page numbers, clocks, and refresh ages use `font-variant-numeric: tabular-nums` so digits do not jitter.
- **11px is the floor.** Chrome runs at 12–13px. Labels below 11px are unreadable at arm's length; use weight and tracking for hierarchy instead of shrinking.

### Three categories, clear jobs

| Category | Font | Weight | Sizes | Job |
|---|---|---|---|---|
| **Title** | `ui-sans-serif, -apple-system, "SF Pro Text", Inter, system-ui, sans-serif` | 600 | 48px→18px (H1→H6) | Page titles, section headers, card titles. One H1 per page. |
| **Label** | `ui-sans-serif, -apple-system, "SF Pro Text", Inter, system-ui, sans-serif` | 500 | 20px→12px (XL→XS) | Button text, field labels, badges, metadata. Concise, scannable. |
| **Paragraph** | `ui-sans-serif, -apple-system, "SF Pro Text", Inter, system-ui, sans-serif` | 400 | 20px→12px (XL→XS) | Body text, descriptions, helper text. Readable, neutral. |

### Rules

- **Each category uses the font family assigned to it above.** Don't introduce other fonts.
- **`H1` appears once per page.** No exceptions. If you need a second large heading, use H2.
- **Labels are not content.** Label tokens are for button text, field labels, badges, metadata — short scannable text. Never use label tokens for paragraphs or body content.
- **Paragraphs are not labels.** Paragraph tokens are for body text, descriptions, and helper text. Never use paragraph tokens for button text or badges.
- **Weights come from the tokens.** Don't introduce weights outside the scale.
- **Letter spacing is negative or zero, never positive.** Large headings tighten; small text (12px class) has no tracking. Don't override — the values are calibrated per size.
- **Line height tightens for titles, relaxes for paragraphs.** Don't mix.

### Size scale

| Token | Size | Line height | Tracking | Use for |
|---|---|---|---|---|
| `title-h1` | 48px | 1.1 | -0.02em | Page title. Once per page. |
| `title-h2` | 40px | 1.15 | -0.02em | Section title. |
| `title-h3` | 32px | 1.2 | -0.01em | Card title, subsection header. |
| `title-h4` | 24px | 1.3 | -0.01em | Subsection header. |
| `title-h5` | 20px | 1.4 | 0 | Small heading. |
| `title-h6` | 18px | 1.4 | 0 | Minor heading. |
| `label-xl` | 20px | 1.4 | -0.01em | Large labels, XL button text. |
| `label-lg` | 18px | 1.4 | -0.005em | Large labels. |
| `label-md` | 16px | 1.5 | 0 | Default labels, button text, field labels. |
| `label-sm` | 14px | 1.43 | 0 | Small labels, field labels. |
| `label-xs` | 12px | 1.33 | 0 | Metadata, badges. |
| `paragraph-xl` | 20px | 1.5 | -0.01em | Large body text. |
| `paragraph-lg` | 18px | 1.55 | -0.005em | Large paragraphs. |
| `paragraph-md` | 16px | 1.5 | 0 | Default body text. |
| `paragraph-sm` | 14px | 1.43 | 0 | Secondary body text, descriptions. |
| `paragraph-xs` | 12px | 1.33 | 0 | Fine print. |

## Layout

The wall is a viewport, not a page.

- **Full-bleed, no max-width.** `html, body { height: 100% }`; `main` scrolls; the header is sticky. The dashboard `1200px` content cap does not apply.
- **The grid is the layout.** `repeat(cols, minmax(0, 1fr))` with `grid-auto-rows: minmax(0, 1fr)`. Columns are `ceil(sqrt(tiles))` from the 2×2…6×6 picker.
- **Gaps come from the scale.** Grid gap `spacing.sm` (8px), outer padding `spacing.md` (12px), header padding `spacing.md spacing.lg` (12px 16px). Never 5, 7, 10, or 14px.
- **Every tile is equal.** No hero tile, no featured tile. Solo mode is the only size change: one tile fills the grid.
- **The header wraps; it never scrolls sideways as a whole.** Region chips get their own row and scroll horizontally inside it.
- **Minimum tile height is 90px.** Below 700px viewport the gap drops to `spacing.xs` (4px) and search narrows; the grid still fills the viewport.

## Elevation & Depth

### Shadow tokens

| Token | Value | Use for |
|---|---|---|
| `subtle` | `0 1px 2px rgba(10,10,10,0.06)` | Cards, default elevation on paper. |
| `elevated` | `0 4px 12px rgba(10,10,10,0.12)` | Popovers, dropdowns, modals on paper. |

### Shadow tokens — dark

| Token | Value | Use for |
|---|---|---|
| `subtle` | `0 1px 2px rgba(0,0,0,0.50)` | Cards on ink. Barely visible by design. |
| `elevated` | `0 8px 24px rgba(0,0,0,0.60)` | Overlays on ink, paired with a stronger backdrop. |

### Rules

- **On ink, a shadow is not enough.** A floating surface also gets `border-strong` or a `rgba(0,0,0,0.55)` backdrop. Never fake elevation with a lighter gray fill.
- **A surface gets a border or a shadow, not both** — except an overlay on ink, where the edge is the only signal that survives.

### Motion tokens

| Token | Value | Use for |
|---|---|---|
| `duration.fast` | 120ms | Button press, toggle, hover feedback |
| `duration.smooth` | 200ms | Page transitions, overlays, panel swaps |
| `ease.out` | `cubic-bezier(0.16, 1, 0.3, 1)` | Default. Decelerating. |
| `ease.in-out` | `cubic-bezier(0.65, 0, 0.35, 1)` | Symmetric transitions. |

### Rules

- **Shadows are for elevation only. Never for decoration.** A shadow means "this element is above the content beneath it." If the element isn't elevated, it doesn't have a shadow.
- **If a shadow looks heavy, reduce opacity — don't remove the shadow entirely** (the elevation signal is still needed).
- **`subtle` is the default.** Cards, static elevated surfaces. The shadow should be barely perceptible — it separates the card from the background without drawing attention.
- **`elevated` is for interactive elevation.** Popovers, dropdowns, modals, tooltips. Elements that appear above the page content. The shadow is more visible but still restrained.
- **Don't combine shadows with borders for the same element.** A card has border OR shadow, not both. Border separates content; shadow indicates elevation. Choose the signal that matches the intent.

### Motion rules

- **`ease.out` is the default.** Use `ease.in-out` only for symmetric transitions (open/close, expand/collapse).
- **`duration.fast` for feedback.** User interacts → element responds immediately. Button press, toggle, hover.
- **`duration.smooth` for transitions.** Content appears or disappears. Modal open, dropdown, page transition.
- **Don't animate layout properties** (width, height, padding). Animate transform and opacity only. Layout animation causes reflow and jank.

## Shapes

### Radius approach

Small and consistent: `xs` (2px) for inline marks, `sm` (4px) for badges and small controls, `md` (6px) for buttons, inputs, tiles, and cards, `lg` (8px) for overlays. `rounded.full` is for chips and status pills only. One-pixel rules; a heavier line means focus or active state, not decoration.

### Radius scale

| Token | Value | Use for |
|---|---|---|
| `xs` | 2px | Badges, small inline elements |
| `sm` | 4px | Inputs, small controls |
| `md` | 6px | Cards, buttons |
| `lg` | 8px | Modals, large surfaces |
| `full` | 9999px | Pills, avatars — only if the tone gives it a non-zero value |

### Rules

- **Radius comes from the scale.** Don't invent values. Don't mix scale steps on the same kind of element.
- **`border-radius: 50%` is reserved for radio indicators** unless `rounded.full` is non-zero in the tone.
- **If a framework provides default rounded corners, override them** with the scale values above. Tailwind defaults to `rounded-md` (6px) — map it to the scale explicitly.

## Components

### Button

**3 variants: `primary`, `secondary`, `ghost`.**

| Variant | Background | Text | Use for |
|---|---|---|---|
| `primary` | `color.primary` | `color.primary-foreground` | Main action. One per section. |
| `secondary` | `color.muted` | `color.foreground` | Secondary actions. Alternative to primary. |
| `ghost` | transparent | `color.foreground` | Tertiary actions. Border appears on hover. |

**3 sizes: `sm`, `md`, `lg`. Default `md`.**

| Size | Padding | Font size |
|---|---|---|
| `sm` | 8px 12px | 14px (label-sm) |
| `md` | 10px 16px | 16px (label-md) |
| `lg` | 12px 24px | 24px (label-xl) |

- Button text uses `label` typography tokens (weight 500).
- Radius: `6px`.
- Gap between icon and text: `sm` (8px).
- `primary` = solid `color.primary` background. Used for main action, **one per section**.
- `secondary` = muted background with foreground text. Hover darkens to border color.
- `ghost` = transparent, border appears on hover. For low-priority actions.
- Disabled: `opacity: 0.5`, `cursor: not-allowed`, `pointer-events: none`. All variants.
- Focus: `ds-focus-visible` class — `outline: 2px solid color.primary`, `outline-offset: 2px`.
- Transitions: `ds-transition` class — `duration.fast` `ease.out` on background-color, border-color, filter.

### Input

**3 sizes: `sm`, `md`, `lg`. Default `md`.**
**2 variants: `default`, `error`.**

| Size | Padding | Font size |
|---|---|---|
| `sm` | 8px 12px | 14px (paragraph-sm) |
| `md` | 12px 16px | 16px (paragraph-md) |
| `lg` | 16px 24px | 24px (paragraph-xl) |

- Input text uses `paragraph` typography tokens (weight 400).
- Border: `1px solid var(--color-border-strong)`. Radius: `6px`.
- Placeholder uses `color.muted-foreground` (`#595959`). Must pass WCAG AA.
- Error variant: border + focus ring use `color.destructive`.
- Disabled: `opacity: 0.5`, `cursor: not-allowed`.
- Width: 100% of parent. Control width via parent container.
- Focus: `ds-focus-visible` — `outline: 2px solid color.primary`, `outline-offset: 2px`.

### Card

**3 variants: `default`, `elevated`, `flush`.**

| Variant | Shadow | Padding | Use for |
|---|---|---|---|
| `default` | `shadow.subtle` | 24px (xl) | Standard content card. |
| `elevated` | `shadow.elevated` | 24px (xl) | Popovers, floating content. |
| `flush` | `shadow.subtle` | 0 | Media cards, content manages own spacing. |

- Background: `color.background`.
- Border: `1px solid var(--color-border)`. Always present — separates card from background.
- Radius: `6px`.
- **No hover state.** Cards are surfaces, not interactive. If you need interaction, wrap with a button or add a clickable child.

### Badge

**3 variants: `default`, `primary`, `destructive`.**

| Variant | Background | Text | Border | Use for |
|---|---|---|---|---|
| `default` | `color.muted` | `color.foreground` | `1px solid color.border` | Neutral labels, status. |
| `primary` | `color.primary` | `color.primary-foreground` | none | Active/positive states. |
| `destructive` | `color.destructive` | `color.primary-foreground` | none | Errors/critical. |

- Font: `label-xs` (12px, weight 500).
- Padding: `4px 10px`. Gap: `4px`.
- Radius: `9999px`.
- **Inline-flex. Never block-level.** Badges sit inline with text or labels.
- `white-space: nowrap`. Badge content never wraps.

### Select

Accessible dropdown with keyboard navigation.

| Part | Element | Purpose |
|---|---|---|
| `Select.Trigger` | `<button>` | Opens popup. Styled like Input. Paragraph-md typography. |
| `Select.Value` | `<span>` | Shows selected value or placeholder. |
| `Select.Icon` | chevron SVG | Rotates 180deg when open. `duration.fast` transition. |
| `Select.Popup` | `<div>` | Popup container. `shadow.elevated`, radius `6px`, max-height 280px. |
| `Select.Item` | `<div>` | Individual option. Highlighted → `color.muted` background. Selected → Medium weight + `color.primary` dot indicator. |

- Trigger: same styling as Input — `1px solid var(--color-border-strong)`, radius `6px`, `paragraph-md` typography.
- Popup padding: `xs` (4px). Item gap: 2px.
- Selected item indicator: 6px dot (`color.primary`).
- Disabled item: `opacity: 0.5`, `cursor: not-allowed`, `pointer-events: none`.

## Do's and Don'ts

### Color

- ✅ **Do** use `primary` only for the single most important action on a screen.
- ✅ **Do** use `destructive` only for errors and destructive actions.
- ✅ **Do** use `muted-foreground` for placeholder text — it must pass AA.
- ✅ **Do** use `border` only to separate distinct content areas.
- ❌ **Don't** override `background` with a raw value.
- ❌ **Don't** use `primary` for decoration, borders, or large surface fills.
- ❌ **Don't** use `destructive` for emphasis or general styling.
- ❌ **Don't** use `border` color for placeholder text — use `muted-foreground`.

### Typography

- ✅ **Do** use label tokens for button text, field labels, and badges.
- ✅ **Do** use paragraph tokens for body text, descriptions, and helper text.
- ❌ **Don't** use more than one H1 per page. No exceptions.
- ❌ **Don't** use label tokens for body content or paragraph tokens for labels.

### Spacing

- ✅ **Do** use the spacing scale for every spacing decision.
- ✅ **Do** maintain minimum `xl` (24px) between sections.
- ✅ **Do** use Flexbox/Grid `gap` property over margins.
- ❌ **Don't** invent spacing values outside the 4px scale.
- ❌ **Don't** use values like 5px, 7px, 10px, 13px — they break the rhythm.

### Radius

- ✅ **Do** take every radius from the `rounded` scale.
- ❌ **Don't** invent radius values or mix scale steps on the same kind of element.
- ❌ **Don't** use `border-radius: 50%` except for radio indicators (unless `rounded.full` is non-zero).

### Shadows

- ✅ **Do** use `shadow.subtle` for cards and default elevation.
- ✅ **Do** use `shadow.elevated` for popovers, dropdowns, and modals.
- ✅ **Do** reduce opacity if a shadow looks heavy — don't remove it entirely.
- ❌ **Don't** use shadows for decoration.
- ❌ **Don't** combine border + shadow on the same element for the same purpose.

### Accessibility

- ✅ **Do** ensure all text passes WCAG AA (4.5:1 minimum).
- ✅ **Do** use `muted-foreground` for placeholder text — it's the AA-checked secondary text color.
- ✅ **Do** use `opacity: 0.5` + `cursor: not-allowed` + `pointer-events: none` for disabled states.
- ✅ **Do** provide visible focus rings (`ds-focus-visible` — `outline: 2px solid color.primary`).
- ✅ **Do** use semantic HTML (`<label>`, `<fieldset>`, `<legend>`, `aria-live` for errors).
- ❌ **Don't** change text color for disabled states — use opacity only.
- ❌ **Don't** eyeball contrast — use a contrast calculator.
- ❌ **Don't** remove focus outlines without providing an alternative.

### Components

- ✅ **Do** limit one `primary` button per section.
- ✅ **Do** use `secondary` for alternative actions, `ghost` for tertiary.
- ✅ **Do** keep cards non-interactive — wrap with button if click is needed.
- ✅ **Do** use `inline-flex` for badges — never block-level.
- ❌ **Don't** add hover states to cards — they're surfaces, not interactive.
- ❌ **Don't** use badge `primary` variant for anything except active/positive states.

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

## Pre-flight Checklist

Before generating any UI, verify:

- [ ] **One primary action per screen?** Only one element uses `color.primary` as background.
- [ ] **Spacing follows 4px grid?** No invented values. All spacing from `xs` to `4xl` scale.
- [ ] **Semantic tokens used, not raw values?** No `#0A0A0A` in markup — use `color.primary` or `var(--color-primary)`.
- [ ] **WCAG AA checked?** All text passes 4.5:1 contrast. Placeholder text uses `muted-foreground`.
- [ ] **H1 appears once?** Page has exactly one `title-h1`. Additional headings use H2+.
- [ ] **Radius values from scale?** No invented radius.
- [ ] **Shadows for elevation only?** No decorative shadows.
- [ ] **Typography categories respected?** Titles, labels and paragraphs each use their own assigned font. No mixing.
- [ ] **Disabled states use opacity?** No color changes for disabled — `opacity: 0.5` only.
- [ ] **Border for separation, not decoration?** Every border separates distinct content areas.
