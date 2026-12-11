---
version: 1
name: terminal
description: >-
  Black terminal. Off-white mono on pure black first, a paper print second, one red
  for failures and nothing else in chroma. Zero radius, 1px rules, dashed lines for
  absence, corner ticks for frames, bracketed status words. Simple, not a costume.
colors:
  background: "#FFFFFF"            # Paper print canvas.
  foreground: "#000000"            # Paper ink. 21:1 on background.
  secondary: "#5C5C5C"             # Mid gray. Subtle elements. 6.7:1 on background.
  muted: "#F2F2F2"                 # Inset panels, hover, selected.
  border: "#D4D4D4"                # Hairline rule. Separation only, never a control edge.
  border-strong: "#767676"         # Control edge. 4.5:1 on background, 4.1:1 on muted.
  muted-foreground: "#4D4D4D"      # Secondary text, placeholders. 8.5:1 on background, 7.5:1 on muted.
  primary: "#000000"               # The action color is ink. No accent hue.
  primary-foreground: "#FFFFFF"    # 21:1 on primary.
  destructive: "#A31515"           # The only chroma. Failures only. 7.9:1 with white.
  dark:
    background: "#000000"          # The primary print. Pure black.
    foreground: "#E8E8E8"          # Off-white, not #FFF, to stop halation. 17.1:1.
    secondary: "#9A9A9A"           # 7.5:1 on background.
    muted: "#0F0F0F"               # Barely lifted. Inset panels, hover.
    border: "#262626"              # Hairline rule on black.
    border-strong: "#6B6B6B"       # Control edge. 3.9:1 on background, 3.6:1 on muted.
    muted-foreground: "#A0A0A0"    # 8.0:1 on background, 7.3:1 on muted.
    primary: "#E8E8E8"             # Action color is off-white on black.
    primary-foreground: "#000000"  # 17.1:1.
    destructive: "#FF6B6B"         # Red on black. 7.6:1, and 7.6:1 with black text.
typography:
  # ── Titles (600) ──
  title-h1:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 40px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: 0
  title-h2:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 32px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: 0
  title-h3:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: 0
  title-h4:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0
  title-h5:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  title-h6:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: 0
  # ── Labels (500) ──
  label-xl:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  label-lg:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  label-md:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 1.45
    letterSpacing: 0
  label-sm:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0
  label-xs:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.33
    letterSpacing: 0
  # ── Paragraphs (400) ──
  paragraph-xl:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  paragraph-lg:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
  paragraph-md:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
  paragraph-sm:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  paragraph-xs:
    fontFamily: "ui-monospace, \"SF Mono\", \"JetBrains Mono\", Menlo, Consolas, monospace"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0
rounded:
  xs: 0px     # Every corner is square.
  sm: 0px
  md: 0px
  lg: 0px
  full: 0px   # No pills, no round dots. Status is a word in brackets.
spacing:
  xs: 4px     # Tight gaps, badge padding
  sm: 8px     # Button gap, field gap, grid gap
  md: 12px    # Input padding, outer padding
  lg: 16px    # Header padding, card gap
  xl: 24px    # Card padding, form gap
  2xl: 32px   # Section spacing
  3xl: 48px   # Page-level spacing
  4xl: 64px   # Major page divisions
