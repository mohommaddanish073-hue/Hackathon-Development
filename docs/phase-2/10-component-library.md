# CLARUS — Phase 2: Component and Interaction Inventory

**Deliverables:** 13. Component library · 14. Interaction specifications
**Phase:** 2 — UI/UX Design
**Status:** Draft. Design specification only. No application code.
**Skill check (`ui-ux-pro-max`):** consistent components, 44 px targets, visible focus, every control labelled, loading/empty/error states, no emoji as icons, semantic tokens, reduced motion.

---

## 1. How to use this library

1. **Reuse before you build.** Check this inventory first. If a pattern repeats twice, it becomes a component.
2. **Use tokens, not raw values.** Colours, type, spacing, radius and motion come from File 02 / `assets/design-tokens.json`.
3. **Bootstrap 5 is the base, not the style.** Use Bootstrap for behaviour (modal, dropdown, offcanvas, toast, collapse, form classes) and our custom classes for the dark visual style. Do not use Bootstrap's default blue, grey or light backgrounds.
4. **Icons:** Bootstrap Icons only. Decorative icons `aria-hidden="true"`; icon-only buttons need `aria-label` + tooltip.
5. **State completeness:** every interactive component must define default, hover, focus-visible, active, disabled and (where relevant) loading, error and success.
6. **Figma naming:** `Component/Variant/State` (e.g., `Button/Primary/Default`, `Badge/Status/Confirmed`, `Card/Stat/Default`). Use component properties (Variant, State, Size, Icon) instead of separate loose frames.

**CSS class naming plan for later phases (design handoff, no code now):** `.c-*` for components (e.g., `.c-btn`, `.c-card`, `.c-badge`, `.c-field`, `.c-modal`, `.c-toast`, `.c-stepper`), `.is-*` for states (`.is-active`, `.is-loading`, `.is-invalid`), `.u-*` for utilities. Keep Bootstrap classes for layout grids and JS behaviour.

---

## 2. Navigation and structure components

| Component | Purpose | Appearance (tokens) | States | Interactions and animation | Responsive | Bootstrap 5 / HTML base |
|---|---|---|---|---|---|---|
| **Skip link** | Let keyboard users jump to main content | Visually hidden until focused; then top-left 12 px, `brand/600` fill, white text, radius 8, padding 10×14, z-index 600 | Default (hidden), Focus | Enter jumps to `#main`; no animation | Same on all sizes | Custom `<a class="skip-link" href="#main">` |
| **Public navbar** | Navigate the marketing/help pages | 72 px sticky; `rgba(8,11,20,.78)` + blur 12; links 15 px `text/secondary`, active `text/primary` + 2 px indigo underline; right **Log in** ghost + **Get Started** primary | Default, Scrolled (>8 px adds border + darker bg), Link hover, Active section, Mobile drawer open | Anchor links smooth-scroll (400 ms; instant reduced motion); scroll-state 150 ms; mobile drawer 250 ms | ≥992 full links; <992 logo + 44 px hamburger + right drawer | `<nav class="navbar">` custom + `.offcanvas.offcanvas-end` for mobile |
| **App sidebar** | Main navigation inside the workspace | 248 px; `surface/sidebar`; 1 px right border; items 44 px, radius 12, 20 px icon + 12 px gap; active `brand/soft` + 3 px indigo left bar + text primary | Default, Hover (`surface/elevated`), Active, Focus-visible (inset ring), Drawer open | Link click navigates; <992 opens drawer; Esc/backdrop/link closes; focus returns to hamburger | Fixed ≥992; off-canvas drawer <992 (min(280px, 84vw)) | Custom `<nav>` + `.offcanvas.offcanvas-start` for mobile |
| **Top bar + breadcrumb** | Show location and account menu inside the app | 64 px sticky; `rgba(8,11,20,.90)` + 8 px blur; bottom border; breadcrumb 14 px; Help icon 44 px; avatar 36 px (44 px hit) | Default, Breadcrumb link hover, Avatar menu open, Mobile hamburger visible | Avatar menu 150 ms; breadcrumb links navigate; long titles truncate with tooltip | Hamburger + truncated breadcrumb on mobile; Help icon stays | Flex header + `.dropdown`; `<nav aria-label="Breadcrumb">` with `<ol>` |
| **Mobile drawer** | Hold navigation on small screens | Off-canvas panel; overlay `rgba(2,5,12,.72)`; links 48 px; close button 44 px; header with logo | Opening, Open, Closing | Slide 250 ms in / 200 ms out; focus trap; Esc closes; body scroll lock | <992 (sidebar) or <992 (public nav <992) | `.offcanvas` + `.offcanvas-backdrop` (Bootstrap handles focus/scroll mostly; add focus return) |
| **Tabs / filter pills** | Switch views (result filters, question priority, project status, brief status, Profile/Settings) | Pill 44 px, radius 12, border; active `brand/soft` + `brand-400` border + text primary; counts included; Profile/Settings tabs are links | Default, Hover, Active/pressed (`aria-pressed` or `aria-current`), Focus | Click filters instantly (150 ms panel crossfade); live region announces count; focus stays on the button | Horizontal scroll with snap on mobile; no page overflow | `.nav.nav-pills` for link tabs; `<button aria-pressed>` group for filters |
| **Stepper** | Show project progress and allow jumping to available steps | 5 steps: 28 px circle + 14 px label; connectors 2 px; done green check, current indigo ring, available neutral, locked lock | Done, Current, Available, Locked | Done/available are links; locked shows tooltip + accessible description; connector animation 300 ms when unlocking | Horizontal scroll with snap <768; current in view | Custom `<nav aria-label="Project steps"><ol>` |
| **Table of contents** | In-page navigation (Help Centre, Brief outline) | 220 px sticky; overline "ON THIS PAGE"; links 14 px, 36 px min height; active text primary + 2 px indigo left bar | Default, Hover, Active (scroll-spy), Focus | Anchor scroll 400 ms (instant reduced motion); target heading visible below sticky bar | Sticky column ≥1200 (Help ≥992); below becomes `<details>` "On this page" or horizontal chip row | Custom `<nav>` + `<details>` |
| **Footer** | Public page links and legal note | `surface/subtle`; top border; 3 columns; links 14 px secondary; bottom line 13 px muted | Link hover/focus | Plain links; no animation | 3 cols desktop; 2 cols + stacked bottom line mobile | Custom footer grid |

