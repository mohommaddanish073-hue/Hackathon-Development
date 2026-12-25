# CLARUS — Phase 2: Responsive Design and Accessibility Guidelines

**Deliverables:** 19. Responsive design guidelines (Desktop, Tablet, Mobile) · Design quality requirements (Section 13)
**Phase:** 2 — UI/UX Design
**Status:** Draft. Design specification only. No application code.
**Skills used:** `ui-ux-pro-max` (mobile-first, 44 px targets, contrast, focus, reflow, reduced motion, forms, charts/data, empty/loading/error states), Phase 1 File 08 (accessibility checklist, breakpoints).

---

## 1. Strategy

- **Mobile-first thinking:** design the smallest screen first, then add columns and richer motion. Every page must be usable at 320 px wide with no horizontal page scroll.
- **Desktop-first content:** the workspace is built for a 1440 px laptop, but no feature is desktop-only except pointer-following mascot behaviour (decorative only).
- **Progressive enhancement:** core content, forms and navigation work without JavaScript. JavaScript adds the hero animation, mascot tracking, copy buttons, filters, autosave and modals (with server fallbacks where needed).
- **Touch and keyboard are equal citizens:** every action that works with a mouse works with touch and keyboard.
- **One layout, three sizes:** the same components reflow; we do not build separate mobile pages.

---

## 2. Breakpoints and layout

| Name | Width | Container | Sidebar | Type scale | Navigation |
|---|---|---|---|---|---|
| `xs` | 0–575 px (test at 320, 360, 390) | 100% − 32 px (16 px gutters) | Off-canvas drawer | Hero 40 px; H1 30 px; H2 24 px; body 16 px | Public: right drawer; App: left drawer + top bar |
| `sm` | ≥576 px | 100% − 48 px | Drawer | Same as xs | Same |
| `md` | ≥768 px | 720 px | Drawer | Hero 48–52 px; H1 34 px; H2 28 px | Same |
| `lg` | ≥992 px | 960 px | Fixed 248 px | Hero 56 px; H1 38 px; H2 32 px | Full public nav (≥992); app sidebar fixed (≥992) |
| `xl` | ≥1200 px | 1200 px (landing 1240 px) | Fixed 248 px | Hero 64 px; H1 40 px | Full nav |
| `xxl` | ≥1400 px | Same max widths, centered | Fixed 248 px | Same | Same |

**Grid:** Bootstrap 5 12-column grid; gutter 24 px desktop / 16 px mobile. App content column max 1120 px (checklist 1000 px, questions 920 px, brief paper 760 px).

**Rules:** no fixed pixel widths on containers; no `100vw` widths that cause horizontal scroll; long words and URLs wrap (`overflow-wrap: anywhere` on quotes); code/quotes wrap; tables become lists below 768 px; images/SVG scale with max-width 100%.

---

## 3. Page layout matrix (summary)

Details for each page are in Files 05–08.