components:
  button:
    radius: 0px
    padding-sm: "4px 10px"
    padding-md: "8px 14px"
    padding-lg: "12px 20px"
    font-size-sm: 12px
    font-size-md: 14px
    font-size-lg: 16px
    font-weight: 500
    gap: 8px
    variants: [primary, secondary, ghost]
  input:
    radius: 0px
    padding-sm: "4px 10px"
    padding-md: "8px 12px"
    padding-lg: "12px 16px"
    font-size-sm: 12px
    font-size-md: 14px
    font-size-lg: 16px
    font-weight: 400
    border: "1px solid var(--color-border-strong)"
    variants: [default, error]
  card:
    radius: 0px
    padding: 16px
    border: "1px solid var(--color-border)"
    variants: [default, elevated, flush]
  badge:
    radius: 0px
    padding: "2px 6px"
    font-size: 12px
    font-weight: 500
    gap: 4px
    variants: [default, primary, destructive]
  field:
    label-font-size: 12px
    label-font-weight: 500
    description-font-size: 12px
    description-color: muted-foreground
    error-font-size: 12px
    error-color: destructive
    gap: 8px
  fieldset:
    legend-font-size: 14px
    legend-font-weight: 500
    gap: 12px
  form:
    gap: 24px
  select:
    radius: 0px
    padding: "8px 12px"
    font-size: 14px
    font-weight: 400
    popup-radius: 0px
    popup-padding: 0
    popup-max-height: 280px
    icon-rotation: 180deg
  radio-group:
    gap: 8px
    radio-card-padding: 12px
    radio-card-gap: 12px
    radio-card-padding-mobile: 12px
    checked-background: "color-mix(in srgb, var(--color-foreground) 8%, transparent)"
  modal:
    radius: 0px
    padding: 16px
    width-sm: 320px
    width-md: 480px
    width-lg: 640px
    backdrop: "rgba(0, 0, 0, 0.8)"
    shadow: elevated
    header-gap: 8px
    footer-gap: 16px
    variants: [sm, md, lg]
  tabs:
    radius: 0px
    trigger-padding: "6px 12px"
    trigger-font-size: 13px
    trigger-font-weight: 500
    indicator-height: 1px
    indicator-color: primary
    list-border: "1px solid var(--color-border)"
    variants: [underline]
  table:
    radius: 0px
    row-padding: "8px 12px"
    header-font-size: 12px
    header-font-weight: 500
    header-color: muted-foreground
    cell-font-size: 13px
    cell-font-weight: 400
    row-border: "1px dashed var(--color-border)"
    hover-background: muted
    selected-background: "color-mix(in srgb, var(--color-foreground) 8%, transparent)"
    variants: [default]
  sidebar:
    radius: 0px
    width: 240px
    item-padding: "8px 12px"
    item-font-size: 13px
    item-font-weight: 500
    item-gap: 8px
    section-header-padding: "8px 12px"
    section-header-font-size: 12px
    active-indicator: "1px solid var(--color-primary)"
    container-border: "1px solid var(--color-border)"
    variants: [default]
exclude_components: [Field, Fieldset, Form, RadioGroup, Table, Modal, Tabs, Sidebar]
---

<!--
Generated by ds4a resolve — do not edit by hand. Edit .ds4a/project.md or the tone, then run /ds4a resolve.
Layers: core v1 + tone terminal v1 + project overlay
Project type: dashboard
Output: 912 lines (95% of the full resolved library)
-->

## Overview

A black terminal. Off-white mono on pure black, printed a second time on paper.

**Structure is the style.** No accent hue, no tinted surfaces, no glow. Hierarchy comes from weight, case, 1px rules, and the space between them.

- **Black first.** The dark print is the primary one: `#000000` with `#E8E8E8` text. The paper print exists and follows the same rules; it is not the default.
- **Chroma is a signal, not a style.** Red is the only color, and only for real failures. Live, active, and selected are ink, never green. No phosphor, no matrix palette.
- **Borders are the whole look.** 1px solid hairlines frame, 1px solid `border-strong` marks controls, 1px dashed marks absence, and corner ticks mark a frame without drawing all of it.
- **Square.** Radius is `0` everywhere. Chips, badges, buttons, inputs, tiles, overlays.
- **One mono family.** Everything is set in the system mono stack. No web font, no sans fallback for body text.
- **Simple, not a costume.** No scanlines, no CRT curvature, no glow, no fake typing, no rain. One idiom per element at most.

**Growing it:** change values in `.ds4a/project.md` for this project only, or run `/ds4a tone new <name>` to fork the look.

**Principles:** clarity over decoration, hierarchy over noise, rhythm over randomness. Every value exists for a reason. Every rule prevents a category of mistakes.

**Philosophy:** The system is opinionated so the output doesn't need to be. Follow the rules and the result is consistent, professional, and accessible. Break the rules and the output degrades visibly.

## Colors

### Two prints

