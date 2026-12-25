# CLARUS — Phase 2: Design Tokens and Foundations

**Deliverables:** 2. Colour palette · 3. Typography system · 4. Design tokens
**Phase:** 2 — UI/UX Design
**Skill used:** `ui-ux-pro-max` (contrast 4.5:1, base 16 px, line-height 1.5, semantic tokens, motion with meaning, 44 px targets)
**Status:** Draft. Design values only. No application code.
**Token export:** `assets/design-tokens.json`

---

## 1. How tokens work (plain words)

A **token** is a named design value. Instead of typing `#4F46E5` in ten places, we use the name `color/brand/600`. If the value changes, it changes everywhere.

Three layers:

1. **Primitive tokens** — raw values: `#121A2A`, 16 px, 200 ms.
2. **Semantic tokens** — what they mean: `surface/card`, `text/secondary`, `duration/base`.
3. **Component tokens** — where they are used: `button/primary/bg`, `badge/confirmed/text`.

Always use the semantic name in designs and code. Never use raw hex codes in components.

The full token set is in `assets/design-tokens.json`. The tables below are the human-readable version.

---

## 2. Colour system

### 2.1 Surfaces

| Token | Hex | Use |
|---|---|---|
| `surface/base` | `#080B14` | Page background (deep navy, almost black) |
| `surface/subtle` | `#0D1220` | Inputs, wells, quote blocks, secondary sections |
| `surface/card` | `#121A2A` | Standard cards and panels |
| `surface/elevated` | `#182235` | Modals, dropdowns, popovers, hover rows, elevated cards |
| `surface/sidebar` | `#0B101C` | App sidebar background |
| `surface/inset` | `#0A0F1C` | Mascot visor, code blocks, inset areas |
| `surface/overlay` | `rgba(2, 5, 12, 0.72)` | Modal and drawer backdrop |

### 2.2 Text

| Token | Hex | Use | Lowest verified contrast |
|---|---|---|---|
| `text/primary` | `#F8FAFC` | Headings, main body | 16.63:1 on card; 18.79:1 on base |
| `text/secondary` | `#94A3B8` | Supporting text, labels, navigation | 6.21:1 on elevated; 6.79:1 on card |
| `text/muted` | `#7C8AA3` | Captions, placeholders, helper text | 4.99:1 on card; 5.64:1 on base |
| `text/disabled` | `#5A6880` | Disabled controls only | Not for readable text |
| `text/inverse` | `#080B14` | Text on light fills | — |

### 2.3 Borders

| Token | Hex | Use | Note |
|---|---|---|---|
| `border/subtle` | `#263449` | Card hairlines, dividers | Decorative (1.38:1 on card). Cards also use background and spacing to group content. |
| `border/strong` | `#33455F` | Hover edges, dividers on elevated surfaces | Decorative |
| `border/input` | `#64748B` | Input, textarea, select, checkbox borders | **3.92:1** on `#0D1220` and **3.66:1** on `#121A2A` — passes the 3:1 UI boundary rule |
| `border/focus` | `#818CF8` | Focus ring inner line | 6.59:1 on base |
| `border/brand-soft` | `#2F3A7A` | Selected card / active tab border | Decorative with text/icon cue |

### 2.4 Brand and accent colours

| Token | Hex | Use |
|---|---|---|
| `brand/300` | `#A5B4FC` | Link hover, icon highlight, quote mark accent text |
| `brand/400` | `#818CF8` | **Text links on dark**, focus ring, active step ring |
| `brand/500` | `#6366F1` | Accent: icons, active borders, chart bars, spinner. **Not for small text on dark, not for button fill with white text.** |
| `brand/600` | `#4F46E5` | **Primary button fill** (white text 6.29:1) |
| `brand/700` | `#4338CA` | Primary button hover (white text 7.90:1) |
| `brand/800` | `#3730A3` | Primary button active (white text 9.93:1) |
| `brand/soft` | `#1A1F45` | Active sidebar item, soft info tint, icon badges |
| `violet/500` | `#8B5CF6` | Subtle secondary accent: AI tag, one gradient, small highlights. Max ~10% of accent area. |
| `violet/400` | `#A78BFA` | Violet text/icon on dark (4.64:1+; use `#C4B5FD` for small text) |
| `violet/soft` | `#251A47` | AI suggestion chip background |
| `cyan/400` | `#38BDF8` | Highlight accent: logo dot, antenna bead, small sparks, info icon (9.18:1 on base) |
| `cyan/300` | `#7DD3FC` | Info text on dark |
| `cyan/soft` | `#0C2536` | Info banner / info badge background |
| `action/danger-fill` | `#B91C1C` | **Confirm delete dialogs only** (white text **6.47:1**); hover `#991B1B` (white text 8.31:1) |
| `action/danger-text` | `#FCA5A5` | Danger outline button text (border `#6B262B`, hover bg `#2B1517`); never a fill except in dialogs |

