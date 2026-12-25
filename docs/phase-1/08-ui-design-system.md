# CLARUS — Dark UI Design System

**Deliverable:** 17. Dark UI Design System
**Phase 1 Task:** 12
**Skill used:** `ui-ux-pro-max` (contrast, touch targets, motion, forms, navigation, states)
**Note:** Tokens and rules only. No website code in Phase 1.

---

## 1. Visual direction (decided first)

**Name:** Modern Dark SaaS — "Deep Navy + Electric Blue".
**Mood:** calm, trustworthy, technical but friendly. Think a serious analytics tool, not a gaming site.
**Style pillar:** dark surfaces, one strong blue accent, a small purple secondary accent, soft cards with 1 px borders, restrained shadows, short smooth motion, generous spacing.
**Anti-patterns (do not use):** heavy neon glow, purple-pink "AI" gradients, glass on everything, more than 2 accent colours, emoji as icons, all-caps body text, tiny grey-on-grey text, background videos, bouncy animations.

---

## 2. Colour tokens

### 2.1 Surfaces and text

| Token | HEX | Use | Contrast check (approx.) |
|---|---|---|---|
| `--bg-base` | `#0B1120` | Page background (deep navy, almost black) | Base |
| `--bg-subtle` | `#0F1728` | Inputs, wells, code blocks | — |
| `--bg-card` | `#141D2F` | Cards, panels, sidebar background is `#0E1626` | — |
| `--bg-elevated` | `#1A253A` | Dropdowns, popovers, hover rows | — |
| `--border` | `#243047` | Card and divider borders | — |
| `--border-strong` | `#334563` | Input borders, focused card edges | — |
| `--text-primary` | `#F8FAFC` | Headings and main text | ~18:1 on base |
| `--text-secondary` | `#A9B4C8` | Secondary text, labels | ~9.8:1 on base; ~8.7:1 on card |
| `--text-muted` | `#7C8AA3` | Captions, placeholders (not small body text) | ~5.5:1 on base; ~4.9:1 on card |
| `--text-disabled` | `#5A6880` | Disabled controls only | Not for readable text |

### 2.2 Brand accents

| Token | HEX | Use | Notes |
|---|---|---|---|
| `--primary-500` | `#3B82F6` | Icons, charts, highlights, active borders | Electric blue |
| `--primary-600` | `#2563EB` | **Primary button fill**, focus accents | White text on it is ~5.2:1 |
| `--primary-700` | `#1D4ED8` | Primary button hover | Better contrast |
| `--primary-400` | `#60A5FA` | Text links and accent text on dark | ~7.4:1 on base |
| `--primary-soft` | `#172554` | Soft blue tint (active sidebar item, info banner bg) | — |
| `--purple-500` | `#8B5CF6` | Subtle secondary accent: small gradient line, "AI" tag border, chart second colour | Use sparingly (≤ 10% of accent area) |
| `--purple-400` | `#A78BFA` | Purple text on dark | ~6.9:1 on base |
| `--purple-soft` | `#2A1B4D` | "AI suggestion" chip background | — |

**Rule:** purple never replaces blue for primary buttons. One accent gradient is allowed: hero headline underline or logo mark only, blue → purple, no glow.

### 2.3 Status colours (semantic, always with icon + text)

| Status | Badge text colour | Badge background | Border | Icon (Bootstrap Icons) | Meaning |
|---|---|---|---|---|---|
| Confirmed | `#6EE7B7` (green) | `#0E2A22` | `#1E5A46` | `bi-check-circle-fill` | Clearly stated by client |
| Unclear | `#FBBF24` (amber) | `#2B2110` | `#6B4E12` | `bi-exclamation-triangle-fill` | Mentioned but needs detail |
| Missing | `#FCA5A5` (red) | `#2E1618` | `#6B2A2E` | `bi-x-circle-fill` | Not mentioned by client |
| TBC | `#C4B5FD` (light purple) | `#241A3D` | `#46337A` | `bi-question-circle-fill` | To be confirmed |
| Info / AI tag | `#93C5FD` | `#172554` | `#2B4C8C` | `bi-stars` | AI-generated content |
| Success toast | `#6EE7B7` | `#0E2A22` | `#1E5A46` | `bi-check-circle` | Action succeeded |
| Error | `#FCA5A5` | `#2E1618` | `#6B2A2E` | `bi-exclamation-octagon` | Action failed |