| Token | Paper | Black | Role |
|---|---|---|---|
| `background` | `#FFFFFF` | `#000000` | Canvas. |
| `foreground` | `#000000` | `#E8E8E8` | Primary text and ink. |
| `secondary` | `#5C5C5C` | `#9A9A9A` | Mid gray. |
| `muted` | `#F2F2F2` | `#0F0F0F` | Inset panels, hover, selected. |
| `border` | `#D4D4D4` | `#262626` | Hairline rule. |
| `border-strong` | `#767676` | `#6B6B6B` | Control edge. |
| `muted-foreground` | `#4D4D4D` | `#A0A0A0` | Secondary text, placeholders. |
| `primary` | `#000000` | `#E8E8E8` | Action color. Ink on paper, off-white on black. |
| `primary-foreground` | `#FFFFFF` | `#000000` | Text on primary. |
| `destructive` | `#A31515` | `#FF6B6B` | The only chroma. Failures only. |

### Rules

- **Both prints define every token.** A component reads `var(--color-background)`, never a print-specific name or a raw hex.
- **Off-white, not white, on black.** `#E8E8E8` keeps mono strokes from blooming on a pure black canvas. Never set `#FFFFFF` text on `#000000`.
- **`primary` is ink.** Buttons, active filters, the selected chip, and focus rings use it. There is no accent.
- **`border` separates; `border-strong` identifies controls.** Hairlines on tiles and dividers; `border-strong` on buttons, inputs, selects, and chips so they clear 3:1 in both prints.
- **Selection is inversion or a derived tint.** Selected = `primary` fill with `primary-foreground` text. Hover = `color-mix(in srgb, var(--color-foreground) 8%, transparent)`. Never a hardcoded gray.
- **Contrast, measured:** black print `foreground` 17.1:1, `muted-foreground` 8.0:1 (7.3:1 on `muted`), `border-strong` 3.9:1, `destructive` 7.6:1. Paper print 21:1, 8.5:1 (7.5:1 on `muted`), 4.5:1, 7.9:1.

### Switching prints

```css
:root {
  color-scheme: light;
  --color-background: #FFFFFF;
  /* …paper values… */
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --color-background: #000000;
  /* …black values… */
}
```

- **One resolved attribute.** A short script in `<head>`, before the stylesheet, resolves the stored choice plus `prefers-color-scheme` into `data-theme` on `<html>`. No flash of the wrong print.
- **Black is the default.** With no stored choice the print is `dark`. `auto` (follow the OS) and `light` are choices the person makes.
- **`color-scheme` follows the print** so native controls and scrollbars match.
- **No third print.** No green, amber, or "dim" mode.

### Token roles

| Token | Value | Role |
|---|---|---|
| `background` | `#FFFFFF` | Main canvas. |
| `foreground` | `#000000` | Primary text. |
| `secondary` | `#5C5C5C` | Secondary gray. Mid-tone for subtle elements. |
| `muted` | `#F2F2F2` | Subtle background. Sections, cards, hover states. |
| `border` | `#D4D4D4` | Separating content only. Never decorative. |
| `muted-foreground` | `#4D4D4D` | Secondary text, placeholders. Must pass AA. |
| `primary` | `#000000` | The action color. CTAs and active states only. |
| `primary-foreground` | `#FFFFFF` | Text on primary. Must pass AA on `primary`. |
| `destructive` | `#A31515` | Errors and destructive actions only. |
| `border-strong` | `#767676` | Control edge. 4.5:1 on background, 4.1:1 on muted. |

### Rules

- **`primary` is for CTAs and active states only.** Not for decoration. Not for large surfaces. Not for borders. If it's not the single most important action on the screen, it's not primary.
- **`destructive` is for errors and destructive actions only.** Delete, remove, error messages, validation errors. Never for emphasis. Never for general styling.
- **`background` is the canvas.** Don't override it per component with a raw value.
- **`border` is for separating content, not decoration.** If a border doesn't separate two distinct content areas, it doesn't exist. Don't add borders for visual interest.
- **`muted` is for subtle backgrounds.** Sections that need to feel slightly different from the canvas. Card hover states. Selected item backgrounds. Not for text.
- **`muted-foreground` is for secondary text and placeholders.** Must pass WCAG AA contrast (4.5:1) against `background`. `ds4a resolve` checks this and warns on failure.
- **Semantic naming over appearance.** Use `color.primary`, not `color.blue`. The name encodes intent. An AI agent reading `color.primary` knows this is the action color. Reading `color.blue` it has to guess.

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

## Typography

### One mono family