**The brand test:** if a colour is not carrying status, action, focus or a tiny brand moment, it is not used. Most of the screen stays navy and slate.

### 2.5 Status colours (semantic)

The base colours are the three mental models: green = confirmed, amber = unclear, red = missing. Dark tinted badges keep text contrast high.

| Status | Solid / icon | Badge text | Badge background | Badge border | Icon (Bootstrap Icons) | Meaning |
|---|---|---|---|---|---|---|
| **Confirmed** | `#22C55E` | `#4ADE80` | `#0D2B1E` | `#1E6B45` | `bi-check-circle-fill` | The client clearly said this. |
| **Unclear** | `#F59E0B` | `#FBBF24` | `#2A1F0B` | `#6B4A12` | `bi-exclamation-triangle-fill` | Mentioned, but needs more detail. |
| **Missing** | `#EF4444` | `#FCA5A5` | `#2B1517` | `#6B262B` | `bi-x-circle-fill` | Not mentioned by the client. |
| **TBC** | `#8B5CF6` | `#C4B5FD` | `#211A3A` | `#443378` | `bi-question-circle-fill` | To be confirmed. Not agreed yet. |
| **Info / AI** | `#38BDF8` | `#7DD3FC` | `#0C2536` | `#1E5573` | `bi-stars` | AI-generated or helpful information. |
| **Success** | `#22C55E` | `#4ADE80` | `#0D2B1E` | `#1E6B45` | `bi-check-circle` | Action succeeded. |
| **Error** | `#EF4444` | `#FCA5A5` | `#2B1517` | `#6B262B` | `bi-exclamation-octagon` | Action failed. |
| **Warning** | `#F59E0B` | `#FBBF24` | `#2A1F0B` | `#6B4A12` | `bi-exclamation-triangle` | Needs attention. |

**Rules:**

- Every badge shows **icon + word + colour**. Never colour alone.
- Never use white text on a solid status fill. White on `#22C55E` is only **2.28:1**. Use the dark tinted badge with the light text token.
- Do not use status colours for decoration. Green is not "a nice button colour". Red is not "brand".
- Priority chips use the same idea (light text on a dark tint):

| Priority | Text | Background | Border | Icon |
|---|---|---|---|---|
| High | `#FCA5A5` | `#2B1517` | `#6B262B` | `bi-arrow-up` |
| Medium | `#FBBF24` | `#2A1F0B` | `#6B4A12` | `bi-dash` |
| Low | `#CBD5E1` | `#172033` | `#33455F` | `bi-arrow-down` |

### 2.6 Focus, selection, scrollbar

| Token | Value |
|---|---|
| Focus ring | `0 0 0 2px #080B14, 0 0 0 4px #818CF8` (use on `:focus-visible`) |
| Text selection | background `#1E3A8A`, text `#F8FAFC` |
| Highlighted quote in request | background `#1E3A8A`, text `#F8FAFC`, `border-radius: 4px`, plus a 1 px underline so the mark is not colour-only |
| Scrollbar (optional, WebKit) | thumb `#33455F`, track `#0D1220`, width 10 px |

### 2.7 Gradients — only two allowed

