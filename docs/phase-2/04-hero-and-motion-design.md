# CLARUS — Phase 2: Hero Animation and Complete Motion Design

**Deliverables:** 17. Hero animation specification · 18. Complete motion design document
**Phase:** 2 — UI/UX Design
**Skill check (`ui-ux-pro-max`):** timing fits context, motion has meaning, no layout-shifting animation, short interaction feedback, reduced-motion support.
**Status:** Draft. Design specification only. No application code.

---

## 1. Motion principles

1. **Explain, do not decorate.** Every animation shows a state change, a relationship or a result. If it does neither, remove it.
2. **Short for actions, gentle for storytelling.** Hover/focus 150 ms; menus 200 ms; modals 300 ms; scroll reveal 450 ms; the hero story plays once over about 6.4 s.
3. **No delays.** A page never waits for an exit animation. Content is readable before any entrance animation starts.
4. **Only `transform` and `opacity`.** No animating width, height, top or left. The progress bar fill is the only width exception. No blur or filter animation.
5. **Quiet by default.** No looping background motion, no animated gradients, no parallax, no bouncing, no confetti.
6. **Honest loading.** No fake percentages. Progress stages tick only when the backend confirms them (or use one honest indeterminate state).
7. **Accessible by default.** Under `prefers-reduced-motion: reduce`, remove transforms, floats, blinks, reveals and smooth scrolling. Show the final state immediately.
8. **Pause off-screen.** Scroll reveals, the hero timeline, floating cards and mascot loops stop when off-screen or when the tab is hidden.

**Approved exception to the Phase 1 "no looping decorative animation" rule:** the hero visual may contain a **one-pass** story animation (not an endless loop) and very gentle floating on the three hero cards and mascot (paused off-screen, off on touch/reduced motion). Nothing else loops for decoration. This conflict is recorded in File 00.

---

## 2. Hero section animation

### 2.1 What it must explain in five seconds

A client message is unclear. CLARUS reads it, splits it into **Confirmed**, **Unclear** and **Missing** cards, and turns it into a clean **project brief**. The visual uses the real sample request from Phase 1:

> "I need a modern e-commerce website for my clothing business. Add payment options and complete it ASAP."

The visual is clearly labelled **Example** so nobody mistakes it for a live analysis.

### 2.2 Hero layout (desktop ≥992 px)

```
┌───────────────────────────────────────────────────────────────────────────────┐
│ Left column (≈54%)                          Right column (≈46%)              │
│                                                                               │
│  [overline] CLARITY BEFORE CREATIVITY        ┌─────────────────────────────┐  │
│  H1: Turn Unclear Project Requests           │ EXAMPLE · E-commerce request│  │
│      Into Clear Development Plans.           │                             │  │
│      ~~~~~~~~~~~~~~~~ (underline draw)        │  ┌───────────────────────┐  │  │
│                                              │  │ Client message        │  │  │
│  Supporting text (2 lines)                   │  │ "I need a modern ..." │  │  │
│                                              │  └───────────────────────┘  │  │
│  [ Analyse a Project → ]  ( See How It Works )│        │ scan beam        │  │  │
│                                              │  ┌────────┐┌────────┐       │  │  │
│  Small line: "Try the read-only sample below.│  │✓ Conf. ││! Unclear│      │  │  │
│  No account needed to look."                 │  └────────┘└────────┘       │  │  │
│                                              │   ┌────────┐   ╭───────╮     │  │  │
│                                              │   │✕ Miss. │   │  Clu  │     │  │  │
│                                              │   └────────┘   ╰───────╯     │  │  │
│                                              │ ┌─────────────────────────┐ │  │  │
│                                              │ │ Project brief  [TBC]    │ │  │  │
│                                              │ └─────────────────────────┘ │  │  │
│                                              │ [↻ Replay]                  │  │  │
│                                              └─────────────────────────────┘  │
└───────────────────────────────────────────────────────────────────────────────┘
```

**Panel specs:** width 100%, max 560 px, min-height 520 px, `radius/xl` 24 px, `surface/card` `#121A2A`, 1 px `border/subtle`, `shadow/raised`, static hero spotlight at the top, faint dot grid (24 px, `#263449` at 35% opacity, masked to fade out at the bottom). Padding 24 px. On tablet the panel sits below the text and scales to 480 px tall. On mobile it becomes a compact 320–358 px wide panel, 360 px tall, with simplified animation.

### 2.3 Desktop storyboard (plays once on load, 6.4 s total)