---

## 3. Actions and content components

| Component | Purpose | Appearance (tokens) | States | Interactions and animation | Responsive | Bootstrap 5 / HTML base |
|---|---|---|---|---|---|---|
| **Buttons** | Trigger actions; the primary button is the next step | Variants: Primary (`brand/600` fill, white text, 44–48 px, radius 12, 18 px icon, padding 0 20 px); Secondary (transparent, 1 px `border/strong`, text primary); Ghost (transparent, text secondary, padding 0 12); Danger outline (`#FCA5A5` text/border `#6B262B`); Danger filled (`#B91C1C` fill, white text — confirm dialogs only); Icon (44×44, square); Link-button | Default, Hover, Active, Focus-visible, Disabled (opacity .5 + tooltip/helper), Loading (spinner + label, width fixed), Success (brief check) | Hover 150 ms colour + 1 px lift (primary/secondary); active 100 ms, scale .99; spinner 0.8 s linear; full-width only for main form actions and mobile next-step bars | 44 px min; 48 px on forms/hero; icon buttons 44×44; labels never truncated to icons on mobile unless space forces it (then keep aria-label + tooltip) | `.btn` + custom `.c-btn--primary`, `--secondary`, `--ghost`, `--danger`, `--danger-solid`, `--icon` |
| **Links** | Navigate or reveal within content | Body links `brand/400` underlined on hover/focus; nav links use button-like 44 px rows where standalone | Default, Hover (underline), Focus, Visited (same colour, no purple) | 150 ms colour; no movement | 44 px tap area for standalone links | `<a>` custom |
| **Cards (base)** | Group related content | `surface/card`, radius 16, border `border/subtle`, padding 24 desktop / 16 mobile, `shadow/card`; title H3/H4; no heavy hover | Default, Interactive hover (role cards: border + 2 px lift), Focus-within, Selected, Disabled (not used) | Hover 150 ms; interactive marketing cards lift 2 px; data/result cards do not lift | Padding 16–24; full width mobile | `.card` + custom `.c-card` |
| **Role / path cards** | Choose a journey on Landing and Onboarding | Large card (radius 24/16) with icon tile 44 px, overline, H3, description, 3 bullets, secondary CTA (landing) or selected check (onboarding radio) | Default, Hover (border/strong, lift 2 px — landing only), Focus-visible, Selected (onboarding: indigo border + tint + check) | 150 ms hover/selection; arrow moves 3 px on landing CTA; Clu happy on onboarding select | 2 columns ≥768; stacked mobile; full-width CTAs | Custom `<label>` radio cards (onboarding) / `<article>` (landing) |
| **Stat card** | Show a count (Dashboard, Project Details summary) | `surface/card`; label 13 px secondary; number 32–36 px Manrope 800 tabular; 36 px icon tile; helper 13 px muted | Default only (display-only in MVP; no hover lift, no pointer) | None | 4 across ≥1200; 2×2 tablet/mobile | `.card` custom |
| **Result card** | Show one finding on Results | `surface/card`, padding 18–20; status badge + category tag; title 17 px 600; explanation; quote block or "Not mentioned"; linked question; ghost action | Default, Hover/focus-within (border `border/strong` only), Targeted (arrival from question link: 2 s indigo left bar + outline) | Arrival highlight fades after 2 s; no reveal on hover; filter 150 ms | Padding 16 mobile; badges wrap; quote full width | Custom `<article class="c-result-card">` |
| **Question card** | Show one clarification question | `surface/card`, padding 16–20; checkbox 44 px; priority chip; question 18 px 600; why line; About link; actions Edit/Copy/Mark resolved; optional answer `<details>` | Default, Hover/focus-within (border only), Editing (textarea + Save/Cancel), Resolved (green left border + "Resolved" badge), Dismissed (hidden), Save error | Checkbox tick 200 ms; resolved border/badge 200 ms; edit opens instantly with focus; answer details 200 ms; no height animation | Actions move under content on mobile; 44 px buttons | Custom `<article>` + `.form-check` + `<details>` |
| **Status badge** | Show status with icon + word | Pill 26 px; icon 14 px + 6 px gap; text 12 px 600; 1 px border. Confirmed `#4ADE80`/`#0D2B1E`/`#1E6B45`; Unclear `#FBBF24`/`#2A1F0B`/`#6B4A12`; Missing `#FCA5A5`/`#2B1517`/`#6B262B`; TBC `#C4B5FD`/`#211A3A`/`#443378`; Info/AI `#7DD3FC`/`#0C2536`/`#1E5573` | Default; with optional tooltip trigger | Non-interactive; tooltip on badge explains the status; no animation | Wraps as a unit; never truncated | `.badge.rounded-pill` + `.c-badge--confirmed` etc. |
| **Project status badge** | Show project state in lists | Same pill shape, neutral/indigo/green tints: Draft (`bi-pencil`), Analysed (`bi-check2-circle`, cyan), Brief ready (`bi-file-earmark-check`, indigo), Approved (`bi-check-circle-fill`, green), Archived (`bi-archive`, muted) | Default | Non-interactive | Same | `.badge` custom |
| **Priority chip** | Show High / Medium / Low | Pill 24–26 px, icon + word: High `#FCA5A5`/`#2B1517`/`#6B262B` (`bi-arrow-up`); Medium `#FBBF24`/`#2A1F0B`/`#6B4A12` (`bi-dash`); Low `#CBD5E1`/`#172033`/`#33455F` (`bi-arrow-down`); Empty "—" muted with label "No priority yet" | Default; tooltip explains priority rule | Non-interactive | Wraps | `.badge` custom |
| **Tag / source chip** | Category or source label (Project type, Feature, Deliverable, Date) | Neutral pill or rounded 6 px chip; 12 px 500 `text/secondary`; `surface/subtle`; border `border/subtle`; height 24 px | Default | Non-interactive | Wraps | `.badge` custom |
| **Quote / evidence block** | Show the client's exact words | `surface/subtle`, radius 8, padding 10×12, left border 3 px `brand/500`; label "Client said:" 12 px 600 muted; quote 15 px secondary; "View in request" ghost link 44 px tap. Missing variant: `bi-dash-circle` + "Not mentioned by client" (no quote) | Default, Quote highlighted in request (`<mark>` `#1E3A8A` + underline), Quote not found (toast) | "View in request" smooth-scrolls + highlights (400 ms; instant reduced motion); mark highlight 2.5 s then persistent while focus | Quote wraps; button becomes a 44 px row on mobile | Custom `<blockquote>`/`<figure>` |
| **Breadcrumb** | Show page location inside a project | 14 px; separator `bi-chevron-right` 12 px muted; links secondary; current page text primary | Default, Hover, Truncated + tooltip | No animation | Truncate project title at 32ch; keep first + last crumbs | `<nav aria-label="Breadcrumb"><ol>` |
| **Avatar + menu** | Account entry point | 36 px circle `brand/soft` + initials `brand/300` 13 px 600; 44 px hit target; menu 220 px with name/email/role, Profile, Settings, Log out | Default, Hover, Open, Focus | Menu 150 ms; keyboard arrows; Esc returns focus | Menu right-aligned; on very small screens acts as dropdown sheet | `.dropdown` + `.dropdown-menu` |
| **Project list row** | One project/brief in lists | `surface/card` list; min-height 72 px; 1 px divider; initial tile 36 px; title 15 px 600; preview 13 px muted (1 line); badges; dates; **Open** secondary + menu | Default, Hover (`surface/elevated`), Focus-within, Menu open, Delete pending | Hover 150 ms; no lift | 4-column grid desktop; card stack mobile | Custom `<ul>`/`<li>` + `.dropdown` |
| **Checklist row** | One work or pending item | Work: checkbox 44 px + title 16 px 600 + derived description 13 px secondary + source/priority/status chips. Pending: lock icon instead of checkbox, no tick action, "Pending" chip, priority "—", "Open question" link | Work: To do, Hover (row bg), Done (checked + Done chip), Toggling, Error (reverts + toast). Pending: static, link hover | Checkbox tick 200 ms; progress bar 300 ms; failure reverts instantly + error toast | 5-column grid desktop; stacked card mobile | Custom `<li>` + `.form-check` |
| **Brief section field** | Editable document section in the Brief | Transparent textarea, 16 px/1.65; hover/focus shows border + `surface/subtle`; visible section label/helper; TBC chip when empty; autosave status | Default, Hover, Focus, Filled, Empty (placeholder "To be confirmed" + TBC chip), Saving, Save error | Border 150 ms; auto-grow without transition; autosave status 150 ms | Font 16 px mobile; padding 20 paper | `<textarea>` + custom `.c-doc-field` |
| **Empty state** | Explain zero-data states with one action | Centred inside a card or page section: icon 48–56 px in `brand/soft` circle or Clu 80–96 px; H2/H3 20–24 px; one line 15 px secondary; one primary button + optional secondary link | Default only (some include a dismissible hint) | Optional 150 ms fade on appearance; no looping motion | Clu 80 px; buttons full width mobile; padding 24–32 | Custom `.c-empty` |
| **Hero example panel** | Explain the product on Landing | See File 04: 560 × 520 px panel, radius 24, `surface/card`, "EXAMPLE" chip, message → 3 status cards → brief, Clu, Replay button | Playing, Final (rest), Replay, Reduced-motion static, No-JS final | One-pass 6.4 s story (File 04); gentle float after; Replay restarts | Simplified 3-state crossfade 2.5 s on mobile; static under reduced motion | Custom `<div data-hero-stage>` |
| **Mascot (Clu)** | Friendly decorative guide | Inline SVG `assets/clu-mascot.svg`; sizes 72–240 px; moods neutral/curious/thinking/happy/celebrating/gentle/concerned | Idle, Tracking, Curious, Thinking, Happy, Celebrating, Gentle, Concerned, Static (reduced motion/touch) | See File 03: eyes follow, blink, head tilt, reactions; transform/opacity only; pauses off-screen | No pointer tracking; static SVG on touch; 72–96 px | Inline SVG + small vanilla module |
| **Demo sample switcher** | Switch read-only samples on Landing | Segmented pill tabs (E-commerce, Portfolio, Booking app) + filter tabs + sample request + mini result cards | Default, Hover, Active, Focus | 200 ms crossfade; resets scroll/highlight; keyboard accessible | Tabs scroll horizontally on mobile; columns stack | `<button aria-pressed>` group; custom |