| Name | Value | Where |
|---|---|---|
| Logo | `linear-gradient(135deg, #818CF8 0%, #6366F1 55%, #8B5CF6 100%)` | Logo mark frame only |
| Hero spotlight | `radial-gradient(60% 60% at 50% 0%, rgba(99,102,241,0.16) 0%, rgba(8,11,20,0) 70%)` | One static spotlight at the top of the landing hero and final CTA panel |

No other gradients. No purple-pink gradients. No gradient text. No animated gradient backgrounds.

### 2.8 Contrast verification (WCAG 2.1, sRGB)

Checked with the WCAG relative-luminance formula. Minimums: **4.5:1** normal text, **3:1** large text (≥24 px or ≥18.66 px bold) and UI boundaries/icons.

| Foreground | Background | Ratio | Result |
|---|---|---|---|
| `#F8FAFC` | `#080B14` | 18.79:1 | Pass |
| `#F8FAFC` | `#121A2A` | 16.63:1 | Pass |
| `#94A3B8` | `#080B14` | 7.67:1 | Pass |
| `#94A3B8` | `#0D1220` | 7.28:1 | Pass |
| `#94A3B8` | `#121A2A` | 6.79:1 | Pass |
| `#94A3B8` | `#182235` | 6.21:1 | Pass |
| `#7C8AA3` | `#080B14` | 5.64:1 | Pass |
| `#7C8AA3` | `#121A2A` | 4.99:1 | Pass |
| `#FFFFFF` | `#4F46E5` (primary button) | 6.29:1 | Pass |
| `#FFFFFF` | `#4338CA` (primary hover) | 7.90:1 | Pass |
| `#FFFFFF` | `#B91C1C` (danger confirm fill) | 6.47:1 | Pass |
| `#FFFFFF` | `#991B1B` (danger hover) | 8.31:1 | Pass |
| `#FFFFFF` | `#6366F1` | 4.47:1 | **Fail for normal text** → accent only |
| `#6366F1` | `#080B14` | 4.40:1 | **Fail for text** → decorative/icon only |
| `#818CF8` | `#080B14` | 6.59:1 | Pass |
| `#818CF8` | `#121A2A` | 5.83:1 | Pass |
| `#A5B4FC` | `#080B14` | 9.86:1 | Pass |
| `#A5B4FC` | `#121A2A` | 8.73:1 | Pass |
| `#38BDF8` | `#080B14` | 9.18:1 | Pass |
| `#8B5CF6` | `#080B14` | 4.64:1 | Pass (normal text, barely) |
| `#4ADE80` | `#0D2B1E` (Confirmed badge) | 8.72:1 | Pass |
| `#FBBF24` | `#2A1F0B` (Unclear badge) | 9.68:1 | Pass |
| `#FCA5A5` | `#2B1517` (Missing badge) | 9.05:1 | Pass |
| `#C4B5FD` | `#211A3A` (TBC badge) | 8.93:1 | Pass |
| `#7DD3FC` | `#0C2536` (Info badge) | 9.45:1 | Pass |
| `#CBD5E1` | `#172033` (Low chip) | 10.96:1 | Pass |
| `#64748B` | `#0D1220` (input border) | 3.92:1 | Pass (UI boundary ≥3:1) |
| `#64748B` | `#121A2A` | 3.66:1 | Pass (UI boundary ≥3:1) |
| `#263449` | `#121A2A` (card hairline) | 1.38:1 | Decorative only |
| `#22C55E` | `#080B14` | 8.63:1 | Pass (icon/graphic) |
| `#F59E0B` | `#080B14` | 9.15:1 | Pass (icon/graphic) |
| `#EF4444` | `#080B14` | 5.22:1 | Pass (icon/graphic) |
| `#FFFFFF` | `#22C55E` | 2.28:1 | **Fail** → never use |

**Rule for new colours:** if a new colour pair is introduced, check it before use. Disabled text is the only exception to the 4.5:1 rule.

### 2.9 Colour usage rules

| Do | Do not |
|---|---|
| Use indigo `#6366F1` for focus, active, icons and one primary button fill `#4F46E5` | Use purple for primary buttons |
| Keep status colours only on status things | Colour a whole card green because it is a Confirmed section; use a badge, a 3 px left border and the icon |
| Use `#121A2A` cards on `#080B14` with a 1 px `#263449` border | Stack gradient cards on gradient cards |
| Use the hero spotlight at most once per page | Add glow behind every card |
| Use `border/input` `#64748B` for form controls | Use `#263449` as an input border (too low contrast) |