**Accessibility rule:** never use colour alone. Every badge shows icon + text label. Chart/legend text also names the status. Do not use red/green as the only difference.

**Priority chips (High/Medium/Low):** outlined chip with a small bar icon (`bi-arrow-up` / `bi-dash` / `bi-arrow-down`) + word "High", "Medium", "Low". High uses red text/border, Medium amber, Low slate. Word always present, so no colour-only meaning.

### 2.4 Focus, selection, overlays

| Token | Value | Use |
|---|---|---|
| `--focus-ring` | `0 0 0 2px #0B1120, 0 0 0 4px #60A5FA` | All focusable elements (`:focus-visible`) |
| `--selection-bg` | `#1E3A8A` | Text selection |
| `--overlay` | `rgba(2, 6, 23, 0.70)` | Modal backdrop |
| `--shadow-card` | `0 1px 2px rgba(0,0,0,0.30)` | Cards (very subtle) |
| `--shadow-pop` | `0 12px 32px rgba(0,0,0,0.45)` | Dropdowns, modals |

**Contrast rule:** all text ≥ 4.5:1; large headings ≥ 3:1; UI borders/icons that carry meaning ≥ 3:1. Check final colours with a contrast checker during Phase 2/4. Disabled text is the only exception.

---

## 3. Typography

| Role | Font | Weight | Size (desktop → mobile) | Line height |
|---|---|---|---|---|
| Display / hero | Manrope | 800 | 56 px → 36 px (fluid clamp) | 1.1 |
| H1 page title | Manrope | 700 | 40 → 30 px | 1.15 |
| H2 section | Manrope | 700 | 32 → 24 px | 1.2 |
| H3 card title | Manrope | 600 | 24 → 20 px | 1.25 |
| H4 small heading | Inter | 600 | 20 → 18 px | 1.3 |
| Body large | Inter | 400 | 18 → 16 px | 1.6 |
| Body | Inter | 400 | 16 px | 1.5–1.6 |
| Label / UI | Inter | 500–600 | 14 px | 1.4 |
| Caption / hint | Inter | 400–500 | 14 px (12 px only for badges/timestamps) | 1.4 |
| Badge / chip | Inter | 600 | 12–13 px | 1.2 |
| Button | Inter | 600 | 15–16 px | 1.2 |

**Loading fonts:** Google Fonts (Inter 400/500/600; Manrope 600/700/800) with `font-display: swap`, system fallback stack `-apple-system, "Segoe UI", Roboto, sans-serif` for body.

**Rules:**

- Body never below 14 px (12 px only for non-essential tags/timestamps).
- Headings line length: 15–25 words max; body text measure 60–75 characters.
- Use sentence case for titles, buttons and labels (not ALL CAPS). Eyebrow labels may be uppercase with letter-spacing only in the hero, sparingly.
- Numbers in counts use tabular figures (`font-variant-numeric: tabular-nums`).
- Plain English: 12th-grade reading level. Technical words get a tooltip or are replaced.

---

## 4. Spacing, layout and radius

### 4.1 Spacing scale (4/8 px base)

| Token | px | Typical use |
|---|---|---|
| `space-1` | 4 | Icon-to-text gap in badges |
| `space-2` | 8 | Tight gaps, chip padding |
| `space-3` | 12 | Input inner padding, compact stacks |
| `space-4` | 16 | Default gap between fields, card padding on mobile |
| `space-5` | 24 | Card padding, grid gutter desktop |
| `space-6` | 32 | Between cards/blocks |
| `space-7` | 48 | Between page sections |
| `space-8` | 64 | Large section gap |
| `space-9` | 96 | Hero vertical padding desktop |