- **The stack:** `ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace`, for titles, labels, and paragraphs alike. Every glyph has the same width, so counts, timestamps, and columns line up without extra work.
- **Tracking is zero in the tokens.** Mono is already wide; negative tracking crowds it.
- **Uppercase is metadata, tracked at the text layer.** Status words, region names, counts, and section labels may be uppercased at `label-xs` with `letter-spacing: 0.08em–0.12em`. Never uppercase a paragraph or a title.
- **Tabular numerals anyway.** Set `font-variant-numeric: tabular-nums` on anything that changes, for fonts in the stack that are not strictly monospaced in every weight.
- **11px is the floor.** Chrome runs at 12–13px. Use weight, case, and brackets for hierarchy, not smaller text.
- **Sizes are smaller than a sans scale.** Mono reads larger at the same size; the title scale tops out at 40px.

### Terminal idioms

Use at most one per element. They are text, not decoration.

- **Bracketed status words:** `[LIVE]`, `[OFFLINE]`, `[ERR]`, `[LOADING]`. The brackets are part of the label, in the same color as the word.
- **Prompt prefix:** the product title may start with `> ` in `muted-foreground`, e.g. `> pelindung`.
- **Block cursor:** an optional `▌` after the title or a busy label, blinking with `steps(1)` at 1s, only inside `@media (prefers-reduced-motion: no-preference)`. Static otherwise.
- **Separators as characters:** `·` or `/` between inline metadata, `—` for empty values. No pipes as decoration.

### Three categories, clear jobs

| Category | Font | Weight | Sizes | Job |
|---|---|---|---|---|
| **Title** | `ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace` | 600 | 40px→16px (H1→H6) | Page titles, section headers, card titles. One H1 per page. |
| **Label** | `ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace` | 500 | 18px→12px (XL→XS) | Button text, field labels, badges, metadata. Concise, scannable. |
| **Paragraph** | `ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace` | 400 | 18px→12px (XL→XS) | Body text, descriptions, helper text. Readable, neutral. |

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
| `title-h1` | 40px | 1.15 | 0 | Page title. Once per page. |
| `title-h2` | 32px | 1.2 | 0 | Section title. |
| `title-h3` | 28px | 1.25 | 0 | Card title, subsection header. |
| `title-h4` | 22px | 1.3 | 0 | Subsection header. |
| `title-h5` | 18px | 1.4 | 0 | Small heading. |
| `title-h6` | 16px | 1.4 | 0 | Minor heading. |
| `label-xl` | 18px | 1.4 | 0 | Large labels, XL button text. |
| `label-lg` | 16px | 1.4 | 0 | Large labels. |
| `label-md` | 14px | 1.45 | 0 | Default labels, button text, field labels. |
| `label-sm` | 13px | 1.4 | 0 | Small labels, field labels. |
| `label-xs` | 12px | 1.33 | 0 | Metadata, badges. |
| `paragraph-xl` | 18px | 1.55 | 0 | Large body text. |
| `paragraph-lg` | 16px | 1.6 | 0 | Large paragraphs. |
| `paragraph-md` | 14px | 1.6 | 0 | Default body text. |
| `paragraph-sm` | 13px | 1.55 | 0 | Secondary body text, descriptions. |
| `paragraph-xs` | 12px | 1.5 | 0 | Fine print. |

## Layout

### Spacing system

4px base unit. Everything follows the scale. No invented values.

| Token | Value | Typical use |
|---|---|---|
| `xs` | 4px | Tight gaps, badge padding, icon gaps |
| `sm` | 8px | Button gap, field gap, radio gap, small button padding |
| `md` | 12px | Input padding, fieldset gap, small button padding |
| `lg` | 16px | Input padding, card gap, radio-card padding |
| `xl` | 24px | Card padding, form gap, **minimum section gap** |
| `2xl` | 32px | Section spacing |
| `3xl` | 48px | Page-level spacing |
| `4xl` | 64px | Hero spacing, major page divisions |

### Rules

- **4px base unit.** Every spacing value is a multiple of 4. Don't use 5px, 7px, 10px, 13px. Stick to the scale.
- **Minimum space between sections: `xl` (24px).** Never less. If sections feel cramped, increase to `2xl` (32px) or `3xl` (48px).
- **Don't invent values.** Use the scale. If a value isn't in the scale, you don't need it. The scale covers `xs` to `4xl` — that's enough for any layout.
- **Cards use `xl` padding by default.** Flush variant uses 0 — content manages its own spacing.
- **Forms use `xl` gap between fields.** Fields use `sm` gap between label, control, and messages.
- **Use gaps, not margins.** Flexbox/grid `gap` property. Avoid margin collapse issues. Consistent spacing flow.

