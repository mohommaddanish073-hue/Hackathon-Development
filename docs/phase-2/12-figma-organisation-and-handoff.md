# CLARUS — Phase 2: Figma Organisation and Handoff

**Deliverable:** 20. Figma organisation and page structure
**Phase:** 2 — UI/UX Design
**Status:** Draft. Design specification only. No application code.
**Note:** No Figma tool is connected to this session, so no `.fig` file was created. This file is the complete build plan for the Figma file. The SVG assets in `assets/` are ready to import, and `assets/design-tokens.json` holds the variables.

---

## 1. File setup

| Item | Decision |
|---|---|
| File name | **CLARUS — UI/UX Design System & Product Screens (Phase 2, v1.0)** |
| Cover subtitle | "Clarity Before Creativity. · Modern Dark SaaS — Deep Navy + Indigo" |
| Team library | Publish colour, text, effect and grid styles from this file so later phases can reuse them |
| Access | Team can edit; mentors/judges get view + prototype link |
| Versioning | Page `00 Cover & Read Me` keeps a simple change log: v1.0 = Phase 2 initial design |
| Fonts | Manrope (600, 700, 800) and Inter (400, 500, 600) installed locally or enabled in Figma; fallback shown if missing |
| Icon plugin | Iconify plugin set to **Bootstrap Icons**, or paste the SVG paths from `assets/` |
| Plugins (optional) | Stark or Contrast (check contrast), Autoflow (flow arrows for presentation only) |

---

## 2. Page structure (13 pages)

| # | Page | Contents |
|---|---|---|
| 00 | **Cover & Read Me** | Cover, tagline, version, project summary, how to read, page index, links to prototype flows, token file reference, change log, conflict/decision note |
| 01 | **Foundations** | Colour variables preview, contrast table, type scale specimens, spacing scale, radius, shadows, focus ring, grid examples, motion tokens, icon sizing |
| 02 | **Components** | Every component set from File 10 with all variants and states, auto layout, text styles and variables applied |
| 03 | **Mascot & Motion** | Clu anatomy, clear space, sizes, 7 expressions, state machine, hero storyboard frames (0–6), loading modes A/B, scroll reveal, success moments, reduced-motion final frames |
| 04 | **Landing** | Desktop, tablet, mobile; hero states; demo states; section frames; footer; reduced-motion frame |
| 05 | **Auth & Onboarding** | Login (D/T/M + errors), Signup (D/T/M + errors + strength states), Onboarding (D/T/M + selected + saving + error) |
| 06 | **Dashboard & New Analysis** | Dashboard (D/T/M + empty + loading + error + getting-started dismissed), New Analysis (D/T/M freelancer, client guided prompts, error states) |
| 07 | **Loading & Results** | Analysis Loading (Mode A D/M, Mode B D/M, error, complete/long wait); Results (D/T/M, filtered, contradiction, zero items, failed, first-time hint) |
| 08 | **Questions, Brief & Checklist** | Questions (D/T/M, editing, resolved, answer open, empty, all dismissed); Brief (D/T/M, draft, edited, save error, empty, copy fallback); Checklist (D/T/M, mixed progress, all done, empty, toggle error) |
| 09 | **Projects, Help & Settings** | My Projects (D/T/M, empty, no results, delete modal); My Briefs (D/T/M, empty); Project Details (D/T/M, draft, failed); Help Centre (D/T/M); Profile (D/T/M); Settings (D/T/M, delete account modal, change password modal P1); 404, 500, offline banner, 429 inline |
| 10 | **States Library** | Copy-paste state sheets: empty states, error alerts, toasts, badges, loading, skeletons, form errors, buttons loading/disabled |
| 11 | **Prototype Flows** | Five clickable flows: freelancer first project, client first project, returning user, guest demo → signup, error and recovery |
| 12 | **Handoff & Notes** | Redlines summary, behaviour annotations, Bootstrap 5 mapping, component checklist, open questions, what is out of scope (marketplace, light theme) |

---

## 3. Frame sizes and grids

| Device | Frame | Content width | Columns / gutter / margin | Notes |
|---|---|---|---|---|
| Desktop | 1440 × 1024 (min height; scrollable frames for long pages) | 1240 landing / 1120 app | 12 / 24 / 24 (landing), 12 / 24 / 32 (app) | Also check 1280 × 800 for laptops |
| Desktop wide (optional) | 1920 × 1080 | Same max widths | Same | Verify content stays centered |
| Tablet | 768 × 1024 | 720 | 8 / 24 / 24 | Sidebar hidden → drawer; app content full width |
| Mobile | 390 × 844 | 358 | 4 / 16 / 16 | Also check 320 × 568 and 360 × 800 for overflow |
| Bottom sheet modal | 390 × 844 | Full width | — | Max height 90vh; scroll inside |