---

## 4. Form components

| Component | Purpose | Appearance (tokens) | States | Interactions and animation | Responsive | Bootstrap 5 / HTML base |
|---|---|---|---|---|---|---|
| **Text input (with label, helper, error)** | Collect short text (name, email, title, project type, search) | Label 14 px 600 above; helper 13–14 px secondary; input 48 px, `surface/subtle`, border `border/input` `#64748B`, radius 12, padding 12×14, 16 px text; placeholder `text/muted` | Default, Hover (border `border/strong`), Focus (border `brand/500` + ring), Filled, Disabled (opacity .55 + not-allowed), Read-only (plain row with lock where applicable), Error (border `#EF4444` + error line + icon) | Validate on blur; clear error when fixed; no animation on typing; focus ring instant | 16 px text on mobile (prevents iOS zoom); full width | `.form-label`, `.form-control`, `.form-text`, `.invalid-feedback`, `aria-describedby`, `aria-invalid` |
| **Password input** | Collect passwords safely | Same as text input + 44 px show/hide icon button (`bi-eye` / `bi-eye-slash`) inside the field at the right; autocomplete per use (`current-password`, `new-password`) | Default, Focus, Filled, Error, Caps Lock hint (optional), Show / Hidden | Toggle type; label swaps; focus stays on toggle; no animation | Icon button 44×44; 16 px text | `.input-group` + `.form-control` + `<button type="button">` |
| **Password strength meter** | Guide a strong password on Signup | 4 segments 8 px tall, radius pill + text label Weak/Fair/Good/Strong (1 `#F87171`, 2 `#FBBF24`, 3 `#818CF8`, 4 `#4ADE80`); hint line | Hidden (empty), Weak, Fair, Good, Strong | Segments fill 150 ms; live region announces the text label (not every keystroke — debounce) | Full width | Custom; segments `aria-hidden`, text announced |
| **Textarea + character counter** | Collect the project request / brief text | Min-height 300 px desktop, 240 px mobile; `surface/subtle`; border `border/input`; radius 12; padding 14; 16 px; `resize: vertical`; counter right "0 / 5,000 characters" tabular; helper left | Default, Focus, Filled, Near limit (amber at ≥4,500), At limit (amber + helper), Over limit (red + error + submit disabled), Error, Disabled | Counter updates live; announces only at thresholds; 150 ms colour change; Ctrl/Cmd+Enter submits when valid | 240 px min; 16 px text; full width | `.form-control` + custom `.c-counter` |
| **Select** | Choose one option (project type, role) | 48 px; same field tokens; custom chevron `bi-chevron-down`; menu uses native select on mobile | Default, Focus, Filled, Error, Disabled | Native dropdown; keyboard standard | Full width | `.form-select` |
| **Checkbox** | Tick questions for copy, agree to terms, preference toggle | 20–24 px box; custom check; label 14–16 px; row min-height 44 px; checked indigo for selection (questions) or confirmed green for done (checklist) | Unchecked, Hover, Focus-visible, Checked, Indeterminate (not used), Disabled, Error (terms) | Tick draw 200 ms; Space toggles; label click toggles | 44 px row; 8 px gap | `.form-check` + `.form-check-input` + `.form-check-label` |
| **Radio cards** | Choose a goal on Onboarding | Two large cards as radio labels: icon tile, title, description, footer note; selected = inset indigo ring + tint + check circle | Default, Hover, Focus-visible, Selected, Disabled (saving) | Arrow keys move selection; Space selects; 150 ms state; Clu happy 500 ms | 2 columns ≥768; stacked mobile | `<fieldset><legend>` + visually hidden `<input type="radio">` inside `<label>` |
| **Search input** | Filter lists (My Projects, My Briefs) | Visible label; 48 px input with `bi-search` leading icon; clear X button 44 px; `type="search"` | Default, Focus, Filled, With results, No results, Disabled (offline) | Debounced 200 ms filter; clear resets + focuses; live region announces counts | Full width; clear button 44 px | `.form-control` + `.input-group` or custom wrapper |
| **Switch** | Binary preference (future notifications) | 36×20 px track, 16 px thumb; label + state text; disabled look with visible "Not available yet" | Off, On (future), Disabled (current), Focus | 150 ms thumb move (future); currently disabled | Row 44 px, label wraps | `.form-check.form-switch` |
| **Guided prompt mini-form** | Help clients draft a request | Collapsible card above textarea: 4 labelled fields (what, features, when, budget optional) + secondary **Put it in my request**; helper "These prompts only help you write. You can edit everything in the box." | Collapsed, Expanded, Empty (button disabled + helper), Filled, Error | Expand 200 ms; appends draft to textarea, focuses at end, toast with Undo; not saved separately | Stacked fields; collapsible collapsed by default on mobile | Custom `<details>` + form fields |