### Grid

- Use CSS Grid or Flexbox. No custom grid framework needed.
- Content max-width: 1200px for dashboards and other app screens.
- Sidebar: `240px` fixed (dashboards). Content area fills remaining.
- Card grid: `repeat(auto-fill, minmax(320px, 1fr))` for responsive card layouts.

### Project notes

The wall is a viewport, not a page.

- **Full-bleed, no max-width.** `html, body { height: 100% }`; `main` scrolls; the header is sticky. The dashboard `1200px` content cap does not apply.
- **The grid is the layout.** `repeat(cols, minmax(0, 1fr))` with `grid-auto-rows: minmax(0, 1fr)`. Columns are `ceil(sqrt(tiles))` from the 2×2…6×6 picker.
- **Gaps come from the scale.** Grid gap `spacing.sm` (8px), outer padding `spacing.md` (12px), header padding `spacing.md spacing.lg` (12px 16px). Never 5, 7, 10, or 14px.
- **Every tile is equal.** No hero tile, no featured tile. Solo mode is the only size change: one tile fills the grid, framed in `primary`.
- **The header wraps; it never scrolls sideways as a whole.** Corridor and region chips get their own row and scroll horizontally inside it.
- **Minimum tile height is 90px.** Below 700px viewport the gap drops to `spacing.xs` (4px) and search narrows; the grid still fills the viewport.

## Elevation & Depth

### Shadow tokens

| Token | Value | Use for |
|---|---|---|
| `subtle` | `none` | Cards and tiles. A hairline does the work. |
| `elevated` | `0 0 0 1px var(--color-border-strong)` | Popovers, dropdowns, modals: a hard outer rule, not a blur. |

### Rules

- **No blur, no glow, no drop shadow.** Elevation is a stronger edge plus an opaque surface. On black a soft shadow is invisible anyway.
- **A floating surface is opaque.** `background`, not a translucent fill and not `backdrop-filter`. Overlays sit on a `rgba(0,0,0,0.8)` backdrop.

### Motion tokens

| Token | Value | Use for |
|---|---|---|
| `duration.fast` | 80ms | Press, toggle, hover feedback |
| `duration.smooth` | 160ms | Overlays, panel swaps |
| `ease.out` | `cubic-bezier(0.16, 1, 0.3, 1)` | Default. Decelerating. |
| `ease.in-out` | `cubic-bezier(0.65, 0, 0.35, 1)` | Symmetric transitions. |
| `ease.step` | `steps(1)` | The block cursor only. |

### Motion rules

- **Fast and flat.** Feedback is a color inversion, not movement. Nothing slides, scales, or bounces in chrome.
- **Every loop sits behind `prefers-reduced-motion: no-preference`.** The cursor blink and any pulse stop otherwise.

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

Zero. Every token in the radius scale is `0px`, including `full`. There are no pills and no round dots: status is a bracketed word, and a selected chip is an inverted rectangle.

### Border styles

The border is the visual identity. Four kinds, each with one job:

| Style | CSS | Job |
|---|---|---|
| Hairline | `1px solid var(--color-border)` | Frames tiles, cards, the header's bottom edge, dividers. |
| Control edge | `1px solid var(--color-border-strong)` | Buttons, inputs, selects, chips. Always visible, not only on hover. |
| Absence | `1px dashed var(--color-border-strong)` | Offline or empty states, placeholders, drop zones. Dashed means "nothing here". |
| Active | `1px solid var(--color-primary)` | Focus, the selected item, the tile in solo mode. |

**Corner ticks** mark a frame without a full box. Use them on a hero surface or an empty state, never on every tile:

```css
.ticked {
  --tick: 8px;
  background:
    linear-gradient(var(--color-border-strong) 0 0) top left / var(--tick) 1px,
    linear-gradient(var(--color-border-strong) 0 0) top left / 1px var(--tick),
    linear-gradient(var(--color-border-strong) 0 0) top right / var(--tick) 1px,
    linear-gradient(var(--color-border-strong) 0 0) top right / 1px var(--tick),
    linear-gradient(var(--color-border-strong) 0 0) bottom left / var(--tick) 1px,
    linear-gradient(var(--color-border-strong) 0 0) bottom left / 1px var(--tick),
    linear-gradient(var(--color-border-strong) 0 0) bottom right / var(--tick) 1px,
    linear-gradient(var(--color-border-strong) 0 0) bottom right / 1px var(--tick);
  background-repeat: no-repeat;
}
```

- **Lines are always 1px.** A heavier line is not emphasis here; use `primary` color or inversion instead.
- **Never double a rule.** Adjacent framed items share one border (`gap` with hairlines, or collapse with negative margins), so a grid reads as one ruled sheet.

### Radius scale

| Token | Value | Use for |
|---|---|---|
| `xs` | 0px | Badges, small inline elements |
| `sm` | 0px | Inputs, small controls |
| `md` | 0px | Cards, buttons |
| `lg` | 0px | Modals, large surfaces |
| `full` | 0px | Pills, avatars — only if the tone gives it a non-zero value |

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
| `sm` | 4px 10px | 12px (label-sm) |
| `md` | 8px 14px | 14px (label-md) |
| `lg` | 12px 20px | 16px (label-xl) |

- Button text uses `label` typography tokens (weight 500).
- Radius: `0px`.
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
| `sm` | 4px 10px | 12px (paragraph-sm) |
| `md` | 8px 12px | 14px (paragraph-md) |
| `lg` | 12px 16px | 16px (paragraph-xl) |

- Input text uses `paragraph` typography tokens (weight 400).
- Border: `1px solid var(--color-border-strong)`. Radius: `0px`.
- Placeholder uses `color.muted-foreground` (`#4D4D4D`). Must pass WCAG AA.
- Error variant: border + focus ring use `color.destructive`.
- Disabled: `opacity: 0.5`, `cursor: not-allowed`.
- Width: 100% of parent. Control width via parent container.
- Focus: `ds-focus-visible` — `outline: 2px solid color.primary`, `outline-offset: 2px`.

### Card

**3 variants: `default`, `elevated`, `flush`.**

| Variant | Shadow | Padding | Use for |
|---|---|---|---|
| `default` | `shadow.subtle` | 16px (xl) | Standard content card. |
| `elevated` | `shadow.elevated` | 16px (xl) | Popovers, floating content. |
| `flush` | `shadow.subtle` | 0 | Media cards, content manages own spacing. |

- Background: `color.background`.
- Border: `1px solid var(--color-border)`. Always present — separates card from background.
- Radius: `0px`.
- **No hover state.** Cards are surfaces, not interactive. If you need interaction, wrap with a button or add a clickable child.

### Badge

**3 variants: `default`, `primary`, `destructive`.**

| Variant | Background | Text | Border | Use for |
|---|---|---|---|---|
| `default` | `color.muted` | `color.foreground` | `1px solid color.border` | Neutral labels, status. |
| `primary` | `color.primary` | `color.primary-foreground` | none | Active/positive states. |
| `destructive` | `color.destructive` | `color.primary-foreground` | none | Errors/critical. |

- Font: `label-xs` (12px, weight 500).
- Padding: `2px 6px`. Gap: `4px`.
- Radius: `0px`.
- **Inline-flex. Never block-level.** Badges sit inline with text or labels.
- `white-space: nowrap`. Badge content never wraps.

### Select

Accessible dropdown with keyboard navigation.

| Part | Element | Purpose |
|---|---|---|
| `Select.Trigger` | `<button>` | Opens popup. Styled like Input. Paragraph-md typography. |
| `Select.Value` | `<span>` | Shows selected value or placeholder. |
| `Select.Icon` | chevron SVG | Rotates 180deg when open. `duration.fast` transition. |
| `Select.Popup` | `<div>` | Popup container. `shadow.elevated`, radius `0px`, max-height 280px. |
| `Select.Item` | `<div>` | Individual option. Highlighted → `color.muted` background. Selected → Medium weight + `color.primary` dot indicator. |

- Trigger: same styling as Input — `1px solid var(--color-border-strong)`, radius `0px`, `paragraph-md` typography.
- Popup padding: `xs` (0). Item gap: 2px.
- Selected item indicator: 6px dot (`color.primary`).
- Disabled item: `opacity: 0.5`, `cursor: not-allowed`, `pointer-events: none`.