**Long pages:** use one tall frame per full landing page (e.g., 1440 × ~5200) plus separate frames for key sections when needed. App pages: one frame per page per breakpoint, plus separate state frames for key states (empty, error, loading). Do not create a frame for every hover state; those live in the component page.

---

## 4. Frame inventory (~72 frames)

| Page | Desktop frames | Tablet frames | Mobile frames | Key state frames |
|---|---|---|---|---|
| Landing | Hero, full page (or sections), demo, final CTA | Full page (or key sections) | Full page, hero, demo | Hero step 0–6 storyboard (in 03), demo tab states ×3, reduced-motion final |
| Login | Default, errors, throttled | Default | Default | Field errors, alert, loading button |
| Signup | Default, errors, strength states | Default | Default | 4 strength levels, errors, loading |
| Onboarding | Default, selected, saving | Default | Default, selected | Error alert |
| Dashboard | Default, empty, loading, error | Default | Default, empty | Getting Started dismissed |
| New Analysis | Default (freelancer), client guided prompts, errors, edit mode | Default | Default | Too short, too long, save error, loading |
| Loading | Mode A, Mode B, complete, error, long wait | — | Mode A, Mode B, error | Reduced-motion static |
| Results | All, filtered, contradiction, zero items, failed | Default | All, request open, sticky bar | Hint dismissed, target highlight |
| Questions | All, editing, resolved, answer open, empty, all dismissed | Default | Default | Copy fallback modal, save error |
| Brief | Draft, edited, save error, empty, PDF loading | Default | Default | Copy fallback modal, update-checklist confirm |
| Checklist | Mixed progress, all done, empty | Default | Default | Toggle error toast, PDF loading |
| My Projects / My Briefs | Default, empty, no results, delete modal | Default | Default, empty | Menu open |
| Project Details | Analysed, draft, failed | Default | Default | History empty, archived banner |
| Help Centre | Default (logged out), desktop logged in variant optional | Default | Default | FAQ open, ToC active |
| Profile & Settings | Profile, Settings, delete account modal, password modal (P1) | Default | Default | Save success, save error, mismatch |
| Errors | 404 (app + public), 500, offline banner | 404 | 404 | — |

**Total:** about 70–75 frames including states. This is realistic for a student team: 3–4 focused Figma sessions.

---

## 5. Variables and styles

### 5.1 Colour variables (one mode: Dark)

Create a variable collection `CLARUS — Dark` with groups matching File 02:

| Group | Variables |
|---|---|
| surface | base, subtle, card, elevated, sidebar, inset, overlay |
| text | primary, secondary, muted, disabled, inverse |
| border | subtle, strong, input, focus, brand-soft |
| brand | 300, 400, 500, 600, 700, 800, soft, soft-border |
| accent | violet-400, violet-500, violet-soft, cyan-400, cyan-300, cyan-soft |
| status | confirmed (solid/text/bg/border), unclear, missing, tbc, info |
| priority | high, medium, low |

Values come from `assets/design-tokens.json`. No light mode variables (dark only). For the two gradients, create paint styles `Gradient/Logo` and `Gradient/Hero Spotlight` (static, no animated gradients).

### 5.2 Number variables

`space/1…13` (4–128 px), `radius/xs…pill` (6, 8, 12, 16, 24, 999), `border/hairline` 1, `layout/sidebar` 248, `layout/topbar` 64, `layout/nav` 72, `layout/container-landing` 1240, `layout/container-app` 1120.

### 5.3 Text styles