| Page | Desktop (≥1200) | Tablet (768–1199) | Mobile (<768) |
|---|---|---|---|
| **Landing** | Full nav; hero 2 cols 54/46 with full story; 2-col problem/solution; 4-col how-it-works; 3×2 features; 2 role cards; 40/60 demo; centered final CTA | Full nav ≥992; hero 2 cols ≥992, stacked 768–991; how-it-works 2×2; features 2 cols; demo stacked 768–991 | Logo + hamburger; hero stacked with simplified fade; all sections single column; demo tabs scroll horizontally; full-width CTAs |
| **Login** | Centered 440 px card; minimal bar | Centered 440 px | Full-width card (16 px gutters); full-width buttons |
| **Signup** | Centered 480 px card; step 1 of 2 | Centered 480 px | Full-width card; 16 px inputs; strength meter full width |
| **Onboarding** | 760 px column; Clu right of H1; 2 goal cards side by side | 2 cards side by side (tighter) | Clu 96 px above H1; cards stacked; Continue full width |
| **Dashboard** | Sidebar fixed; greeting + primary; 4 stat cards; 2/3 + 1/3 grid | Sidebar drawer (<992) or fixed (992+); stats 2×2; stacked main | Drawer; 2×2 stats; stacked; full-width primary; empty state with Clu 80 px |
| **New Analysis** | Form 62% + sticky helper 38%; title/type 2 cols; textarea 300 px | 60/40 columns; helper sticky | Single column; helper after form; textarea 240 px; primary full width |
| **Analysis Loading** | Focused page, 640 px card, Clu 120 px, 5 stage rows | 600 px card | Full-width card, Clu 88–96 px, rows 44 px, progress full width |
| **Analysis Results** | Stepper; winner: request 5/12 sticky + results 7/12; 5 filter tiles; result cards | Same 2 cols tighter; tiles wrap | Request becomes accordion above results; tiles 2×2 + Questions row; cards full width; sticky bottom next-step primary; stepper scrolls horizontally |
| **Clarification Questions** | List max 920 px; filters + select controls; card actions right; bottom bar | Full width; card actions right | Card actions move under content; filters scroll; "Copy" + primary in sticky bottom bar |
| **Brief Editor** | Outline 220 px sticky + paper 760 px; header actions inline; bottom bar | Outline → horizontal jump chips; paper full width; actions wrap | Single column; jump list `<details>`; paper padding 20; secondary actions row; sticky bottom primary |
| **Checklist** | List max 1000 px; progress card; 5-col rows; pending group; bottom bar | 4-col rows with chips wrapped; full width | Stacked cards; checkbox + title, chips row; sticky bottom primary; Copy Brief row above |
| **My Projects / My Briefs** | Search + filters; 4-col list rows; Open + menu | Same, dates shorter | Search full width; filters scroll; rows become cards with Open + menu; primary full width |
| **Project Details** | Header + stepper; latest 2/3 + steps 1/3; request; history list | Same 2 cols; history rows | Single column; header wraps; history rows become stacked cards; Edit Request full width |
| **Help Centre** | ToC 220 sticky + content 760; 3 status cards; FAQ | ToC → "On this page" details; content full width | Single column; `<details>` ToC; status cards stacked; quick-jump chips scroll |
| **Profile & Settings** | Summary 300 px + content 640 px; tabs | 260 px + content | Compact summary → tabs (2 equal) → content; modals as bottom sheets |
| **Error pages** | Centered 520 px card | Centered | Full-width card; buttons full width |

---

## 4. Responsive component behaviour

### 4.1 Navigation

- **Public nav:** full links at ≥992 px; hamburger + right drawer below. Drawer width `min(320px, 86vw)`; links 48 px; body scroll locks; focus trap; Esc closes; backdrop click closes.
- **App sidebar:** fixed 248 px at ≥992 px; left drawer below (`min(280px, 84vw)`), same trap/Esc/focus rules.
- **Top bar:** hamburger appears <992 px; breadcrumb truncates with a tooltip; Help icon stays 44 px; avatar 44 px hit target.
- **Stepper:** horizontal scroll with snap below 768 px; current step scrolled into view on load; 44 px targets; connector lines stay 2 px.
- **Tabs/filter chips:** wrap on desktop; horizontal scroll with no page overflow on mobile; counts stay attached to their labels.

### 4.2 Lists and tables

- No horizontal-scrolling data tables on mobile. Project lists, analysis history, questions and checklist rows become stacked cards or rows below 768 px.
- Each row keeps all essential data: title, status, date/counts, actions.
- Long titles wrap; quotes wrap; no truncation of question text, result text or TBC reasons. Preview lines may truncate to one line with a `title` tooltip.

### 4.3 Forms

- Single column on mobile; 16 px text in inputs/textareas (prevents iOS zoom); 48 px tall inputs; labels above; helpers/errors below.
- Primary buttons full width on mobile form pages (Login, Signup, Onboarding, New Analysis, Brief, Checklist, Profile/Settings).
- Two-column field rows (title/type) become stacked <768 px.
- Modals with forms become bottom sheets (max-height 90vh, internal scroll, sticky action row).
- Character counters wrap below the textarea and never overlap the resize handle.

### 4.4 Overlays and sticky bars

- Sticky bottom bars (next step, mobile primary actions) use `position: sticky; bottom: 0` inside main with solid background + top border + `padding-bottom: max(12px, env(safe-area-inset-bottom))`; main gets 96 px bottom padding so content and focused controls are not hidden.
- Mobile bottom sheets (modals) have a visible drag handle (decorative) and a 44 px close button; swipe-to-dismiss is not required (avoid gesture-only actions).
- Toasts: top-centre on mobile, bottom-right on desktop; max-width `calc(100vw − 32px)`.
- Tooltips: on touch, open on focus/press; never the only place for critical information.

### 4.5 Mascot and hero on small screens

- No cursor tracking, head tilt, blinking loop or float on touch devices (`hover: none`, `pointer: coarse`).
- Hero visual: simplified 3-state opacity crossfade (2.5 s) or static final frame under reduced motion.
- Clu sizes: hero 120–140 px, loading 88–96 px, empty states 72–80 px; never below 72 px.