### Modal

**3 sizes: `sm`, `md`, `lg`. Default `md`.**

| Size | Width | Use for |
|---|---|---|
| `sm` | 320px | Confirmations, short alerts |
| `md` | 480px | Forms, standard dialogs |
| `lg` | 640px | Settings panels, multi-step content |

| Part | Element | Purpose |
|---|---|---|
| `Modal.Backdrop` | `<div>` | Overlay. `rgba(0, 0, 0, 0.8)`. Click closes. |
| `Modal.Container` | `<div role="dialog">` | Content surface. Centered. |
| `Modal.Header` | `<div>` | Title (`title-h6`) + close button. Gap `sm` (8px). |
| `Modal.Body` | `<div>` | Content. Padding: 0 — container padding covers it. |
| `Modal.Footer` | `<div>` | Actions. Gap `lg` (16px). Right-aligned. |

- Container: `color.background`, `shadow.elevated`, **no border** (elevation IS the separation — border + shadow on one element is forbidden by the elevation rule).
- Radius: `0px`.
- Container padding: `xl` (16px).
- Padding between header, body, footer: `lg` (16px) each.
- **Backdrop blocks interaction with the page.** No scrolling underneath while open (`overflow: hidden` on body).
- Backdrop fade: `duration.smooth` `ease.out`. Container entrance: `duration.smooth`, transform + opacity only.
- **Focus trap.** Focus enters the modal on open, returns to trigger on close. Esc closes. Close button is a `ghost` Button with icon, top-right.
- **One modal at a time.** Never stack modals. If a modal needs to confirm a destructive action, that confirmation is a second modal replacing the first — not an overlay on an overlay.
- Title uses `title-h6` (16px). One title per modal.
- Footer buttons: max 2. Primary action rightmost. Destructive confirmations use `destructive` variant Button — never a `primary` button for a delete.

### Tabs

**1 variant: `underline`.**

| Part | Element | Purpose |
|---|---|---|
| `Tabs.List` | `<div role="tablist">` | Row of triggers. Bottom border `1px solid var(--color-border)`. |
| `Tabs.Trigger` | `<button role="tab">` | Tab label. Padding `6px 12px`. `label-md` typography. |
| `Tabs.Indicator` | `<div>` | 1px bar under the active tab. `color.primary`. |
| `Tabs.Content` | `<div role="tabpanel">` | Active panel. Padding `lg` (16px) top. |

- Trigger: `label-md` (13px, weight 500), `color.foreground`. Inactive trigger: `color.muted-foreground`.
- Active trigger: `color.foreground` + 1px `color.primary` underline indicator.
- Radius: `0px`.
- Hover (inactive): `color.foreground` text. No background change.
- Disabled trigger: `opacity: 0.5`, `cursor: not-allowed`.
- Indicator slides between tabs: `duration.smooth` `ease.out`. Animate `transform` only — never width/position properties.
- **Keyboard navigation.** Arrow keys move between triggers, Home/End jump to first/last. Each trigger is tabbable.
- Full-width variant: triggers share width equally (`flex: 1`). Default is content-width.

### Table

**1 variant: `default`.**

| Part | Element | Purpose |
|---|---|---|
| `Table.Root` | `<table>` | Container. Full-width of parent. |
| `Table.Header` | `<thead>` | Header row. Bottom border `1px dashed var(--color-border)`. |
| `Table.Row` | `<tr>` | Data row. Bottom border `1px dashed var(--color-border)`. |
| `Table.Cell` | `<td>` | Cell. Paragraph-sm typography. |
| `Table.HeaderCell` | `<th>` | Header cell. Label-sm typography. |