---

## 5. Feedback, overlay and confirmation components

| Component | Purpose | Appearance (tokens) | States | Interactions and animation | Responsive | Bootstrap 5 / HTML base |
|---|---|---|---|---|---|---|
| **Modal** | Focused task or message (change password, copy fallback, confirmations) | Backdrop `rgba(2,5,12,.72)`; dialog max 480 px; `surface/card`; radius 16; border; `shadow/pop`; padding 24; title 20 px 600; body 15 px; actions right-aligned; close X 44 px | Opening, Open, Closing, Loading (button spinner), Error (inline alert) | Fade + scale 0.97→1, 200 ms ease/out; exit 150 ms; focus trap; Esc closes (except destructive confirm); backdrop click closes only non-destructive dialogs; focus returns to trigger | Bottom sheet (near full-width, slide-up 200 ms, max-height 90vh, scroll inside) on mobile | `.modal` + `.modal-dialog` + `.modal-content`; `data-bs-backdrop="static"` for destructive dialogs; custom `role="dialog" aria-modal="true"` |
| **Confirmation dialog** | Confirm destructive actions (delete project, delete account, update checklist) | Modal variant: icon circle, title that names the object ("Delete 'E-commerce website'?"), consequences text, actions **Cancel** (secondary) + action button. Project delete: danger filled (`#B91C1C`) enabled immediately. Account delete: extra "Type your email to confirm" input; danger button disabled until exact match. Update checklist: primary **Update Checklist** | Default (confirm disabled for account delete until match), Mismatch (helper), Loading, Error (inline alert) | No shake; no backdrop close; Esc cancels; focus moves to the first safe control (Cancel or the input); returns to trigger | Bottom sheet on mobile; sticky action row | `.modal` + custom `.c-confirm` |
| **Copy fallback modal** | Manual copy when clipboard is blocked | Modal variant: read-only textarea (labelled "Questions text" / "Brief text"), auto-selected on open; helper "Press Ctrl + C (or ⌘ + C) to copy."; **Close** secondary | Default, Focus, Selected | Open selects all; Esc/Close closes; focus returns to the Copy button | Bottom sheet; textarea 8 rows+ | `.modal` + `<textarea readonly>` |
| **Dropdown / overflow menu** | Secondary actions (project row, avatar, card menus) | 220 px; `surface/elevated`; radius 12; border; `shadow/pop`; padding 6; items 44 px, 14 px; danger item `#FCA5A5` + `bi-trash`; divider 1 px | Closed, Open, Item hover/focus, Danger hover | Fade + 4 px shift 150 ms; opens on click/Enter/Space; arrow keys; Esc closes; outside click; focus returns to trigger | Right-aligned; can become bottom sheet on very small screens | `.dropdown` + `.dropdown-menu` + `.dropdown-item` |
| **Toast** | Short success/error feedback after an action | Elevated card (`surface/elevated`), radius 12, border, `shadow/pop`; icon + message 14 px + optional action + close 44 px; max width 360 px; success icon `#4ADE80`, error `#FCA5A5`, info `#7DD3FC`; stack max 3 | Entering, Visible, Hover/Focus (auto-hide paused), Leaving | Slide up 8 px + fade 200 ms in, 150 ms out; auto-hide 4 s; pause on hover/focus; dismiss button; `role="status"` / `role="alert"` | Bottom-right desktop; top-centre mobile; width ≤ calc(100vw − 32 px) | `.toast-container.position-fixed` + `.toast` |
| **Inline alert / banner** | Explain a state in context (errors, info, offline, warnings) | Full-width card in content: radius 12; padding 12–14; icon + title 600 + text 14 px + optional action; variants: Info (`#7DD3FC` on `#0C2536`, border `#1E5573`), Success (`#4ADE80` on `#0D2B1E`), Warning (`#FBBF24` on `#2A1F0B`), Error (`#FCA5A5` on `#2B1517`), Offline banner full width under nav | Default, With action, Dismissible (only non-critical), Focus | Fade 150 ms; `role="alert"` for errors, `role="status"` for info/offline | Full width; action wraps below text on mobile | `.alert` + custom semantic classes |
| **Tooltip / popover** | Short contextual help on hover/focus | `surface-elevated`; border; radius 8; padding 8×10; 14 px; max-width 260 px; `shadow/pop`; small arrow; z-index 600 | Hidden, Visible, Focus-visible trigger | Shows on hover after 150 ms or on focus immediately; hides 80 ms; Esc closes; never the only place for critical info; touch: opens on focus/press and closes on next tap/Esc | Positioned with viewport collision; max-width ≤ 260 px | Bootstrap Tooltip JS + `data-bs-toggle="tooltip"`, `data-bs-trigger="hover focus"` |
| **Progress bar** | Show checklist completion or analysis stage progress | Track 8 px `surface/subtle`, radius pill; fill `brand/500` indigo; label always visible ("4 of 9 work items done — 44%" or "Stage 2 of 5"); helper "Pending items are not counted."; indeterminate variant: 35% soft highlight sweeps | Determinate, Indeterminate, Complete (full bar), Reduced-motion (static) | Fill width 300 ms ease/out on value change; indeterminate sweep 1.6 s ease-in-out; reduced motion static | Full width of its card; label wraps | `.progress` + `.progress-bar` + custom; `role="progressbar"` |
| **Spinner** | Inline loading indicator (buttons, small fetches) | Ring 16 px (in buttons), 24 px (inline), 32 px (page areas); `brand/500` arc on `brand/soft`/transparent track | Spinning, Static (reduced motion) | Rotates 0.8 s linear infinite while active; label always accompanies it ("Saving…", "Preparing PDF…") | Size does not change button width (reserve space) | `.spinner-border` + custom sizing |
| **Skeleton loader** | Placeholder while list/card data loads | Rounded blocks using `surface/elevated`; shapes matching the real content (stat block, row, card); `aria-busy="true"` on region | Loading, Loaded (removed) | Soft shimmer sweep 1.4 s linear; reduced motion: static blocks, no sweep | Matches responsive layout of real content | `.placeholder` custom |
| **Loading stage list (AI analysis)** | Show real pipeline progress honestly | 5 rows (48 px): pending number circle, active spinner + bold label + detail line, done green check; below: determinate bar (Mode A) or indeterminate bar + static "What CLARUS is checking" list (Mode B); no percentages | Mode A running, Mode B running, Complete (all done), Error (replaced by error panel), Long wait (> 30 s adds a line) | Row state 150 ms; bar 300 ms; spinner 0.8 s; Clu thinking; celebrate 900 ms on completion then redirect; reduced motion static | Full-width card 640/600/358 px; stage rows stack; Clu 120→96 px | Custom `<ol>` + `.progress` + live region |
| **Accordion / disclosure** | FAQ, Low priority questions, client answers, guided prompts, mobile ToC | Native `<details>`: summary 48 px, 16 px 600, chevron `bi-chevron-down` 150 ms rotation; content 15–16 px secondary; divider 1 px | Closed, Open, Focus | Opens natively; chevron rotates 150 ms; no JS height animation; multiple can stay open | Full width | Native `<details><summary>` (preferred) or `.accordion` |
| **Error panel (analysis failed)** | Explain a failed analysis and offer recovery | Inside the loading card: 64 px icon circle (`#2B1517`, `bi-exclamation-octagon`), H2 "We could not finish the analysis.", text + plain reason, primary **Try Again**, secondary **Back to Projects**; Clu concerned | Default, Retrying (returns to loading) | Fade 200 ms; focus moves to H2; no shake/red flash | Buttons full width mobile | Custom panel inside card |
| **Offline banner** | Tell the user the connection is down | Full-width bar under the nav/top bar; bg `#2A1F0B`, border-bottom `#6B4A12`, text `#FBBF24`, `bi-wifi-off` 16 px; 13–14 px; dismiss not allowed while offline | Appears on `offline`, hides on `online` | Slide down 200 ms; `role="status"` announced once; server actions disabled | Same full width; text wraps | Custom banner in layout |