| Time | Scene | Elements and movement | Easing |
|---|---|---|---|
| 0.0–0.3 s | Panel ready | Panel is already visible (page scroll reveal handles entrance). "Example" chip and dot grid are visible. Clu is idle in the lower-right, looking at the message area. Replay button hidden. | — |
| 0.3–1.1 s | Message enters | Client message bubble fades in and moves from `translateX(-24px)` to 0. Bubble: `surface/elevated`, 1 px border, radius 16, max-width 340 px, padding 16. Label "Client message" in 12 px overline, then the sample text in 15 px. Clu's eyes move toward the bubble. | ease/out |
| 1.2–1.7 s | Read / scan | A 64 px wide translucent indigo beam (`linear-gradient(90deg, transparent, rgba(99,102,241,.28), transparent)`) sweeps across the bubble from left to right. The bubble border glows to `brand/500` (border colour only). A small caption under the bubble: "Reading the request…". No spinner, no fake percent. | ease/in-out |
| 1.7–2.5 s | Split into three cards | The bubble moves up 24 px and fades to 25% opacity. Three cards fade in and rise 12 px, staggered by 140 ms: **Confirmed** (green, top), **Unclear** (amber, middle), **Missing** (red, bottom). Each card: dark tinted background, status badge with icon + word, one short line, count chip. Clu looks at each card in turn (target moves top → middle → bottom). Caption: "What is clear, unclear and missing." | ease/out |
| 2.5–3.3 s | Hold | Three cards are readable. Small targets: Confirmed "E-commerce website" + count 2; Unclear "Payment options" + count 2; Missing "Deadline — ASAP has no date" + count 6. Clu's antenna bead pops once. | — |
| 3.3–4.3 s | Cards become a brief | The three cards move toward the brief card area and fade out (stagger 60 ms). The brief card fades in (`scale(0.98) → 1`) at the bottom/right, with a header "Project brief" and an "Example" chip, three section lines (Overview, Confirmed requirements, To be confirmed) and a TBC badge. Clu's expression changes to happy. | ease/out |
| 4.3–5.0 s | Settle | The brief card settles. Three mini status tabs slide to its left edge (Confirmed, Unclear, Missing) and stay as a visual legend. Clu celebrates for 600 ms (eye arcs, small bounce, bead pop). | ease/out / success |
| 5.0–6.4 s | Final state | Everything rests. Caption: "Result: a clear brief, with open items marked TBC." A `Replay` button (44 px, ghost with `bi-arrow-counterclockwise`) fades in at the bottom-left of the panel. After 6.4 s the story stops. Gentle float (±3 px, 6–7 s, alternate) begins on the three mini tabs only. Mascot idle float (±6 px, 6 s) begins. Clu tracks the pointer. | ease/in-out |

**Replay:** click/tap `Replay` → reset to 0.0 and play once. The button label stays "Replay" (not "Play"). Keyboard focusable, `aria-label="Replay the example animation"`. Under reduced motion, Replay is hidden.

### 2.4 Mobile storyboard (≤767 px, simplified)

- No scan beam, no horizontal slide, no particle or dot-grid movement, no head tilt.
- The panel plays a **three-state opacity crossfade**, once:
  1. 0.0–0.9 s: Client message visible.
  2. 0.9–1.7 s: Message fades out, three status cards fade in (stacked, 48–56 px tall each).
  3. 1.7–2.5 s: Cards fade out, brief card fades in with the three status chips in a row.
- After 2.5 s, the final state stays. No replay button on mobile (saves space); the final state contains all the information.
- Clu is static (no pointer tracking). The gentle float is off.
- Under reduced motion: only the final brief card + three status chips are shown immediately.

### 2.5 Hero text and CTA animation

| Element | Behaviour | Duration | Delay | Easing | Reduced motion |
|---|---|---|---|---|---|
| Overline + H1 | Fade in and rise 12 px | 450 ms | 0 ms | ease/out | Instant, visible |
| Headline highlight | A 3 px underline in the logo gradient draws left → right under the words "Clear Development Plans", then stays | 600 ms | 450 ms | ease/out | Static underline, no draw |
| Supporting text | Fade in, rise 12 px | 400 ms | 180 ms | ease/out | Instant |
| CTA row | Fade in, rise 8 px | 350 ms | 300 ms | ease/out | Instant |
| Small trust line | Fade in | 300 ms | 420 ms | ease/out | Instant |
| Hero panel | Fade in, scale 0.985 → 1 | 500 ms | 120 ms | ease/out | Instant, final state |
| Story timeline | See 2.3 | 6.4 s | 300 ms | — | Final frame only |
| Mascot pointer tracking | Starts after 800 ms | — | 800 ms | — | Off |

The H1 text is real HTML text. The underline is a decorative `<span>`/SVG line with `aria-hidden="true"`. No text is hidden until animated in: set the base state visible, and add the animation class only when JavaScript runs and motion is allowed.