---

## 5. Touch and interaction targets

| Element | Minimum |
|---|---|
| All buttons, links used as actions, icon buttons, tabs, checkboxes, radio cards, menu items | 44 × 44 px hit area |
| Spacing between adjacent targets | ≥ 8 px |
| Form controls | 48 px tall |
| Sticky bottom primary | 48–52 px tall, full width |
| Dismiss (toast, modal close, hint close) | 44 × 44 px |
| Checkbox visual | 20–24 px, hit area 44 px |
| FAQ summary / accordion | 48 px tall |
| Stepper items | 44 px hit area, horizontal scroll |
| Search clear button | 44 × 44 px |

**Hover is never required.** Menus open on click/tap; tooltips also show on focus; row actions are visible buttons, not hover-only icons (the overflow menu is always visible).

---

## 6. Typography and reflow

- Base body 16 px; never below 14 px for body text; 13 px captions; 12 px badges/overlines only.
- Line length 60–75 characters for reading content.
- No text in images (except the logo); all labels are real text.
- At 200% browser zoom and at 320 px width: no clipped text, no overlapping controls, no 2D scrolling; page reflows to a single column.
- `text-wrap: balance` on headings where supported; long headings wrap naturally.
- Do not disable zoom (`user-scalable=no` is forbidden); viewport meta allows zoom.
- Fonts swap with fallback stack so headings do not jump (define line-height/letter-spacing tokens).

---

## 7. Reduced motion

Under `prefers-reduced-motion: reduce`:

| Element | Behaviour |
|---|---|
| Page content | Visible immediately; no entrance fades, no reveals, no stagger |
| Hero | Final frame immediately (brief + 3 status chips); no replay button; headline underline static |
| Mascot | Static neutral/gentle SVG; no tracking, blink, tilt, float, bob, celebrate or bead pop |
| Buttons/cards | Colour changes only; no lift, scale or press movement |
| Loading | Static ring/dot; text still says "Analysing…" / "Saving…"; no bar sweep; stage changes swap instantly |
| Results reveal | Instant; no count-up; highlight scroll jumps instantly |
| Modals/drawers/dropdowns/toasts | Appear/disappear instantly (no slide/scale) |
| Smooth scroll | Disabled (instant jumps); anchor targets still land below sticky bars |
| Progress bar | Updates instantly |
| Skeleton | Static blocks; no shimmer |

**Implementation rule (Phase 4+):** one global media query that sets animation/transition durations to near-zero and `scroll-behavior: auto`; plus JavaScript checks `window.matchMedia('(prefers-reduced-motion: reduce)').matches` before starting the hero story, mascot loop, scroll reveals and count-ups. Listen for changes to the media query and stop/start accordingly.

---

## 8. Accessibility standard and checklist (WCAG 2.1 AA basics)

### 8.1 Perceivable

- [ ] Text contrast ≥ 4.5:1; large text ≥ 3:1; UI boundaries/icons ≥ 3:1 (verified in File 02, Section 2.8).
- [ ] Status is never colour-only: icon + word + colour everywhere (badges, chips, checklist, progress).
- [ ] The request highlight has an underline; the current stepper step has a ring/label, not just colour.
- [ ] Decorative images/icons `aria-hidden="true"`; meaningful icons have text labels.
- [ ] Mascot is decorative (`aria-hidden`) and never the only carrier of information.
- [ ] Text reflows at 200% zoom and 320 px width without 2D scrolling.
- [ ] Page zoom is not disabled; no flashing > 3 times/second.

### 8.2 Operable

- [ ] Every interactive element is keyboard reachable and operable (Tab, Shift+Tab, Enter, Space, Esc, arrows where relevant).
- [ ] Focus order follows the visual order; skip link is first (public and app layouts).
- [ ] Visible focus ring on every control (`:focus-visible`; never `outline: none` without a replacement).
- [ ] Sticky header/bottom bars do not cover the focused element; `scroll-padding-top: 88px`, bottom padding 96 px on pages with sticky bars.
- [ ] Modals/drawers trap focus, close on Esc (except destructive confirms), and return focus to the trigger.
- [ ] Menus close on Esc/outside click; focus returns to the trigger.
- [ ] Hover-only actions do not exist; every action has a click/tap/focus path.
- [ ] Touch targets ≥ 44 × 44 px with 8 px spacing.
- [ ] Timeouts: no session timeout invented in the UI; if the server session expires on save, an inline alert explains and links to Login with `next`.
- [ ] Anchors and deep links work; browser back works.