| Style name | Font | Weight | Size / line height / tracking |
|---|---|---|---|
| `Type/Display XL` | Manrope | 800 | 64 / 1.05 / -3% (mobile override 40) |
| `Type/Display` | Manrope | 800 | 56 / 1.08 / -2.5% |
| `Type/H1` | Manrope | 700 | 40 / 1.15 / -2% (app H1 32 / 1.2) |
| `Type/H2` | Manrope | 700 | 32 / 1.2 / -1.5% |
| `Type/H3` | Manrope | 600 | 24 / 1.25 / -1% |
| `Type/H4` | Inter | 600 | 18 / 1.35 / 0 |
| `Type/Body Large` | Inter | 400 | 18 / 1.6 |
| `Type/Body` | Inter | 400 | 16 / 1.6 |
| `Type/Body Small` | Inter | 400 | 14 / 1.5 |
| `Type/Label` | Inter | 600 | 14 / 1.4 |
| `Type/Caption` | Inter | 400 | 13 / 1.4 |
| `Type/Overline` | Manrope | 700 | 12 / 1.2 / +12% uppercase |
| `Type/Button` | Inter | 600 | 15 / 1.2 |
| `Type/Badge` | Inter | 600 | 12 / 1.2 / +1% |
| `Type/Stat` | Manrope | 800 | 36 / 1.0 / -2% tabular |
| `Type/Quote` | Inter | 400 | 15 / 1.65 |

Create mobile variants of the display/H1/H2 styles as separate styles or use Figma's variable mode if available. Keep `Type/Body` at 16 px on all sizes.

### 5.4 Effect and grid styles

- **Focus:** 2 px offset ring `#080B14` + outer 2 px `#818CF8` (shown on component focus states; in code it is a box-shadow).
- **Shadow/Card:** `0 1px 2px rgba(2,6,23,0.35)`.
- **Shadow/Raised:** `0 8px 24px rgba(2,6,23,0.35)`.
- **Shadow/Pop:** `0 16px 48px rgba(2,6,23,0.55)`.
- **Grid/Landing Desktop:** 12 cols, 24 gutter, 24 margin, 1240 content.
- **Grid/App Desktop:** 12 cols, 24 gutter, 32 margin, 1120 content, sidebar offset 248.
- **Grid/Tablet:** 8 cols, 24 gutter, 24 margin.
- **Grid/Mobile:** 4 cols, 16 gutter, 16 margin.

---

## 6. Component organisation rules

- One **component set per component** (e.g., `Button`, `Badge`, `Card`, `Modal`, `Toast`) on Page 02, laid out in a grid with clear labels.
- Properties (not separate components): `Variant`, `State`, `Size`, `Type`, `Icon`, `Device`. See the set list in File 10, Section 8.
- Use **auto layout** everywhere: buttons (hug × fixed height), cards (vertical, padding 24/16, gap 12/16), list rows (horizontal, fill container), modals (vertical, fixed max width).
- Apply colour variables and text styles to every layer. No detached hex values on component instances.
- Use **instances** on all page frames; do not copy-paste components.
- Name layers by role: `Card/Header/Title`, not `Frame 12`. Group frames as `Section/Hero`, `Card/Body`, etc.
- Interactive states: include Default, Hover, Focus, Active, Disabled, Loading where relevant. For inputs: Default, Hover, Focus, Filled, Error, Disabled.
- Keep a `States Library` page (Page 10) with ready-made empty/error/loading blocks for pages.

---

## 7. Prototype plan

| Flow | Start frame | Key connections |
|---|---|---|
| **Freelancer first project** | Landing hero | Get Started → Signup → (tap Create Account) Onboarding → Continue → Dashboard empty → Create Your First Analysis → New Analysis (sample loaded) → Analyse Request → Loading → Results → View Clarification Questions → Questions → Generate Project Brief → Brief → Generate Checklist → Checklist → Export (toast) |
| **Client first project** | Landing `#for-clients` | Start as a Client → Signup → Onboarding (client card pre-selected) → Dashboard (client labels) → Describe My Project → New Analysis (guided prompts) → Analyse My Project → Loading → Results → See Questions to Answer → Questions to Answer → Generate My Project Brief → Brief → Generate My Checklist → Checklist |
| **Returning user** | Login | Log In → Dashboard → Recent project → Project Details → Open Latest Results / Questions / Brief / Checklist |
| **Guest demo → signup** | Landing demo | Sample tabs (E-commerce, Portfolio, Booking app) → filter tabs → Analyse a Project → Signup |
| **Error & recovery** | Loading | Loading → error panel → Try Again → Loading; Results → quote not found toast; Questions → Copy blocked → Copy fallback modal; My Projects → Delete → confirm modal → deleted toast; Settings → Delete account modal (type-to-confirm enabled/disabled) |

**Prototype settings:**