### 2.6 Hero visual copy and content

| Element | Copy |
|---|---|
| Panel chip | `EXAMPLE · E-commerce request` |
| Message label | Client message |
| Message | "I need a modern e-commerce website for my clothing business. Add payment options and complete it ASAP." |
| Confirmed card | Badge: Confirmed · "E-commerce website" · count chip "2 confirmed" |
| Unclear card | Badge: Unclear · "Payment options" · count chip "2 unclear" |
| Missing card | Badge: Missing · "Exact deadline" · count chip "6 missing" |
| Brief card | Header "Project brief" · rows: "Overview", "Confirmed requirements (2)", "To be confirmed (6)" · TBC chip |
| Captions | "Reading the request…" → "What is clear, unclear and missing." → "Result: a clear brief, with open items marked TBC." |
| Screen-reader description | "Example: a client request is analysed into confirmed, unclear and missing items, then turned into a project brief." |

### 2.7 Hero implementation plan (later phase, no code now)

- One wrapper with `data-hero-stage` and state attribute `data-hero-step="0…5"`; CSS transitions per element keyed off the step; a small script advances steps with timers (not a heavy timeline library).
- Use `setTimeout` only for step order; all visual motion is CSS transitions/keyframes.
- Pause when the hero is off-screen (IntersectionObserver) or the tab is hidden.
- The final state must be the DOM default so no-JS and reduced-motion users see it without scripts.
- No animation library. Total new JS for the hero: under 2 KB gzipped.
- The Replay button resets the step to 0, forces one reflow, then plays again. Rapid clicks restart cleanly from 0.

---

## 3. Scroll animations

| Item | Rule |
|---|---|
| Trigger | IntersectionObserver at 15% visibility, threshold 0.15, rootMargin `0px 0px -8% 0px` |
| Behaviour | Fade in (`opacity 0 → 1`) and move up 12 px (`translateY(12px) → 0`) |
| Duration | 450 ms, ease/out |
| Stagger | Card grids: 70 ms between children, maximum 4 items (last item starts at 210 ms). Never exceed 500 ms total. |
| Replay | Once per page load. Do not re-animate when scrolling back up. |
| What reveals | Landing sections (Problem/Solution, How It Works steps, Features cards, user path cards, demo, final CTA). Not used in the app workspace; app pages are visible immediately. |
| Timeline line | The 4-step "How It Works" connector line draws left → right over 600 ms when the section enters, once. Steps fade in with a 90 ms stagger. |
| Parallax | None. No background movement tied to scroll. |
| No-JS / reduced motion | Elements are visible by default; the reveal class is added only when JS + motion are allowed. Reduced motion: instant, no translate. |
| Performance | Use `transform` and `opacity` only; `will-change` only while the element is about to enter (removed after). Do not observe more than 30 elements. |

---

## 4. Button interactions

| State | Visual change | Motion |
|---|---|---|
| Default | Primary fill `brand/600` `#4F46E5`, white text, radius 12, min-height 44 px (48 px for hero/form main actions) | — |
| Hover | Primary → `brand/700` `#4338CA`; secondary → `surface/elevated` + border `brand/500`; ghost → `surface/elevated`; danger → `#2B1517` bg | Background/colour 150 ms ease/standard; translateY(-1 px) 150 ms ease/out (primary/secondary only) |
| Active (pressed) | Darker fill: primary `brand/800`; scale 0.99; translateY back to 0 | 100 ms ease/out |
| Focus-visible | 2 px offset ring `#080B14` + 2 px `#818CF8` ring | Instant |
| Disabled | Opacity 0.5, `cursor: not-allowed`, tooltip/helper explains why (e.g., "Add at least 30 characters to continue") | No motion |
| Loading | Spinner replaces the leading icon, label changes ("Analysing…", "Saving…", "Preparing PDF…"), button width stays fixed, `aria-busy="true"`, disabled | Spinner rotates 0.8 s linear infinite |
| Success (brief moment) | Small check replaces the icon for 1.2 s, then reverts | 200 ms ease/out |

**Rules:** no ripple, no bounce, no glow. Icon buttons use the same hover treatment on a 44 × 44 px square. Hover movement is at most 1 px.

---

## 5. Card interactions