### 8.3 Understandable

- [ ] Page `<html lang="en">`; consistent navigation and labels (File 09 dictionary).
- [ ] Every form field has a visible label; helper text before errors; errors near the field; `aria-invalid` + `aria-describedby`; entered values kept; error summary `role="alert"` at the top of long forms.
- [ ] Buttons say what happens next (no "Submit", "Go", "OK").
- [ ] Error messages say what happened and what to do next, in plain words; no technical text.
- [ ] Required fields are marked and explained; optional fields say "(optional)".
- [ ] Status meanings are explained where they appear (tooltips + Help Centre + onboarding hint).
- [ ] No unexpected context changes on focus or input.

### 8.4 Robust

- [ ] Real semantic HTML: `<nav>`, `<main>`, `<header>`, `<footer>`, `<section>` with labelled headings, `<button>`, `<a>`, `<form>`, `<label>`, `<details>`, lists, `<time>`.
- [ ] Heading order h1 → h2 → h3; one h1 per page.
- [ ] ARIA used only where native semantics are not enough, and correctly (see Section 9).
- [ ] Live regions for toasts, filter counts, stage changes, autosave status, copy results.
- [ ] Tested with keyboard only, a screen reader (NVDA/VoiceOver basic pass), 200% zoom, reduced motion, mobile touch, and browser zoom text-only mode.

### 8.5 ARIA pattern table

| Component | Native element | ARIA / attributes |
|---|---|---|
| Sidebar / main nav | `<nav>` | `aria-label="Workspace"` / `"Main"`; active item `aria-current="page"` |
| Breadcrumb | `<nav><ol>` | `aria-label="Breadcrumb"`; current item text (not a link) |
| Mobile hamburger | `<button>` | `aria-label="Open menu"`, `aria-expanded`, `aria-controls` |
| Stepper | `<nav><ol>` | `aria-label="Project steps"`; current `aria-current="step"`; locked items text + tooltip description |
| Filter pills | `<button>` group | `aria-pressed`; group `role="group" aria-label="Filter results"`; live region for counts |
| Profile/Settings tabs | `<a>` links | `aria-current="page"` |
| Form fields | `<label>` + `<input>` | `for`/`id`; `aria-describedby` for helper + error; `aria-invalid="true"` on error |
| Radio cards | `<fieldset><legend>` + `<input type="radio">` | Radio group native; card is `<label>`; `:focus-visible` ring on the card |
| Terms checkbox | `<input type="checkbox">` + `<label>` | Required; error linked + `aria-invalid` |
| Password toggle | `<button type="button">` | `aria-label="Show password"` / `"Hide password"`, `aria-pressed` |
| Character counter | `<div role="status">` (thresholds only) | `aria-live="polite"` |
| Modal | `role="dialog"` | `aria-modal="true"`, `aria-labelledby` (title), `aria-describedby` (body); focus trap + return |
| Overflow menu | `<button>` + menu | `aria-haspopup="menu"`, `aria-expanded`; menu `role="menu"`, items `role="menuitem"`; arrow keys |
| Toast | `<div role="status">` / `role="alert"` | `aria-live="polite"` (success/info) or assertive (errors); dismiss button labelled |
| Inline alert | `<div role="alert">` (errors) / `role="status"` (info) | Focusable summary for form errors (`tabindex="-1"`) |
| Tooltip | Trigger `<button>`/link | `aria-describedby` pointing to tooltip; shows on focus; Esc closes |
| Progress bar | `<div role="progressbar">` | `aria-valuemin`, `aria-valuemax`, `aria-valuenow`, `aria-valuetext`; indeterminate variant has no `aria-valuenow` |
| Loading stages | `<ol>` + `<div role="status">` | `aria-busy="true"` on container; polite stage announcements; no focusable controls while running |
| Accordion | `<details><summary>` | Native; no extra ARIA needed |
| Result quote highlight | `<mark>` | Live region announces "Quote highlighted in the original request." |
| Checklist toggle | `<input type="checkbox">` | `aria-labelledby` to task title; polite announcement of progress; revert on error |
| Autosave status | `<span role="status">` | `aria-live="polite"` |
| Offline banner | `<div role="status">` | Announced once on appear |
| Copy fallback | Modal + `<textarea readonly>` | Labelled textarea; auto-select; focus trap |
| Mascot | `<svg>` in wrapper | Wrapper `aria-hidden="true"`; no informative text inside |