---

## 6. Required component checklist (Section 11 of the brief)

| Required item | Where in this library |
|---|---|
| Navbar | Public navbar · Top bar |
| Sidebar | App sidebar |
| Buttons | Buttons (primary, secondary, ghost, danger, disabled, loading, icon) |
| Cards | Cards (base), Role/path cards, Stat card, Result card, Question card, Empty state, Brief section field |
| Modals | Modal, Confirmation dialog, Copy fallback modal |
| Toast notifications | Toast |
| Forms | Text input, Password input + strength, Textarea + counter, Select, Checkbox, Radio cards, Search, Switch, Guided prompts |
| Dropdowns | Dropdown / overflow menu, Select, Avatar menu |
| Tabs | Tabs / filter pills; Profile/Settings link tabs |
| Progress indicators | Progress bar, Stepper, Loading stage list |
| Loading indicators | Spinner, Skeleton loader, Loading stage list, Button loading state |
| Tooltips | Tooltip / popover |
| Status badges | Status badge, Project status badge, Priority chip |
| Empty states | Empty state pattern + examples in Files 05–08 |
| Confirmation dialogs | Confirmation dialog (project delete, account delete, checklist update), Delete modals |

---

## 7. Reuse rules and anti-patterns

| Do | Do not |
|---|---|
| Reuse `Status badge` for every Confirmed/Unclear/Missing/TBC state | Create one-off coloured pills |
| Use one primary button per page/section | Use filled indigo buttons for secondary actions |
| Use `<details>` for accordions and disclosures | Build custom height-animating accordions |
| Use Bootstrap for modal/dropdown/offcanvas behaviour | Import a second UI kit or animation library |
| Use real `<button>`/`<a>`/`<input>` elements | Use clickable `<div>`s or placeholder-only labels |
| Use Bootstrap Icons | Mix icon packs or use emoji |
| Keep 44 × 44 px hit areas | Shrink icon buttons to 24 px |
| Keep one card style (radius 16, border, padding 24/16) | Invent new card radii, shadows or gradients per page |
| Show "To be confirmed" for unknown brief fields | Leave fields blank or fill them with AI guesses |