---

## 3. Typography

### 3.1 Fonts and loading

| Role | Font | Weights | Source |
|---|---|---|---|
| Display and headings | **Manrope** | 600, 700, 800 | Google Fonts |
| Body, labels, buttons | **Inter** | 400, 500, 600 | Google Fonts |
| Fallback | `-apple-system, "Segoe UI", Roboto, system-ui, sans-serif` | — | System |

**Loading rules (Phase 4):** preconnect to `fonts.googleapis.com` and `fonts.gstatic.com`; load only the weights listed with `display=swap`; `font-display: swap`; keep layout stable (set letter-spacing and line-height tokens so the swap does not move content). Do not load italic files unless a quote style needs them (it does not; quotes stay upright).

### 3.2 Type scale

Fluid sizes use `clamp(min, preferred, max)`. Values in the table are the mobile → desktop ends.

| Token | Font | Weight | Size (mobile → desktop) | Line height | Tracking | Use |
|---|---|---|---|---|---|---|
| `type/display-xl` | Manrope | 800 | 40 → 64 px | 1.05 | -0.03em | Landing hero H1 |
| `type/display` | Manrope | 800 | 36 → 56 px | 1.08 | -0.025em | Final CTA headline, big section openers |
| `type/h1` | Manrope | 700 | 30 → 40 px | 1.15 | -0.02em | App page titles |
| `type/h2` | Manrope | 700 | 24 → 32 px | 1.2 | -0.015em | Landing section titles, large card titles |
| `type/h3` | Manrope | 600 | 20 → 24 px | 1.25 | -0.01em | Card and panel titles |
| `type/h4` | Inter | 600 | 18 px | 1.35 | 0 | Sub-headings, question text, section headers |
| `type/body-lg` | Inter | 400 | 16 → 18 px | 1.6 | 0 | Hero supporting text, lead paragraphs |
| `type/body` | Inter | 400 | 16 px | 1.6 | 0 | Default body |
| `type/body-sm` | Inter | 400 | 14 px | 1.5 | 0 | Helper text, table cells, secondary details |
| `type/label` | Inter | 600 | 14 px | 1.4 | 0 | Form labels, field titles |
| `type/caption` | Inter | 400 | 13 px | 1.4 | 0 | Timestamps, meta, captions (non-essential) |
| `type/overline` | Manrope | 700 | 12 px | 1.2 | 0.12em, uppercase | Eyebrow labels only |
| `type/button` | Inter | 600 | 15 px | 1.2 | 0 | Buttons |
| `type/badge` | Inter | 600 | 12 px | 1.2 | 0.01em | Status badges and priority chips |
| `type/stat` | Manrope | 800 | 32 → 40 px | 1.0 | -0.02em, tabular | Dashboard stat numbers |
| `type/quote` | Inter | 400 | 15 px | 1.65 | 0 | Evidence quotes |

### 3.3 Typography rules

- Base body size is **16 px**. Body text never goes below 14 px. 13 px is only for captions; 12 px is only for badges and overlines.
- One `<h1>` per page. Heading levels go in order (h1 → h2 → h3) without skipping.
- Headings: `text-wrap: balance` where supported; keep to 2–3 lines on desktop. Hero H1 max ~12 words per line.
- Body measure: 60–75 characters. App content column max 760 px for reading text.
- Numbers: use tabular figures (`font-variant-numeric: tabular-nums`) for counts, character counters and progress.
- Sentence case for titles, buttons and labels. Uppercase only for the overline and the wordmark.
- No justified text. No underlining except links and the hero highlight stroke. Do not use italics for long text.
- Links in body text: `brand/400` (`#818CF8`), underline on hover and focus.

### 3.4 Responsive heading check

| Width | Hero H1 | App H1 | Body |
|---|---|---|---|
| 360 px | 40 px, 3–5 lines | 30 px | 16 px |
| 768 px | 48–52 px | 34 px | 16 px |
| 1024 px | 56 px | 38 px | 16 px |
| 1440 px | 64 px | 40 px | 16 px |