| Card type | Hover / focus | Motion |
|---|---|---|
| Landing role card (interactive) | Border `border/strong` or `brand/500` at 40%, card lifts 2 px, shadow `shadow/raised`; CTA arrow moves right 3 px | 150 ms ease/out, translateY(-2 px) |
| Landing feature card (static info) | No lift, pointer default; border highlight only if hovered | 150 ms colour/border only |
| Stat card (dashboard, clickable) | Border `brand/500`, no lift | 150 ms colour/border only |
| Project row (list) | Background `surface/elevated`; title → `brand/300` | 150 ms |
| Result / question card | Border `border/strong` only; no lift (dense reading area) | 150 ms |
| Checklist row | Background `surface/elevated` on hover; checkbox tick 200 ms; row does not move | 150 ms |
| Demo sample tab | Background/border change; content crossfades | 200 ms |
| Auth card | No hover | — |

Hover effects never change the card's size or push neighbouring content. A 1–2 px transform is used only on marketing cards and is removed under reduced motion.

---

## 6. Overlays and feedback

| Component | Enter | Exit | Notes |
|---|---|---|---|
| Dropdown / avatar menu | Opacity 0 → 1, translateY(-4 px) → 0, 150 ms ease/out | Opacity → 0, 100 ms | Closes on outside click, Escape, or focus leaving |
| Tooltip | Opacity 0 → 1, 100 ms ease/out, 150 ms delay on hover (0 ms on focus) | 80 ms | Arrow 6 px; max width 260 px |
| Modal | Backdrop fade 200 ms; dialog opacity + scale 0.97 → 1, 200 ms ease/out | 150 ms fade, then close | Focus trap; Escape closes; focus returns to trigger |
| Mobile drawer (sidebar) | Slide in from left 260 px → 0, 250 ms ease/out; backdrop fade 200 ms | 200 ms ease/in | Focus trap; body scroll locks |
| Toast | Slide up 8 px + fade, 200 ms ease/out | Fade 150 ms | Auto-hide 4 s; pause on hover/focus; dismiss button |
| Tabs / filters | Active pill background switches 150 ms; panel content crossfades 150 ms | — | No sliding underline across long distances |
| Accordion (FAQ, Low priority questions) | Chevron rotates 180°, 150 ms; content opens with opacity + grid-rows transition, 200 ms ease/out | 150 ms | Use `<details>` or collapse; never animate height with JS |
| Checklist checkbox | Tick path draw 200 ms ease/out; box border → green, background tint; row background fades green 3% | 150 ms | Reverts on save failure with an error toast |
| Progress bar | Fill width transitions 300 ms ease/out when the value changes | — | Label text changes with the value |
| Skeleton shimmer | Background gradient sweep, 1.4 s linear infinite | — | Only while loading; removed reduced motion → static skeleton |
| Copy button | Icon swaps to check for 1.5 s, toast | 150 ms | `aria-live` toast announces |
| Stepper change | Circle colour/icon 150 ms; connector fill 300 ms; current ring scales in 150 ms | — | No moving focus |
| Offline banner | Slides down 8 px + fade, 200 ms | 200 ms | Stays until online |

---

## 7. Page transitions and navigation

- **Default: none.** Django templates load new pages normally. No fade-out, no loading bar, no transition screen. Navigation feels instant.
- **App content fade (optional):** a 120 ms opacity fade-in on `<main>` after a new page paints. It starts at opacity 0.001 only when JS adds a class; no-JS users see content at once. No transform, no delay, no waiting for the fade to finish before the page is interactive.
- **Browser back/forward:** pages render from cache normally. Filters that use URL parameters (P1) restore correctly; client-side tabs reset to "All" on reload (MVP).
- **Anchor links:** smooth scroll only for same-page landing links (`#how-it-works`, `#features`, `#demo`, `#for-clients`, `#for-freelancers`), 400 ms ease/out, with `scroll-margin-top: 88px` so the sticky nav does not cover the heading. Off under reduced motion (instant jump).
- **Focus after navigation:** full page load starts at the top; skip link is the first focusable element; after a modal closes, focus returns to the trigger; after filter changes, focus stays on the filter button and a live region announces the result count.
- **Streaming/staged loading is not a page transition.** The loading page is a real page (or a full-screen state) with its own content; it never shows fake progress.

---

## 8. AI analysis loading experience

### 8.1 Honest progress — two approved modes

The loading screen must never show fake percentages or mark a stage complete before the backend confirms it.

**Mode A — Real stage progress (preferred).**
- At each real pipeline stage, the backend updates a stage value on the `Analysis` record and `GET /analyses/<id>/status/` returns `{status, stage}`. The analysis still runs synchronously inside one request (D-13); no task queue is added. The loading page polls the status endpoint about every 800 ms.
- The stage list below maps 1:1 to Phase 1 pipeline stages. A stage becomes "done" only when the backend reports a later stage (or completion). The active stage shows a spinner ring, not a check.
- The progress bar shows **stage position** ("Stage 2 of 5") as a determinate bar filling 1/5 per confirmed stage — no percentage text. The `aria-valuetext` reads "Stage 2 of 5: Finding requirements".