### 4.2 Layout

| Item | Rule |
|---|---|
| Max content width | 1200 px (landing can go to 1240 px); centered |
| App layout | Sidebar 248 px fixed on ≥992 px; content max 1100 px with 24 px gutter; 16 px gutter on mobile |
| Grid | Bootstrap 12-column grid |
| Page vertical rhythm | Sections separated by 48–64 px desktop, 32–40 px mobile |
| Radius | `radius-sm` 8 px (inputs inner, small tags) · `radius-md` 12 px (buttons, inputs) · `radius-lg` 16 px (cards) · `radius-xl` 24 px (hero preview, large panels) · `radius-pill` 999 px (badges, chips, avatar) |
| Borders | 1 px solid `--border` on cards; inputs 1 px `--border-strong` |
| Shadows | Subtle only (`--shadow-card`); on hover cards change border to `--border-strong` (do not raise or glow) |

---

## 5. Component styles

### 5.1 Buttons

| Property | Primary | Secondary | Ghost | Danger |
|---|---|---|---|---|
| Fill | `--primary-600` | transparent | transparent | transparent (outline red) |
| Text | `#FFFFFF` | `--text-primary` | `--text-secondary` | `#FCA5A5` |
| Border | none | 1 px `--border-strong` | none | 1 px `#6B2A2E` |
| Hover | `--primary-700` | `--bg-elevated` + border `--primary-500` | `--bg-elevated` | bg `#2E1618` |
| Height | 44 px min (48 px on forms/hero) | 44 px | 44 px | 44 px |
| Padding | 0 20 px | 0 18 px | 0 12 px | 0 18 px |
| Radius | 12 px | 12 px | 10 px | 12 px |
| Icon | 18 px icon + 8 px gap | same | same | same |

**States:** hover 150 ms; active darker + 1 px translate; focus ring visible; disabled opacity 0.5 with `cursor: not-allowed` and tooltip explaining why (e.g., "Add at least 30 characters"); loading state shows spinner + label "Analysing…" and keeps width to avoid layout shift.

**Rules:** one primary button per page/section. Full-width on mobile for main form actions only. Icon-only buttons: 44×44 px, `aria-label`, tooltip.

### 5.2 Cards

| Property | Rule |
|---|---|
| Background | `--bg-card` |
| Border | 1 px `--border` |
| Radius | 16 px |
| Padding | 24 px desktop / 16 px mobile |
| Shadow | `--shadow-card` |
| Hover (clickable cards only) | border `--border-strong`, 150 ms; no lift/scale |
| Title | H3/H4 style; one short description line in secondary text |
| Status | Badge top-right or under title with icon + label |
| Card types | Stat card (big number + label + icon), Result card (status badge, title text, quote block, action), Question card (checkbox, priority chip, text, why line, links), Empty-state card (icon, title, one line, one button), Sample preview card |

### 5.3 Forms

| Element | Rule |
|---|---|
| Label | Visible above the field, 14 px 600, always (no placeholder-only labels) |
| Helper text | 14 px muted below label or field; always show rules before error |
| Input / textarea / select | Background `--bg-subtle`; border 1 px `--border-strong`; radius 12 px; min-height 48 px; padding 12–14 px; text `--text-primary`; placeholder `--text-muted` |
| Focus | Border `--primary-500` + focus ring |
| Error | Border `#EF4444`, small error icon + message directly under the field in `#FCA5A5`; `aria-invalid="true"`; `aria-describedby` points to message; keep entered value |
| Success | Subtle green check when saved (e.g., "Saved at 10:42") |
| Character counter | Right under text area: "1,240 / 5,000 characters" (tabular numbers); turns amber near limit, red over limit |
| Text area | Minimum 10 rows on desktop (about 240 px), auto-grow optional; resize vertical |
| Checkboxes / radios | Native control with visible label; custom accent colour `--primary-500`; 44 px click row |
| Role cards | Radio cards with icon, title, one line; selected = blue border + check icon + `aria-checked` |
| Password | Show/hide toggle as 44 px icon button with accessible label |