---

## 8. Figma component set list (to build in Phase 2/3)

| Component set | Properties / variants |
|---|---|
| `Button` | Variant = Primary, Secondary, Ghost, Danger outline, Danger solid, Icon; State = Default, Hover, Focus, Active, Disabled, Loading; Size = MD (44), LG (48); Icon = None, Left, Right |
| `Link` | Type = Inline, Nav, Standalone ghost; State = Default, Hover, Focus, Visited |
| `Input` | Type = Text, Password (with toggle), Search, Textarea, Select; State = Default, Hover, Focus, Filled, Error, Disabled, Read-only |
| `Password strength` | Level = Hidden, Weak, Fair, Good, Strong |
| `Checkbox` / `Radio` / `Switch` | State = Default, Hover, Focus, Checked/On, Disabled, Error; Context = Selection (indigo), Done (green) |
| `Role card` | Device = Desktop, Mobile; State = Default, Hover, Selected, Focus |
| `Badge` | Kind = Confirmed, Unclear, Missing, TBC, Info, Draft, Analysed, Brief ready, Approved, Archived, Priority High, Priority Medium, Priority Low, Neutral tag |
| `Card` | Type = Base, Role (interactive), Stat, Result (Confirmed/Unclear/Missing), Question (Open/Editing/Resolved), Empty, Paper (brief), Auth; State = Default, Hover, Focus, Selected |
| `Quote block` | Type = Evidence, Missing; State = Default, Highlighted |
| `Navbar` | Device = Desktop, Mobile; State = Default, Scrolled, Drawer open |
| `Sidebar` | Item state = Default, Hover, Active, Focus; Device = Desktop, Drawer |
| `Top bar` | State = Default, Menu open, Mobile |
| `Stepper` | Step state = Done, Current, Available, Locked; Device = Desktop, Mobile |
| `Tabs / Filter` | State = Default, Hover, Active, Focus; With count |
| `Modal` | Type = Standard, Confirmation (project delete), Confirmation (account delete with type-to-confirm), Copy fallback, Change password; Device = Desktop, Mobile sheet |
| `Dropdown menu` | State = Closed, Open; Item = Default, Hover, Danger |
| `Toast` | Type = Success, Error, Info, With action |
| `Alert` | Type = Info, Success, Warning, Error, Offline |
| `Tooltip` | Placement = Top, Bottom, Left, Right |
| `Progress` | Type = Determinate, Indeterminate; Value states 0/20/40/60/80/100% |
| `Spinner` / `Skeleton` | Size = 16, 24, 32; skeleton types = stat, row, card |
| `Loading stage list` | Mode = A (real stages), B (indeterminate); Step state = Pending, Active, Done; State = Running, Complete, Error, Long wait |
| `Empty state` | Type = Dashboard, My Projects, Questions, Brief, Checklist, Search no results, All done |
| `Checklist row` | State = To do, Done, Pending, Hover, Error; Device = Desktop, Mobile |
| `Project row` | Device = Desktop, Mobile; Brief variant |
| `Mascot` | Mood = Neutral, Curious, Thinking, Happy, Celebrating, Gentle, Concerned; Size = 240, 160, 120, 96, 80, 72 |
| `Hero example panel` | State = Step 0–5, Final, Mobile final, Reduced motion |

**Component QA before Phase 3:** every component set has all states; auto layout is used (no absolute positioning except the mascot and decorative hero elements); text uses text styles; colours use variables; component names follow `Component/Variant/State`; no detached copies on final pages (use instances).

Next: **File 11 — Responsive Design and Accessibility Guidelines**.