**Mode B — Honest indeterminate fallback (if stage reporting is not built).**
- Show **one** indeterminate progress bar (a soft indigo highlight sliding across the track, 1.6 s ease-in-out loop). No "Stage X of Y", no ticks, no percentage.
- Show the single live caption "Analysing your request…" and the static line "This usually takes 10–30 seconds."
- The five stage names may appear as a **"What CLARUS is checking"** list with neutral icons (no check marks, no active highlight) so the user knows what is happening, but nothing claims to be complete.
- Do not animate the five rows as if they were current stages in this mode.

**Stage mapping:**

| UI stage label | Backend pipeline (Phase 1 File 05) | Detail line (active stage only) |
|---|---|---|
| 1. Reading your request | Stage 0 input checks + Stage A input processing (spaCy) | "Checking the text and its sentences." |
| 2. Finding requirements | Stage B requirement extraction (Gemini) + Pydantic check | "Pulling out features, dates and limits." |
| 3. Spotting unclear words | Stage C ambiguity detection (dictionary + context + Gemini flags) | "Looking for vague words like 'modern' and 'ASAP'." |
| 4. Checking missing details | Stage D classification + Stage E evidence check + Stage F gaps + Stage G contradictions | "Comparing the request with common project needs." |
| 5. Preparing questions and your brief | Stage H questions + Stage I brief/checklist draft + save | "Writing questions and a first brief draft." |

### 8.2 Loading screen design

- Full-height page (`min-height: 100vh`), background `surface/base` with the static hero spotlight at the top. No sidebar. Top-left: CLARUS logo (links to Dashboard). Top-right: small avatar (no menu needed, or a simple "Back to Dashboard" link after 30 s; not required).
- Centred card: max-width 640 px, `surface/card`, radius 24, border, padding 32–40 px. 
- Card top: project title (13 px, `text/secondary`, truncated) + "Analysing request" status chip (indigo dot + text, not a fake progress indicator).
- Clu: 120 px (desktop) / 96 px (mobile), thinking expression, no pointer tracking while thinking. Bobbing off.
- H1: "Building clarity from your request." (Manrope 700, 28–32 px).
- Stage list: 5 rows, each 48 px tall with a 28 px circle:
  - pending: hollow circle with number, `text/muted`.
  - active: indigo ring spinner (24 px) + bold label `text/primary` + detail line `text/secondary`.
  - done: green check circle + label `text/secondary`; no green flood.
  - Rows are not clickable.
- Progress: Mode A bar with 5 segments or a single bar + "Stage 2 of 5"; Mode B indeterminate bar. Height 8 px, radius pill.
- Below: "This usually takes 10–30 seconds. Keep this tab open." + "Your request is saved. If something fails, you can try again."
- Live region: stage changes announced politely ("Finding requirements. Stage 2 of 5."). Do not announce every spinner tick.
- Page load time: check first status after 500 ms, then every 800 ms; stop polling on completion/error or when the page unloads.

### 8.3 Loading timeline (example, Mode A)

| Time | What happens visually |
|---|---|
| 0 ms | Card + Clu visible; stage 1 pending until first poll returns `stage=1` |
| ~500 ms | Poll returns stage 1 → row 1 active (spinner), bar shows 0? No — bar advances when a stage is confirmed **done**. Active stage is not done. |
| Stage 2 begins | Row 1 turns green check; row 2 active; bar fills 1/5 (20% width, no % text); live region announces stage 2. |
| … | Same pattern for stages 3–5 |
| Analysis saved | Poll returns `completed`; all 5 rows green; bar 100%; Clu celebrates (900 ms); live region "Analysis complete. Opening your results."; the primary button "Open Results" appears for 500 ms, then redirect after 700 ms (immediate redirect under reduced motion, with the button visible as a fallback if redirect fails). |
| Error | Card content swaps to the error state (see 8.4). |

### 8.4 Loading error transition

- Replace the stage list with an inline error panel inside the same card:
  - Clu: concerned → neutral, no bounce.
  - Icon: `bi-exclamation-octagon` in a `#2B1517` circle.
  - H2: "We could not finish the analysis."
  - Text: "Your request is saved. Nothing was lost." + one plain sentence from the backend error category (never raw API text): e.g., "The AI service is busy right now." / "The AI service took too long to answer." / "We could not read the AI response safely."
  - Primary: **Try Again** → starts a new analysis from the same saved request.
  - Secondary: **Back to Projects**.
- Transition: error panel fades in 200 ms; no shake, no red flash.
- The retry creates a new `Analysis` row (Phase 1 FR-25) and returns to the loading state.