At 200% browser zoom, text reflows without clipping or horizontal scroll.

---

## 4. Spacing scale

Base unit: 4 px. Use only these tokens:

| Token | px | Typical use |
|---|---|---|
| `space/1` | 4 | Icon-to-text gap in badges, tight inline gaps |
| `space/2` | 8 | Chip padding, small gaps, grid gap on icon grids |
| `space/3` | 12 | Input inner padding (vertical), compact stacks |
| `space/4` | 16 | Default gap between fields, card padding on mobile, mobile gutter |
| `space/5` | 20 | Button horizontal padding |
| `space/6` | 24 | Card padding on desktop, grid gutter |
| `space/7` | 32 | Between cards/blocks, app content padding |
| `space/8` | 40 | Card padding for large panels, section inner gap |
| `space/9` | 48 | Between page sections on tablet |
| `space/10` | 64 | Between sections on desktop |
| `space/11` | 80 | Hero padding top/bottom (tablet) |
| `space/12` | 96 | Hero padding top/bottom (desktop) |
| `space/13` | 128 | Final CTA panel padding (desktop, optional) |

**Rule:** if a spacing value is not on the scale, use the nearest token. Do not use magic numbers like 13 px or 27 px.

---

## 5. Layout, grid and breakpoints

### 5.1 Layout tokens

| Item | Value |
|---|---|
| Landing container | max 1240 px, centered; 24 px side gutter desktop, 16 px mobile |
| App container | max 1200 px; content column max 1120 px; 32 px top/side padding desktop, 16 px mobile |
| Grid | 12-column Bootstrap grid; 24 px gutter desktop, 16 px mobile |
| Sidebar | 248 px fixed at ≥992 px; `surface/sidebar`; 1 px right border |
| App top bar | 64 px, sticky, bottom border |
| Public nav | 72 px, sticky, bottom border after scroll |
| Section rhythm | 96 px top/bottom desktop; 64 px tablet; 48 px mobile (landing) |
| App section rhythm | 32 px between blocks desktop; 24 px mobile |

### 5.2 Breakpoints (Bootstrap 5 compatible)

| Name | Width | Main behaviour |
|---|---|---|
| `xs` | 0–575 px | Single column; sidebar in drawer; 16 px gutter; stacked cards; full-width primary buttons |
| `sm` | ≥576 px | 2-column stat cards; buttons auto width; still one main column |
| `md` | ≥768 px | 2-column grids; tablet layouts; sidebar still drawer |
| `lg` | ≥992 px | Fixed sidebar; results two-column; hero two-column; full desktop nav |
| `xl` | ≥1200 px | 1240 px landing container; 4 stat cards in a row; brief outline visible |
| `xxl` | ≥1400 px | Same max widths; extra space goes to margins |

### 5.3 Radius

| Token | Value | Use |
|---|---|---|
| `radius/xs` | 6 px | Small tags, highlights |
| `radius/sm` | 8 px | Badges, small buttons, checkbox |
| `radius/md` | 12 px | Buttons, inputs, selects |
| `radius/lg` | 16 px | Standard cards, panels |
| `radius/xl` | 24 px | Hero visual panel, brief paper, large containers |
| `radius/pill` | 999 px | Status badges, filter chips, avatars, progress bar |

### 5.4 Borders and shadows

| Token | Value | Use |
|---|---|---|
| `border/hairline` | 1 px solid `#263449` | Cards, dividers |
| `border/strong` | 1 px solid `#33455F` | Hover border on cards, dividers on elevated surfaces |
| `border/input` | 1 px solid `#64748B` | Form controls |
| `shadow/card` | `0 1px 2px rgba(2,6,23,0.35)` | Standard cards |
| `shadow/raised` | `0 8px 24px rgba(2,6,23,0.35)` | Hovered landing cards, sticky bars |
| `shadow/pop` | `0 16px 48px rgba(2,6,23,0.55)` | Dropdowns, modals, toasts |
| `shadow/focus` | `0 0 0 2px #080B14, 0 0 0 4px #818CF8` | All focusable elements |