**Rules:** validate on blur and on submit; never only on submit for character limits. Errors appear near the field. All fields keep values after an error. Autosave status is a small live region (for screen readers) "Saved at 10:42".

### 5.4 Status badges

Format: pill, height 26–28 px, padding 4 px 10 px, radius pill, 12–13 px 600 text, 14 px icon + 6 px gap, 1 px border, background/text per Section 2.3.

Examples (icon + word): `✓ Confirmed` · `! Unclear` · `✕ Missing` · `? TBC`. (Use real SVG icons, not emoji.) On cards, badge can sit top-right with `align-self: start`.

### 5.5 Quote / evidence block

| Property | Rule |
|---|---|
| Background | `--bg-subtle` |
| Left border | 3 px `--primary-500` |
| Text | 15 px, italic optional, `--text-secondary`; quotation marks included |
| Prefix | Small label "Client said:" in 12 px 600 muted |
| Action | "View in request" ghost link with target icon; highlighted span in the request panel uses background `#3B2F0B` (amber tint) or `#1E3A8A` (blue tint) with text still ≥ 4.5:1 — use blue tint to match accent; add underline/outline so highlight is not colour-only |
| Missing variant | No quote block; instead a neutral line "Not mentioned by client" with `bi-dash-circle` icon |

### 5.6 Navigation styles

| Element | Rule |
|---|---|
| Landing top nav | Height 72 px; background `rgba(11,17,32,0.92)` with subtle bottom border; logo left; links 15 px 500 secondary text; hover primary text + 2 px underline; **Get Started** primary button right |
| Sidebar | Width 248 px; background `#0E1626`; right border `--border`; logo block 72 px; items 44 px tall, 12 px radius, 16 px icon + 12 px gap; default text secondary; hover bg `--bg-elevated`; active bg `--primary-soft`, text `#DBEAFE`, 3 px left blue bar (or icon blue) + `aria-current="page"` |
| Sidebar group label | 12 px uppercase muted with letter-spacing; only if needed ("ACCOUNT") |
| Top bar (app) | Height 64 px; sticky; background rgba of base with blur 8 px (acceptable minimal blur); breadcrumb left; avatar right |
| Breadcrumbs | 14 px; separator `bi-chevron-right` 12 px; links secondary; current page primary text, not a link |
| Mobile menu | Off-canvas drawer from left, width min(300 px, 84vw), overlay; close button 44 px; focus trapped; Escape closes |
| Footer (public) | 3 columns on desktop: brand + tagline, links (How it works, Help, Log in), small note "CLARUS helps you clarify requirements. It does not give legal advice."; bottom line © 2026 CLARUS |
| Tab filters (results/questions) | Pill tabs: 44 px tall; inactive transparent + secondary text; active `--primary-soft` + `#DBEAFE` text + border `#2B4C8C`; count badge in tab |
| Stepper | Horizontal, 5 items; circle 28 px with icon/number + label 14 px; connectors 2 px line; done = green check, current = blue ring, locked = muted + lock |

### 5.7 Feedback components

| Component | Rule |
|---|---|
| Toast | Bottom-right desktop, top-center mobile; dark elevated card, icon + message + optional action; auto-hide 4 s; pause on hover/focus; dismiss button 44 px; `role="status"` / `aria-live="polite"`; success green icon, error red icon |
| Inline alert | Full-width card with icon + title + text + optional action (e.g., error banners in editors, "Try Again") |
| Modal / dialog | Max width 480 px; background `--bg-card`; radius 16 px; title, message, actions right-aligned; focus trapped; Escape closes; focus returns to trigger; backdrop click closes only non-destructive dialogs (delete dialog closes on cancel only) |
| Tooltip | Dark elevated bg, 14 px, max 260 px width; appears on hover AND keyboard focus; Escape closes; never the only place for critical info |
| Progress bar | Track `--bg-subtle`, fill `--primary-500`, height 8 px, radius pill; label "4 of 9 done — 44%" always visible |
| Spinner / loading | 24–32 px ring; on buttons with label; page loading uses skeleton cards (no spinner-only full page) with `aria-busy="true"` |
| Loading captions | Analysis screen: spinner + caption text that changes every ~4 s; `aria-live="polite"` announces caption changes |
| Accordion (FAQ) | Native `<details>` or Bootstrap collapse; 48 px header; chevron rotates 150 ms |