### 8.5 Loading accessibility

- Container: `aria-busy="true"` while running.
- Progress bar: `role="progressbar"`; Mode A has `aria-valuemin=1`, `aria-valuemax=5`, `aria-valuenow`, `aria-valuetext="Stage 2 of 5: Finding requirements"`. Mode B has no `aria-valuenow` and uses `aria-valuetext="Analysing your request"`.
- Stage caption container: `role="status"`, `aria-live="polite"`, `aria-atomic="true"`.
- Reduced motion: spinner becomes a static ring with a dot; Clu static; bar changes instantly; error/success swap instantly.
- No focusable elements inside the running state (prevents tabbing into a dead card). On error, focus moves to the error heading.

---

## 9. Results reveal and success feedback

### 9.1 Results page reveal (first load after analysis)

| Order | Element | Behaviour | Start | Duration |
|---|---|---|---|---|
| 1 | Page header + summary sentence | Fade in, no movement | 0 ms | 200 ms |
| 2 | Count tiles | Fade in + rise 8 px, stagger 50 ms | 60 ms | 300 ms |
| 3 | Original request panel | Fade in | 100 ms | 250 ms |
| 4 | Contradiction callout (if any) | Fade in + rise 8 px | 160 ms | 300 ms |
| 5 | Result cards | Fade in + rise 8 px, stagger 60 ms, cap at 6 cards (last starts ≤ 300 ms) | 220 ms | 300 ms |
| 6 | Vague words panel | Fade in | 300 ms | 250 ms |
| 7 | Next-step bar | Fade in, no movement | 350 ms | 250 ms |

- No count-up animation longer than 400 ms; under reduced motion, numbers appear final immediately.
- Focus lands on the page H1 after navigation. A live region announces: "Analysis complete. 2 confirmed, 2 unclear and 6 missing items."
- Filter change: panels crossfade 150 ms; no re-run of the reveal. Scroll position stays; a live region announces "Showing Unclear. 2 items."
- "View in request": the quote in the request panel gets the highlight `<mark>` and scrolls into view (400 ms smooth, instant under reduced motion). The highlight stays while the card has focus or until another quote is clicked. Add a 1 px underline so the highlight is not colour-only.
- **Success moment on loading → results:** check mark draws (300 ms) on the loading card, Clu celebrates (900 ms, once), then redirect. On the Results page itself, the small "Analysis complete" chip is static. No confetti, no large celebration on the data page.

### 9.2 Other success feedback

| Moment | Feedback |
|---|---|
| Signup complete | Onboarding page opens; no separate celebration |
| Onboarding goal selected | Card gets a check; Clu happy (500 ms); Continue enabled |
| Question copied | Toast "9 questions copied" (success icon) + copy icon swaps to check 1.5 s |
| Question marked resolved | Card border turns soft green, status chip "Resolved", small tick draw 200 ms; toast "Marked as resolved. You can reopen it any time." |
| Brief saved | Header status "Saved at 10:42" with a small check (no toast for autosave; toast only for a manual Save: "Brief saved.") |
| PDF downloaded | Button: spinner "Preparing PDF…" → toast "PDF downloaded." If the browser blocks the download, inline hint with retry/copy |
| Checklist item done | Checkbox tick + progress bar moves (300 ms); when the last item is done, the all-done card appears with Clu celebrating once (900 ms) |
| Checklist toggle fails | Checkbox reverts, error toast "Could not update this item. Check your connection and try again." |

---

## 10. Complete motion table

The table below is the single source for all animation in CLARUS. Durations are for desktop; mobile uses the listed behaviour. "RM" = reduced-motion behaviour.