---

## 9. Plain language and content rules

- Write for grade 8–10; never above grade 12 (D-19 ceiling).
- Short sentences. One idea per sentence. Active voice. Use "you" and "we".
- Explain terms the first time: "Unclear (needs more detail)", "TBC (to be confirmed)".
- Avoid: "ambiguous", "entity", "specification item", "leverage", "seamless", "revolutionary", "magic".
- Error copy: what happened + what to do next + keep it calm ("We could not finish the analysis. Your request is saved. Try again.").
- No claims we cannot prove: no "guaranteed scope", no "legally binding", no response-time promises, no fake accuracy percentages.
- Empty states: short title + one line + one action.
- Numbers: use digits for counts, dates and limits ("30–5,000 characters", "9 questions").
- Button labels: sentence case, action verb first ("Generate Project Brief", "Export Brief as PDF").
- English only (D-11). No RTL support needed in the MVP (not approved).
- Reading-level check: spot-check each page's main copy with a readability tool in Phase 4/21.

---

## 10. Performance and implementation budgets (for later phases)

| Area | Budget / rule |
|---|---|
| Fonts | Google Fonts Inter (400, 500, 600) + Manrope (600, 700, 800) with `display=swap`; preconnect; fallback stack; no extra weights; consider self-hosting in Phase 22 if Google Fonts is blocked. |
| Icons | Bootstrap Icons via font CSS or inline SVG; only used icons; no icon library JS. |
| Mascot | SVG ≤ 6 KB gzipped; JS module ≤ 3 KB gzipped; one rAF loop; pauses off-screen/hidden tab. |
| Hero | CSS transitions/keyframes + small JS ≤ 2 KB gzipped; no animation library. |
| Images | Avoid raster images. If any are added (social card, presentation), use WebP/AVIF + width/height + lazy loading below the fold. |
| Landing LCP | Under 2.5 s on a demo network; hero text is HTML, not an image. |
| CLS | Under 0.1; reserve space for fonts, hero panel, spinners, toasts; no layout-shifting animation. |
| JS total | Keep page JS small: Bootstrap bundle (if used) + mascot + hero + copy/autosave helpers; no React/Vue/GSAP/Lottie. |
| CSS | One custom stylesheet with tokens in `:root` + Bootstrap; no unused Bootstrap components if using a custom build. |
| Caching | Static assets cached; HTML not cached for logged-in pages. |
| Third-party | No analytics, ads, chat widgets or tracking pixels in the MVP. |

---

## 11. Browser and device support

- Latest two versions of Chrome, Edge, Firefox and Safari (desktop).
- iOS Safari 15+ (iPhone), Android Chrome (recent).
- Responsive test widths: 320, 360, 390, 430, 768, 1024, 1280, 1440, 1920 px.
- Test with keyboard only, screen reader basic pass, 200% zoom, reduced motion, slow network, offline toggle.
- No support for Internet Explorer.

---

## 12. Final accessibility and responsiveness QA checklist

- [ ] No horizontal scroll at 320, 360, 390, 768, 1024, 1440 px on every page.
- [ ] 200% zoom reflows without clipping or overlap.
- [ ] Contrast verified for every text/background pair in use (File 02 table).
- [ ] Every status uses icon + word; no colour-only meaning.
- [ ] Every form field has a visible label, helper and inline error; values kept on error.
- [ ] Every interactive target is ≥ 44 × 44 px with ≥ 8 px spacing.
- [ ] Focus ring visible on every control; keyboard path works on all pages and flows.
- [ ] Modals/drawers trap focus, close on Esc (destructive confirms excepted), and return focus.
- [ ] Sticky bars never cover focused controls or the last lines of content.
- [ ] Empty, loading, error and success states exist for every data page.
- [ ] Reduced motion removes transforms, blinks, floats, reveals, smooth scroll and bar sweeps; content is visible immediately.
- [ ] No cursor tracking on touch devices; mascot never blocks content.
- [ ] Loading screen never shows fake percentages or early stage ticks.
- [ ] Long quotes, titles and TBC reasons wrap; nothing essential is truncated.
- [ ] Toasts/live regions announce actions and errors.
- [ ] Plain-English pass on every page; no jargon without explanation.
- [ ] No emoji as icons; Bootstrap Icons only.
- [ ] No marketplace links or pages.

Next: **File 12 — Figma Organisation and Handoff**; then **File 00 — Index, Conflict Register, Final Review and Phase 2 Approval Checklist**.