### 5.8 Icons

- **Set:** Bootstrap Icons (fits Bootstrap 5, free, MIT). Use SVG or the icon font consistently.
- **Sizes:** 16 px inline with small text; 18 px in buttons; 20 px in inputs/sidebar; 24 px in cards/empty states; 32–40 px in hero/empty illustration.
- **Rules:** no emoji as icons; decorative icons `aria-hidden="true"`; icon-only buttons need `aria-label` and tooltip.
- **Common icons:** dashboard grid, plus-circle, folder, file-text, question-circle, person, gear, box-arrow-right, check-circle-fill, exclamation-triangle-fill, x-circle-fill, stars, copy, download, arrow-right, chevron-right, lock, search, three-dots (menu), trash, pencil, eye/eye-slash (password), x-lg (close).

### 5.9 Empty-state illustration style

Simple line icon (48–56 px) in a soft blue circle (`--primary-soft`), title (H4), one explanation line (secondary), one primary button and optional secondary link. No large raster images needed. Same pattern everywhere.

---

## 6. Motion

| Token | Duration | Use |
|---|---|---|
| `motion-fast` | 150 ms | Hover, focus, checkbox, chip |
| `motion-base` | 200 ms | Tabs, accordions, dropdowns, toasts |
| `motion-slow` | 300 ms | Page/section entrance, modal open |
| Easing | `ease-out` (enter), `ease-in` (exit) | Standard |
| Loading shimmer | 1.4 s loop | Skeletons only |

**Rules:**

- Animations must have meaning: show state change, loading, or hierarchy. No looping decorative background animation.
- Do not animate layout properties (width/height/top) except progress bar fill (allowed, 300 ms) and accordion via grid rows/opacity.
- No parallax, no bouncing, no page transitions that delay content.
- Respect `prefers-reduced-motion: reduce`: remove slides/scales/shimmer; keep instant state changes and opacity ≤ 100 ms.
- No animation may cause layout shift. Content must be visible without JavaScript for core text.

---

## 7. Responsive breakpoints

| Breakpoint | Width | Layout behaviour |
|---|---|---|
| XS (mobile) | < 576 px | Single column; sidebar hidden → drawer; 16 px page gutter; hero text 36 px; cards full width; primary buttons full width in forms and next-step bars; tabs horizontally scrollable; data tables become stacked cards; stepper shows compact dots + current step label; sticky bottom next-step bar allowed |
| SM | ≥ 576 px | 2-column stat cards; buttons auto width; still single main column |
| MD (tablet) | ≥ 768 px | 2-column grids for cards/role cards; landing "How it works" 3 columns; sidebar still drawer |
| LG (laptop) | ≥ 992 px | Sidebar fixed 248 px; results two-column (request + findings); brief editor with outline; landing hero two columns |
| XL | ≥ 1200 px | Max content 1200 px; more breathing room; dashboard cards 4 across |
| XXL | ≥ 1400 px | Same max width; extra space goes to margins |

**Rules:** mobile-first CSS; no horizontal scroll at any width 360–1440; test text at 200% browser zoom; tap targets ≥ 44×44 px with ≥ 8 px spacing; viewport meta allows zoom (never `user-scalable=no`); hover-only actions are always paired with a visible/focus alternative (menus on click).

---

## 8. Accessibility checklist (WCAG 2.1 AA basics)