| # | Animation | Location | Trigger | Behaviour | Duration | Easing | Repeat | Mobile behaviour | RM alternative |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Mascot eyes follow cursor | Hero, onboarding, loading (desktop), Help | Pointer move; fine pointer only | Pupils move inside eye boundary, clamped and smoothed; return after 2.5 s idle | Continuous; settles ~400 ms | Frame smoothing k=10 | While active | Off | Static eyes |
| 2 | Mascot blink | All mascot placements | Random timer 3.5–7 s | Eyes close to 0.08 scale and open; 12% double blink | 140 ms | ease/out + standard | Random, paused off-screen | Static or off | No blink |
| 3 | Mascot head tilt | Hero, onboarding, Help | Pointer move / input focus | Head rotates up to ±4°, bead lags | Continuous; settles ~500 ms | Frame smoothing k=6 | While active | Off | No tilt |
| 4 | Hero floating cards | Landing hero panel | After hero timeline ends, panel visible | Three mini status tabs float ±3 px; mascot floats ±6 px | 6–7 s per direction | ease/in-out | Alternate, paused off-screen | Off (static) | Off |
| 5 | Requirement transformation | Landing hero panel | Page load (after 0.3 s), once; Replay button | Message → scan → three status cards → brief, per Section 2.3 | 6.4 s total (scene beats 0.4–1.0 s) | ease/out, ease/in-out | Once, replayable | 3-step opacity crossfade, 2.5 s | Final state only |
| 6 | Scroll reveal | Landing sections | Section enters viewport (15%) | Fade + rise 12 px; stagger 70 ms; once | 450 ms | ease/out | Once per section | Same, shorter 8 px rise | Instant, visible |
| 7 | Button hover / active / loading | All buttons | Pointer hover, press, submit | Colour change, 1 px lift on hover, 0.99 press scale, spinner while waiting | 150 ms hover, 100 ms press, 800 ms spinner loop | ease/out / standard | State-based | No lift; press colour change only | Colour only, no movement |
| 8 | Card hover | Landing feature/role cards, stat cards, project rows | Hover / focus | Border highlight; marketing cards lift 2 px; data cards do not | 150 ms | ease/out | State-based | No lift (tap has active state) | Border/colour only |
| 9 | AI analysis loading | Analysis loading page | Submit | Mode A: stage rows tick only on real stage; spinner on active row; bar advances per confirmed stage. Mode B: indeterminate bar + static list | Row 150 ms; spinner 800 ms linear loop; bar 300 ms | ease/out | Spinner loop while running; stops on result | Same, smaller | Static spinner/dot; instant stage swap; no bar sweep |
| 10 | Result reveal | Analysis Results | First load after analysis | Ordered fade/rise by section; cards stagger 60 ms (max 6) | 200–300 ms per item; total ≤ 800 ms | ease/out | Once | Same, 8 px rise | Instant, no stagger |
| 11 | Success feedback | Loading→Results, checklist all done, onboarding select, copy, save | Real completion | Check draw, Clu celebrate, toast, small icon swap; no confetti | Check 300 ms; celebrate 900 ms; toast 4 s | ease/out; success for bounce | Once per event | Celebrate reduced bounce (2 px) | Static check/icon; instant; toast still shows |
| 12 | Page transition | All pages | Navigation | No exit animation. Optional 120 ms content fade-in after paint | 120 ms | ease/out | Once per load | Same | None |
| 13 | Hero headline highlight | Landing H1 | Page load | Underline draws left → right, then stays | 600 ms, delay 450 ms | ease/out | Once | Draw or static (same) | Static underline |
| 14 | Hero text/CTA entrance | Landing hero | Page load | Fade + rise 8–12 px, 80 ms stagger | 300–450 ms | ease/out | Once | Same, 8 px rise | Instant |
| 15 | Sticky nav state | Landing top nav | Scroll > 8 px | Background becomes more solid + border appears; height stays 72 px | 150 ms | ease/standard | State-based | Same | Instant |
| 16 | Mobile menu toggle | Public nav, app top bar | Click / tap | Drawer slides in from left, backdrop fades | 250 ms in, 200 ms out | ease/out / in | State-based | Only mobile | Instant open |
| 17 | Nav link underline | Public nav | Hover / active section | 2 px underline grows from left | 150 ms | ease/out | State-based | Active colour only | Instant |
| 18 | Dropdown / avatar menu | App top bar, card menus | Click / Enter / Space | Fade + 4 px shift down | 150 ms in, 100 ms out | ease/out | State-based | Bottom sheet on small screens (same fade) | Instant |
| 19 | Modal | Delete confirm, copy fallback, change password | Trigger | Backdrop fade + dialog scale 0.97 → 1 | 200 ms in, 150 ms out | ease/out | State-based | Full-width sheet slide-up 200 ms | Instant |
| 20 | Toast | All pages | Action result | Slide up 8 px + fade; auto-hide after 4 s, pauses on hover/focus | 200 ms in, 150 ms out | ease/out | Per event | Top-centre; same motion | Fade only or instant |
| 21 | Tabs / filter chips | Results, Questions, My Projects, Demo | Click / arrow keys | Active pill colour change; panel crossfade | 150 ms | ease/standard | State-based | Same; chips scroll horizontally | Instant |
| 22 | Accordion | FAQ, Low priority group, client answer | Click / Enter | Chevron rotates; content fades open via grid rows | 200 ms | ease/out | State-based | Same | Instant |
| 23 | Tooltip | Badge info, icon buttons | Hover (150 ms delay) / focus | Fade in, tiny upward shift | 100 ms in, 80 ms out | ease/out | Per hover/focus | Tap opens popover-style on focusable trigger; never hover-only | Instant |
| 24 | Checkbox tick | Checklist, question select | Click | Tick draws; box border/tint changes; row tint fades in | 200 ms | ease/out | State-based | Same | Instant tick |
| 25 | Progress bar | Checklist, loading | Value change | Width fill moves to new value; label updates | 300 ms | ease/out | Per change | Same | Instant |
| 26 | Skeleton shimmer | Dashboard, My Projects, list loads | Data loading | Soft sweep across skeleton blocks | 1.4 s per loop | linear | While loading | Same | Static skeleton, no sweep |
| 27 | Brief autosave status | Brief editor header | Typing stops 1.5 s | "Saving…" → "Saved at 10:42" with small check | 150 ms swap | ease/out | Per save | Same | Instant text swap |
| 28 | Stepper change | App project pages | Page change / step unlock | Circle icon/colour swap; connector fill | 150–300 ms | ease/out | Per change | Same | Instant |
| 29 | Onboarding card select | Onboarding | Click / keyboard | Border + background tint + check; Clu happy | 150 ms UI, 500 ms Clu | ease/out | Per selection | Same | Instant |
| 30 | Offline banner | All pages | `offline` event | Slide down 8 px + fade; stays until online | 200 ms | ease/out | Per event | Same | Instant |