- Page-level navigation: **Instant** or 150 ms dissolve; never delay the user. (Figma "Smart Animate" only where the 150–300 ms motion is part of the story: opening a modal, opening a menu, switching tabs, the hero storyboard if desired.)
- Hero storyboard: present it on Page 03 with frames and captions; the prototype can step through frames on click (Replay) rather than auto-playing.
- Scroll: set `Fix position when scrolling` on the public nav, app top bar, app sidebar, sticky request panel, brief outline and sticky bottom bars. Set vertical scrolling on full-page frames; no horizontal scroll.
- Overlays: modals/drawers/toasts as overlays with backdrop; close on outside click for non-destructive overlays; keep destructive confirms closed unless Cancel/confirm is pressed.
- Starting points: set the Landing, Login, Dashboard, New Analysis, Results, Questions, Brief and Checklist frames as starting points for reviewers.
- Add small text callouts (outside the frames) for things Figma cannot show: reduced motion, real stage polling, copy fallback, keyboard behaviour.

---

## 8. Handoff checklist (what developers receive)

| Item | Location / status |
|---|---|
| Design tokens | `assets/design-tokens.json`; variable names in File 02 / this file |
| Colour contrast table | File 02, Section 2.8 |
| Logo, mark, mascot, expressions | `assets/clarus-mark.svg`, `clarus-logo.svg`, `clu-mascot.svg`, `clu-expressions.svg` |
| Grid and spacing rules | File 02, Section 4–5; this file Section 3 |
| Component inventory + Bootstrap mapping | File 10 |
| Page specs + wireframes + responsive rules | Files 05–08, 11 |
| Motion + hero + mascot | Files 03, 04 |
| Navigation + labels + error flows | File 09 |
| Sample copy and data | Files 05–08 (content tables) |
| Accessibility notes | File 11 |
| Prototype link | To be added to Page 11 when the Figma file is built |
| Open questions | File 00, Section 8 |
| Not in scope | Marketplace features, bidding, payments, orders, commissions, light theme, multi-language, notifications, Figma-only features not in this doc |

**Annotations developers need on every interactive frame:** state changes (hover/focus/disabled/loading/error), what saves (autosave vs manual), where focus moves, what is announced to screen readers, what happens on failure, mobile behaviour (drawer, sheet, sticky bar), and reduced-motion alternative.

---

## 9. Build plan (how to recreate this in Figma)

| Session | Time (guide) | Work |
|---|---|---|
| 1 | 2–3 h | Create the file; pages 00, 01, 02 setup; import variables from `design-tokens.json`; text/effect/grid styles; place logo and mascot SVGs |
| 2 | 2–3 h | Build component sets: buttons, badges/chips, inputs, cards, modal, toast, alert, tabs, stepper, progress, spinner, skeleton, empty state; add all states |
| 3 | 3–4 h | Compose desktop pages: Landing, Dashboard, New Analysis, Loading, Results, Questions, Brief, Checklist, My Projects, Project Details, Help, Profile, Settings, auth pages, errors; then tablet and mobile frames using the responsive tables |
| 4 | 2–3 h | Mascot/motion page + hero storyboard; prototype the five flows; run the contrast/focus/touch checks; add handoff annotations; publish the library |

**If the team does not have time for all Figma frames:** build the desktop frames first (they are the hackathon demo), then mobile frames for Landing, Dashboard, New Analysis, Results, Questions, Brief and Checklist. Tablet can be represented by the responsive rules + 3–4 key frames (Landing, Dashboard, Results, Brief).

---

## 10. Figma QA checklist

- [ ] All colours and text use variables/styles; no detached hex values on page frames.
- [ ] Auto layout is used on every component and card; resizing a card does not break it.
- [ ] Component sets include all states listed in File 10.
- [ ] Frame names follow `Page / Device / Screen / State` (e.g., `07 Results / Desktop / Results / Filtered`).
- [ ] Contrast verified with a plugin for key text/background pairs.
- [ ] Every page frame has a visible primary action and a next-step annotation.
- [ ] Mobile frames are checked at 390 and 320 px; no clipped text; no horizontal scroll.
- [ ] Prototype has five starting flows; back paths work; destructive modals require Cancel/Confirm.
- [ ] Mascot/hero frames include reduced-motion final states.
- [ ] Cover page lists version, tagline, conflict decisions and the open questions.
- [ ] Handoff page links the token JSON and SVG assets.

Next: **File 00 — Index, Phase 1 Conflict Register, Final Review and Phase 2 Approval Checklist**.