| Area | Requirement |
|---|---|
| Contrast | Text ≥ 4.5:1; large text ≥ 3:1; UI borders/icons ≥ 3:1; verified on final colours |
| Keyboard | Everything usable with Tab/Shift+Tab/Enter/Space/Escape/Arrows; logical focus order; visible focus ring on every control; skip-to-content link |
| Semantics | Real headings h1→h6 in order; one h1 per page; `nav`, `main`, `header`, `footer`, `button` (not clickable divs); landmark labels |
| Forms | Visible labels; `aria-describedby` for hints and errors; `aria-invalid`; error summary at top of long forms + error near field; input kept on error |
| Status and colour | Icon + text with every status; highlights have non-colour cue (border/underline); charts have labels |
| Images and icons | Meaningful images have alt text; decorative images and icons `aria-hidden`; icon-only buttons have accessible names |
| Motion | `prefers-reduced-motion` respected; no flashing over 3 times per second |
| Dynamic content | Toasts `role="status"`/`aria-live="polite"`; analysis captions announced; modal focus trap + return focus |
| Overlays | Escape closes menus/modals/tooltips; focus not hidden behind sticky bars |
| Zoom / reflow | Usable at 200% zoom and 320 px width without 2D scrolling |
| Language | `<html lang="en">`; plain language; abbreviations explained |

---

## 9. Figma setup guide (for Phase 2)

| Step | Instruction |
|---|---|
| File structure | Pages: `00 Cover`, `01 Design Tokens`, `02 Components`, `03 Landing`, `04 App Desktop (1440)`, `05 App Tablet (768)`, `06 App Mobile (390)`, `07 Prototype Flows` |
| Variables / styles | Create colour variables with the token names from Section 2 (Light is not needed — dark only). Create text styles matching Section 3. Create effect styles for shadows and focus ring. |
| Grid | 8 px layout grid (4 px for icon alignment); frames: 1440×900+ (desktop), 768×1024 (tablet), 390×844 (mobile); margins 24 / 24 / 16 |
| Components with variants | Button (primary/secondary/ghost/danger × default/hover/focus/disabled/loading), Input (default/focus/error/disabled), Textarea (with counter), Status badge (Confirmed/Unclear/Missing/TBC/AI), Priority chip (High/Medium/Low), Card (stat/result/question/empty), Sidebar item (default/hover/active), Stepper (done/current/locked), Toast (success/error), Modal, Tabs, Project row, Checklist item (work/pending/done) |
| Prototype | Connect the main flows: Landing → Signup → Dashboard → New Analysis → Loading → Results → Questions → Brief → Checklist → PDF toast; plus error paths (validation error, analysis failed, delete confirm). Use Smart Animate only for 150–300 ms moves. |
| Plugins | Stark or Contrast (check contrast), Iconify (Bootstrap Icons set), Autoflow (flow arrows for presentation only), Content Reel (sample text) — optional |
| Screens required for submission | Landing (desktop + mobile), Dashboard, New Analysis, Loading, Results, Questions, Brief Editor, Checklist, My Projects, Project Details, Help, Login, Signup (with role cards), error/empty states sheet |
| Review | Run the checklist in Section 8 against every frame before Phase 4 starts |

**Visual references (for mood only, do not copy):** Linear (dark sidebar + crisp type), Vercel dashboard (borders and calm surfaces), Stripe docs dark panels, Raycast settings (restrained dark accents). State in the Figma cover: "Modern Dark SaaS — Deep Navy + Electric Blue".

---

## 10. Design QA checklist (used in Phase 2, 4, 21)

- [ ] Contrast verified for every text/background pair in use
- [ ] Only one filled blue primary button per screen
- [ ] Status always icon + word; no colour-only meaning
- [ ] All interactive targets ≥ 44×44 px
- [ ] Visible focus ring on all controls; keyboard path tested
- [ ] Empty, loading, error, success states designed for every data page
- [ ] Forms: visible labels, helper text, inline errors, entered text kept
- [ ] No horizontal scroll at 360, 768, 992, 1440 px
- [ ] Reduced-motion behaviour defined
- [ ] Plain-English labels, 12th-grade reading level
- [ ] No emoji icons; consistent Bootstrap Icons
- [ ] Anti-patterns avoided (no neon glow, no heavy gradients, no overuse of purple)