**What is deliberately not animated:** page titles other than the hero, tables sorting, the request highlight scroll glow beyond one fade, background patterns, gradients, avatars, notifications (none), logos (except the hero underline), focus rings (instant), and any infinite pulse except the honest loading spinner and skeleton shimmer.

---

## 11. Implementation rules and performance budget

| Item | Rule |
|---|---|
| Tech | CSS transitions, CSS keyframes, vanilla JavaScript, IntersectionObserver, `requestAnimationFrame` for Clu only. Bootstrap 5 transitions for offcanvas/modal are fine. No GSAP, Framer Motion, Anime.js or Lottie. |
| Properties | `transform` and `opacity` only (plus colour/border/background for state changes). Never animate layout properties except the progress bar fill width. |
| Frame rate | Target 60 fps on a mid-range laptop and phone. No animation may block the main thread for more than 8 ms per frame. |
| Concurrent motion | At most 2 continuous animations on screen (for example, mascot float + card float). Everything else is trigger-based. |
| Pause rules | Off-screen: IntersectionObserver stops the hero timeline, floats and mascot loop. Hidden tab: timers and rAF pause. |
| No-JS baseline | All content, including the hero's final state, is visible without JavaScript. Add motion classes only from JS/CSS media queries that allow motion. |
| Reduced motion | One global media query removes transitions/animations longer than 100 ms, disables smooth scroll, hides the hero Replay button, stops Clu tracking/blink/tilt/float, and shows the final hero frame. |
| Layout shift | Zero CLS from animation. Reserve space for spinners, stage rows, toasts and the hero panel. Buttons keep their width in loading state. |
| CPU / battery | No `setInterval` loops for visuals; use rAF or CSS animation. No continuous animation on hidden tabs. Pause the mascot when the battery is low? Not required; the tab-hidden pause is enough. |
| Assets | All icons are Bootstrap Icons (system font or inline SVG). Mascot SVG under 6 KB gzipped. Hero JS under 2 KB gzipped, mascot JS under 3 KB gzipped. |
| Testing | Check on Chrome, Edge, Firefox, Safari (desktop), iOS Safari and Android Chrome; test with reduced motion on and off; test slower 4× CPU throttling in DevTools (animations stay smooth; the page is usable even if the hero animation drops frames). |

---

## 12. Motion QA checklist

- [ ] Every animation in Section 10 has a trigger, duration, easing and reduced-motion alternative.
- [ ] No animation delays navigation or hides content from no-JS users.
- [ ] No fake percentages or early stage ticks in the loading screen.
- [ ] No animation uses width/height/top/left (except the progress bar fill).
- [ ] No parallax, no looping background motion, no bouncy hover, no confetti.
- [ ] Hero animation plays once, labels itself "Example", and can be replayed by keyboard.
- [ ] Floating cards and mascot pause off-screen and on hidden tabs.
- [ ] Mascot is static on touch devices.
- [ ] `prefers-reduced-motion: reduce` removes all non-essential motion and shows the final hero frame.
- [ ] No layout shift when the hero animation starts, fonts swap, or buttons enter loading state.
- [ ] Seek/click cancellation: rapid clicks on Replay, tabs or filters leave the UI in the last-clicked correct state.
- [ ] Toasts are announced (`role="status"` / `aria-live="polite"`) and can be dismissed with a 44 px button.
- [ ] Focus rings are never animated and always visible.

Next: **File 05 — Wireframes: Landing and Auth**.