- Row padding: `8px 12px`. One density only.
- Header cells: `label-sm` (12px, weight 500), `color.muted-foreground`. No background — the border separates.
- Body cells: `paragraph-sm` (13px, weight 400), `color.foreground`.
- **Row hover: background `color.muted`.** Hover signals interactivity only — if rows are not clickable, no hover.
- Selected row: `color-mix(in srgb, var(--color-foreground) 8%, transparent)` (primary tint, same as RadioCard checked).
- Row selection indicator: 16px checkbox placeholder, leftmost column. Selection is visual — checkable rows use the grown-checkbox contract if present, else a plain checkbox input.
- **Sort state in header cell:** sort icon (chevron) + `label-sm` weight on the active sort column. Only one sort column at a time.
- Numeric columns right-aligned. Text columns left-aligned. Never center data.
- **Empty state:** single row, `paragraph-sm` `muted-foreground`, centered, "No results" + optional action link. Never render a bare empty `<tbody>`.
- **Loading state:** first 3-5 rows as skeleton bars (`color.muted` blocks, `duration.fast` pulse). Never a spinner overlay on the table.
- Radius: `0px`. No zebra striping — borders separate rows.
- Max-width: parent container governs. Horizontal scroll (`overflow-x: auto`) if columns exceed width — never shrink cells below their padding.

### Sidebar

**1 variant: `default`.**

| Part | Element | Purpose |
|---|---|---|
| `Sidebar.Container` | `<nav>` | Fixed 240px column. Border-right `1px solid var(--color-border)`. |
| `Sidebar.Header` | `<div>` | Logo/brand block. Padding `lg` (16px). |
| `Sidebar.Section` | `<div>` | Group of items under a section header. |
| `Sidebar.SectionHeader` | `<div>` | `label-xs` (12px, Medium), `muted-foreground`, uppercase. |
| `Sidebar.Item` | `<a>` | Nav item. Padding `8px 12px`. Gap `sm` (8px) between icon and label. |
| `Sidebar.Footer` | `<div>` | Bottom block. User menu, collapse trigger. |

- Width: 240px fixed. Content area fills remaining width (grid `240px 1fr`).
- Item: `label-sm` (13px, weight 500), `color.foreground`. Icon 16px.
- Hover: background `color.muted`. Text stays `color.foreground`.
- Active: background `color.muted` + `1px solid var(--color-primary)` left-edge indicator. Text `color.foreground`.
- Item radius: `0px`. Indicator is an inset border — not a pill, not a background fill.
- Section header padding: `8px 12px`. Gap between sections: `lg` (16px).
- **Section headers are not links.** They label groups only.
- Container background: `color.background` — same as canvas. The border separates, not a tint.
- Disabled item: `opacity: 0.5`, `cursor: not-allowed`.
- Mobile (< 768px): sidebar collapses behind a hamburger trigger into a full-height Sheet-like overlay (uses Modal elevation + backdrop rules). Never render a squished 240px column on mobile.
- Collapse trigger (desktop, optional): icon-only button, `ghost` variant. Collapsed state = `4xl` (64px), icons only, no labels. Transition: `duration.smooth` on width.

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

### Tone: terminal

- ✅ **Do** focus with `outline: 1px solid var(--color-primary); outline-offset: 2px`. On chips and toggles, the pressed state also inverts (`primary` fill, `primary-foreground` text).
- ✅ **Do** give ghost buttons a persistent `border-strong` edge. A borderless mono label reads as plain text.
- ❌ **Don't** add green, amber, or any "hacker" hue. The look comes from type and rules.
- ❌ **Don't** add scanlines, CRT glow, text-shadow, typing animations, or noise overlays.
- ❌ **Don't** round anything, including status indicators and avatars.
- ❌ **Don't** use `backdrop-filter` or translucent chrome; surfaces are opaque.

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

## Pre-flight Checklist

Before generating any UI, verify:

- [ ] **One primary action per screen?** Only one element uses `color.primary` as background.
- [ ] **Spacing follows 4px grid?** No invented values. All spacing from `xs` to `4xl` scale.
- [ ] **Semantic tokens used, not raw values?** No `#000000` in markup — use `color.primary` or `var(--color-primary)`.
- [ ] **WCAG AA checked?** All text passes 4.5:1 contrast. Placeholder text uses `muted-foreground`.
- [ ] **H1 appears once?** Page has exactly one `title-h1`. Additional headings use H2+.
- [ ] **Radius values from scale?** No invented radius.
- [ ] **Shadows for elevation only?** No decorative shadows.
- [ ] **Typography categories respected?** Titles, labels and paragraphs each use their own assigned font. No mixing.
- [ ] **Disabled states use opacity?** No color changes for disabled — `opacity: 0.5` only.
- [ ] **Border for separation, not decoration?** Every border separates distinct content areas.