No large glows. No coloured shadows except the focus ring.

### 5.5 Z-index scale

| Token | Value | Layer |
|---|---|---|
| `z/base` | 0 | Normal content |
| `z/sticky` | 100 | Sticky nav, sticky request panel, sticky next-step bar (inside content) |
| `z/sidebar` | 90 | Sidebar |
| `z/dropdown` | 300 | Dropdown menus, popovers |
| `z/backdrop` | 400 | Drawer/modal backdrop |
| `z/modal` | 410 | Modals, off-canvas drawer |
| `z/toast` | 500 | Toasts |
| `z/tooltip` | 600 | Tooltips |

### 5.6 Icon sizes

| Size | Use |
|---|---|
| 16 px | Inline with captions and badges |
| 18 px | Buttons |
| 20 px | Inputs, sidebar, nav |
| 24 px | Card headers, list rows, empty-state icons |
| 32–56 px | Feature illustrations, empty-state circles |

---

## 6. Motion tokens

| Token | Value | Use |
|---|---|---|
| `duration/instant` | 100 ms | Selection, checkbox tick start, reduced-motion fallback |
| `duration/fast` | 150 ms | Hover, focus, button press, tabs, small fades |
| `duration/base` | 200 ms | Dropdowns, tooltips, toasts, filter switch |
| `duration/slow` | 300 ms | Modal/drawer open, progress fill, stepper change |
| `duration/slower` | 450 ms | Scroll reveal, section entrance |
| `duration/hero` | 700 ms | Hero highlight stroke, per-scene hero beats |
| `duration/blink` | 140 ms | Mascot blink |
| `duration/celebrate` | 900 ms | Analysis success (once) |
| `ease/out` | `cubic-bezier(0.16, 1, 0.3, 1)` | Entrances, reveals, hover |
| `ease/in-out` | `cubic-bezier(0.65, 0, 0.35, 1)` | Moves that start and end on screen |
| `ease/standard` | `cubic-bezier(0.2, 0, 0, 1)` | Colour and small state changes |
| `ease/success` | `cubic-bezier(0.34, 1.56, 0.64, 1)` | One small overshoot for success only |

**Global rules:** animate `transform` and `opacity` only. Do not animate width, height, top or left (progress bar fill is the only exception). No animation delays navigation. Under `prefers-reduced-motion: reduce`, remove transforms, blinks, floats and smooth scrolling; keep instant state changes. Full motion document: **File 04**.

---

## 7. Data display rules

- No dashboards full of charts. The MVP shows **counts, badges, lists and one progress bar**. This fits the product and keeps the build small.
- Count tiles show a label + number + icon. The number uses tabular figures and Manrope 800.
- Every count has a text label. Never a coloured dot without a word.
- Progress bar: track `#0D1220`, fill `brand/500` `#6366F1`, height 8 px, radius pill. Label always visible: "4 of 9 work items done — 44%".
- No fake trends, no "+12% this week", no sparkline lines that imply data we do not have.
- When a chart is added later (post-MVP), use blue `#6366F1` and violet `#8B5CF6` as the first two series; never green/amber/red for non-status series.

---

## 8. Token handoff

| Where | How to use |
|---|---|
| **Figma** | Create a variable collection `CLARUS / Dark` with colour groups: surface, text, border, brand, accent, status, priority. Create number variables for spacing and radius. Create effect styles for shadows and focus. Create text styles using the table in Section 3.2. |
| **Later CSS (Phase 4)** | Copy values into `:root` custom properties using the same names, e.g. `--color-surface-card: #121A2A;` `--space-6: 24px;` `--radius-lg: 16px;`. Do not rename tokens in code. |
| **JSON export** | `assets/design-tokens.json` — source for Figma plugins or a future token build step. |
| **PDF (Phase 18)** | Use the same hex values and Manrope/Inter. Do not invent a second palette for the PDF. |

**Phase 2 note:** no CSS file or app code is created in this phase. The JSON file is a design handoff file, not application code.

Next: **File 03 — Mascot Design and Animation**.
