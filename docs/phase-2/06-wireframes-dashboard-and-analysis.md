# CLARUS — Phase 2: Wireframes and High-Fidelity Specs — Dashboard and Analysis

**Deliverables:** 6. Dashboard wireframe · 7. Page wireframes · 8. High-fidelity UI direction · 9–11. Desktop, tablet and mobile layouts
**Pages in this file:** 5. Dashboard · 6. New Analysis · 7. Analysis Loading · 8. Analysis Results
**Status:** Draft. Design specification only. No application code.

---

## 0. App shell (used by Dashboard, New Analysis, Results, Questions, Brief, Checklist, My Projects, Project Details, Help when logged in, Profile & Settings)

```
┌─ SIDEBAR · 248 px fixed (≥992 px) ─┬─ TOP BAR · 64 px sticky ─────────────────────────────┐
│ [◈ CLARUS]                          │ [☰]  My Projects / E-commerce website / Results      │
│ Clarity.                            │                              [? Help]  [(H) Hamza ▾]  │
│                                     ├───────────────────────────────────────────────────────┤
│ ▸ Overview                          │  MAIN · max 1120 px · padding 32 px desktop / 16 mobile│
│ + New Analysis                      │                                                       │
│ ▤ My Projects                       │  (page content)                                       │
│ ▯ My Briefs                         │                                                       │
│                                     │                                                       │
│ ─────────────────────────────       │                                                       │
│ ? Help Centre                       │                                                       │
│ ○ Profile                           │                                                       │
│ ⚙ Settings                          │                                                       │
│ ⇥ Log out                           │                                                       │
└─────────────────────────────────────┴───────────────────────────────────────────────────────┘
```

### 0.1 Sidebar specification

| Item | Rule |
|---|---|
| Width / background | 248 px; `surface/sidebar` `#0B101C`; 1 px right border `border/subtle`; fixed full height on ≥992 px. |
| Logo block | 72 px tall, 20 px left padding: full logo (28 px mark + 20 px wordmark); micro-tagline "Clarity." 12 px `text/muted` under the wordmark. Links to `/dashboard/`. |
| Items | 44 px tall, 8 px vertical gap? Use 4 px gap; 12 px radius; 16 px side padding; 20 px icon + 12 px gap; 15 px Inter 500; `text/secondary`. |
| Main items (freelancer) | Overview (`bi-grid-1x2`, `/dashboard/`) · New Analysis (`bi-plus-circle`, `/projects/new/`) · My Projects (`bi-folder2`, `/projects/`) · My Briefs (`bi-file-earmark-text`, `/projects/?view=briefs`) |
| Main items (client) | Overview · **New Project** (`bi-plus-circle`, `/projects/new/`) · My Projects · My Briefs |
| Bottom group | Divider (1 px, 16 px margin); Help Centre (`bi-question-circle`, `/help/`) · Profile (`bi-person`, `/profile/`) · Settings (`bi-gear`, `/settings/`) · Log out (`bi-box-arrow-right`, POST form, same item style). |
| Hover | Background `surface/elevated`, text `text/primary`. |
| Active | Background `brand/soft` `#1A1F45`; 3 px left bar `brand/500`; icon `brand/400`; text `#F8FAFC`; `aria-current="page"`. |
| Focus | Focus ring inset so it is visible inside the sidebar. |
| Tablet / mobile (<992 px) | Sidebar becomes an off-canvas drawer from the left: width `min(280px, 84vw)`, `surface/sidebar`, overlay `surface/overlay`; opens from the top-bar hamburger (44 px, `aria-expanded`, `aria-controls`). Focus trap, Esc closes, backdrop closes, link click closes, focus returns to the hamburger. Body scroll locks while open. |
| Log out | Real `<form method="post">` with CSRF + button styled as a sidebar item (not a link). |
| Keyboard | Skip link "Skip to main content" is the first focusable element; sidebar comes next; then top bar; then main content. |

### 0.2 Top bar specification

| Item | Rule |
|---|---|
| Height | 64 px; sticky at `top: 0`; background `rgba(8, 11, 20, 0.90)` with 8 px backdrop blur; bottom border `border/subtle`; z-index 100. |
| Left | Hamburger (only <992 px) + breadcrumb. Dashboard has no breadcrumb: show a small page label "Overview" (15 px 600) instead. |
| Breadcrumb | 14 px; separator `bi-chevron-right` 12 px `text/muted`; links `text/secondary`, hover `text/primary`; current page `text/primary` 500, not a link. Long project titles truncate at 32ch with a tooltip showing the full title. |
| Right | Help icon link (44 px, `bi-question-circle`, `aria-label="Help Centre"`, tooltip) + avatar button (36 px circle in `brand/soft` with user initials in `brand/300` 13 px 600; 44 px hit target). |
| Avatar menu | Dropdown 220 px: name + email (non-clickable header, truncated), divider, Profile, Settings, divider, Log out (POST). Role badge under the name. Opens on click/Enter/Space; arrow keys move; Esc closes and returns focus. |
| No global search | Not in the MVP. No notification bell. Fewer things to confuse (Phase 1 File 07). |

---

## 1. Dashboard — `/dashboard/`

### 1.1 Purpose

The home base. The user sees status at a glance, starts a new analysis, and returns to recent work.

| Question | Answer |
|---|---|
| Where am I? | My workspace overview. |
| What can I do here? | See counts, recent projects, quick actions and getting-started steps. |
| What should I do next? | **New Analysis** (or the empty-state primary if there are no projects). |

**Role labels:**

| Element | Freelancer / team / agency | Client |
|---|---|---|
| Greeting | "Welcome back, Hamza" | "Welcome back, Ayesha" |
| Primary button | **New Analysis** | **Describe My Project** |
| Stat labels | Total Projects · Completed Analyses · Pending Clarifications · My Briefs | My Projects · Analyses · Questions to Answer · My Briefs |
| Recent list | Recent projects | Your projects |
| Empty-state text | "Your workspace is ready. Start by analysing your first project request." | "Your workspace is ready. Start by describing your first project idea." |

### 1.2 Desktop wireframe (content area)

```
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ Welcome back, Hamza  [Freelancer]                                  [ + New Analysis ]        │
│ Here is what needs your attention today.                                                     │
│                                                                                              │
│ ┌─ Total Projects ────┐ ┌─ Completed Analyses ─┐ ┌─ Pending Clarifications ─┐ ┌─ My Briefs ─┐ │
│ │ 4                   │ │ 5                    │ │ 3                        │ │ 2           │ │
│ │ [folder]            │ │ [check-circle]       │ │ [question-circle]        │ │ [file-text] │ │
│ │ Across all requests │ │ Finished analyses    │ │ High & Medium questions  │ │ Ready to    │ │
│ │                     │ │                      │ │ still open               │ │ share       │ │
│ └─────────────────────┘ └──────────────────────┘ └──────────────────────────┘ └─────────────┘ │
│                                                                                              │
│ ┌─ Getting started (dismissible, shown until dismissed) ──────────────────────────────────┐  │
│ │ GETTING STARTED                                                                    [✕]  │  │
│ │ ① Create account ✓ ──── ② Analyse a request ──── ③ Review questions & share your brief  │  │
│ │ ( Try a Sample )                                                                         │  │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘  │
│                                                                                              │
│ ┌─ Recent projects (2/3 width) ─────────────────────┐ ┌─ Quick actions (1/3) ─────────────┐  │
│ │ RECENT PROJECTS                       View all →   │ │ TRY NEXT                          │  │
│ │ ┌────────────────────────────────────────────────┐ │ │ ↗ Try a Sample                    │  │
│ │ │ [E] E-commerce website            [Analysed]   │ │ │ ▤ View all projects               │  │
│ │ │     "I need a modern e-commerce..."  2h ago  → │ │ │ ? Open Help Centre                │  │
│ │ ├────────────────────────────────────────────────┤ │ │ ▯ My Briefs                       │  │
│ │ │ [B] Booking app                 [Brief ready]  │ │ │                                   │  │
│ │ │     "I need an app for booking..."   1d ago  → │ │ │ (links are 44 px rows, not        │  │
│ │ └────────────────────────────────────────────────┘ │ │  filled buttons)                  │  │
│ └────────────────────────────────────────────────────┘ └───────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 1.3 Empty-state wireframe (first-time user or zero projects)

```
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ Welcome back, Hamza  [Freelancer]                                                            │
│ Here is what needs your attention today.                                                     │
│                                                                                              │
│ ┌─ stat 0 ─┐ ┌─ stat 0 ─┐ ┌─ stat 0 ─┐ ┌─ stat 0 ─┐                                           │
│                                                                                              │
│ ┌─ Empty state (2/3) ───────────────────────────────┐ ┌─ Quick actions (1/3) ─────────────┐  │
│ │              (( Clu · gentle · 96 px ))            │ │ TRY NEXT                          │  │
│ │           Your workspace is ready.                 │ │ ↗ Try a Sample                    │  │
│ │   Start by analysing your first project request.   │ │ ▤ View all projects               │  │
│ │                                                    │ │ ? Open Help Centre                │  │
│ │   ① Create account ✓   ② Analyse a request         │ │                                   │  │
│ │   ③ Review questions & share your brief            │ │                                   │  │
│ │                                                    │ │                                   │  │
│ │        [ Create Your First Analysis → ]            │ │                                   │  │
│ │              ( Try a Sample )                      │ │                                   │  │
│ └────────────────────────────────────────────────────┘ └───────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

- In the empty state, the header **New Analysis** button is hidden so the page has one primary button (inside the empty state). Client primary in the empty state: **Create Your First Project** → `/projects/new/` (the header uses **Describe My Project**; the first-run empty state uses the friendlier **Create Your First Project**). Empty text: "Start by describing your first project idea."
- If the user has dismissed Getting Started and has no projects, the empty state still shows (it is not dismissible).

### 1.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Background | `surface/base`; content cards `surface/card`; sidebar `surface/sidebar`. |
| Header | H1 "Welcome back, {display name}" (`type/h1` 30–36 px in app; use 32 px desktop, 28 px mobile) + role chip (neutral chip: role label, small `bi-person` icon). Subline 15 px `text/secondary`. Primary button top-right (desktop) / full-width below the greeting (mobile). |
| Stat cards | 4 equal cards (`surface/card`, radius 16, border, padding 20). Label 13 px `text/secondary`; number `type/stat` 36 px Manrope 800 `text/primary` (tabular); icon 20 px in a 36 px `brand/soft` tile at the top-right or right; helper line 13 px `text/muted`. Display-only in the MVP (no pointer, no hover lift) — there are no filtered destination views for two of the counts yet. |
| Counts logic | Total Projects = all non-archived projects (archived excluded; if archived exist, add "Archived: n" to helper). Completed Analyses = analyses with status completed. Pending Clarifications = open High + Medium questions across the user's projects. My Briefs = projects with a latest brief. |
| Getting Started | `surface/card`, border, radius 16, padding 20–24; overline "GETTING STARTED"; 3 steps in a row (desktop) / vertical (mobile): 28 px circles with number or check; labels 14 px; step 1 done (green check `confirmed`), step 2 active if no completed analysis (indigo ring), step 3 active if analysis exists but no brief. Secondary "Try a Sample" (44 px). Dismiss X 44 px top-right, `aria-label="Dismiss getting started"`. Dismissal stored in `localStorage` key `clarus.gettingStarted.dismissed` and can be reset in Settings → Preferences. |
| Recent projects | Card radius 16, border; header row: overline "RECENT PROJECTS" + "View all projects" link (brand/400, 44 px target) → `/projects/`. Rows 64 px min, 1 px divider; initial tile 36 px (`brand/soft`, radius 10, letter or type icon), title 15 px 600, request preview 13 px muted (one line, ellipsis + title tooltip), status badge, updated date 13 px muted, chevron. Row hover `surface/elevated`; whole row is a link to `/projects/<id>/` with a visible focus ring. Max 5 rows. |
| Project status badges | Draft: neutral chip `bi-pencil` "Draft" (`#CBD5E1` on `#172033` border `#33455F`). Analysed: info chip `bi-check2-circle` "Analysed" (cyan tint). Brief ready: indigo chip `bi-file-earmark-check` "Brief ready" (`#A5B4FC` on `brand/soft` border `brand-soft-border`). Approved: confirmed chip "Approved". Archived: muted chip "Archived". All icon + word. |
| Quick actions | Card radius 16, border, padding 20; overline "TRY NEXT"; 4 ghost rows 44 px: Try a Sample (`bi-lightning-charge`, → `/projects/new/?sample=ecommerce`), View all projects (`bi-folder2`, → `/projects/`), Open Help Centre (`bi-question-circle`, → `/help/`), My Briefs (`bi-file-earmark-text`, → `/projects/?view=briefs`). Rows highlight on hover; no filled buttons. |
| Density | Content max 1120 px; gap 24 px; compact enough that the dashboard fits on one 1440 × 900 screen without scrolling. |

### 1.5 States

| State | Display |
|---|---|
| Default (has projects) | Greeting + primary, 4 stat cards, Getting Started (if not dismissed), Recent projects (up to 5), Quick actions. |
| Empty (0 projects) | Greeting (no header primary), stat cards showing 0, empty-state card with Clu (primary CTA + Try a Sample), Quick actions. Recent list hidden. |
| Getting Started dismissed | Card hidden; Recent projects spans 2/3 width as usual. |
| Loading (if fetched) | Skeleton: 4 stat blocks (120 px), 1 card block, 5 list rows; shimmer 1.4 s; `aria-busy="true"`. Server-rendered pages skip this state. |
| Error | Inline alert card replacing the main grid: `bi-exclamation-octagon` + "We could not load your projects. Refresh the page." + **Try Again** (secondary, reloads) + Help link. Stat cards hidden or show "—". Header remains. |
| Archived projects present | Archived projects are excluded from Total Projects and Recent projects; helper line on Total Projects: "Archived: 2". |
| Client role | Labels in 1.1 apply. |

### 1.6 Interactions and motion

- Primary button → `/projects/new/` (full page load).
- Stat cards: display-only, no hover lift; tooltip on Pending Clarifications explains "High and Medium questions that are still open across your projects."
- Recent rows open Project Details. Hover background 150 ms. Focus ring visible; row is a real link.
- Getting Started: step circles update with data; if the user already has a completed analysis but no brief, step 2 is done and step 3 active.
- Dismiss: card fades/collapses (avoid height animation: remove immediately and fade content 150 ms); toast "Getting started hidden. Show it again in Settings." with Undo (restores).
- "Try a Sample": if no projects, goes to `/projects/new/?sample=ecommerce` (prefilled, not auto-submitted). If the user already has projects, same behaviour (they review the sample before analysing). 
- Page load reveal: optional 120 ms content fade (File 04). No stagger on the dashboard; it is a workspace, not a landing page.
- Reduced motion: no fades except instant state changes.

### 1.7 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Shell | Sidebar fixed 248 px; top bar 64 px | Sidebar drawer (<992); at 992–1199 sidebar fixed 248 px | Sidebar drawer; top bar with hamburger |
| Greeting + CTA | Greeting left, primary right | Same | Stacked; primary full width below subline |
| Stat cards | 4 in a row | 2 × 2 | 2 × 2; number 30 px; helper text wraps |
| Getting Started | 3 steps in a row | 3 steps in a row (14 px text) | Steps stacked vertically; Try a Sample secondary |
| Main grid | 2/3 recent + 1/3 quick actions | Stacked: recent then quick actions as a 2-col list | Stacked; quick action rows full width |
| Recent rows | Title, preview, badge, date, chevron | Same, preview hidden below 992 if tight | Badge and date under the title; chevron hidden; preview one line |
| Empty state | 2/3 card + quick actions | Stacked | Clu 80 px; full-width buttons |

### 1.8 Accessibility

- One `<h1>`: "Welcome back, {name}". Stat cards use `<dl>` or heading + number; numbers readable in order.
- Sidebar `<nav aria-label="Workspace">`; active item `aria-current="page"`.
- Stat cards are not focusable (display-only) — no fake buttons.
- Recent projects is a list of links; each row has an accessible name that includes the title and status (the visible text is enough).
- Dismiss button has `aria-label`; toast/announcement via `role="status"`.
- Skeleton has `aria-busy="true"`; focus is not moved by loading.
- Status badges are icon + word; hover tooltips are not the only place for information.

---

## 2. New Analysis — `/projects/new/`

### 2.1 Purpose

Collect the client request (or the client's own idea) and start the analysis.

| Question | Answer |
|---|---|
| Where am I? | The request input page. |
| What can I do here? | Paste a message, add an optional title and type, try a sample, and start the analysis. |
| What should I do next? | **Analyse Request** (disabled until the text is 30–5,000 characters). |

**Access:** login required. **Edit mode:** `/projects/<id>/edit-request/` uses the same form with a notice and the primary label **Save & Analyse** (see 2.7).

**Role labels:**

| Element | Freelancer / team / agency | Client |
|---|---|---|
| H1 | New Analysis | Describe Your Project |
| Subline | "Paste the request you received. CLARUS will show what is clear, unclear and missing." | "Describe your idea in your own words. CLARUS will show what is clear, unclear and missing." |
| Textarea label | Client request | Your project idea |
| Helper | "Paste the message exactly as you received it. Do not add details the client did not write." | "Write what you have in mind. Do not worry about perfect wording — CLARUS will help you find the gaps." |
| Primary | **Analyse Request** | **Analyse My Project** |
| Cancel | → Dashboard | → Dashboard |

### 2.2 Desktop wireframe

```
Breadcrumb: Dashboard / New Analysis
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ New Analysis                                                                                 │
│ Paste the request you received. CLARUS will show what is clear, unclear and missing.          │
│                                                                                              │
│ ┌─ FORM · 62% ───────────────────────────────────────────┐ ┌─ HELPER PANEL · 38% (sticky) ─┐ │
│ │ Project title (optional)      Project type (optional)   │ │ WHAT CLARUS WILL CHECK         │ │
│ │ [ e.g. E-commerce website   ] [ Web app              ▼ ]│ │ ✓ Confirmed facts              │ │
│ │ We'll create a title from your request if you leave it  │ │   The client clearly said this. │ │
│ │ empty.                                                  │ │ ! Unclear words                │ │
│ │                                                         │ │   Mentioned, but needs detail. │ │
│ │ Client request *                                        │ │ ✕ Missing details              │ │
│ │ Paste the message exactly as you received it.           │ │   Not mentioned by the client. │ │
│ │ ┌─────────────────────────────────────────────────────┐ │ │ ? Questions & brief            │ │
│ │ │ I need a modern e-commerce website for my clothing  │ │ │   Ready to review and share.   │ │
│ │ │ business. Add payment options and complete it ASAP. │ │ │                                │ │
│ │ │                                                     │ │ │ WHAT HAPPENS NEXT              │ │
│ │ │                                                     │ │ │ ① Analyse  ② Results           │ │
│ │ └─────────────────────────────────────────────────────┘ │ │ ③ Questions  ④ Brief ⑤ Checklist│ │
│ │ 0 / 5,000 characters                         < Clear >  │ │                                │ │
│ │ At least 30 characters.                                 │ │ TIPS FOR A GOOD REQUEST        │ │
│ │                                                         │ │ · Paste the exact words.        │ │
│ │ Try a sample: ( E-commerce ) ( Portfolio ) ( Booking )  │ │ · Add only what the client said.│ │
│ │                                                         │ │ · Do not invent a deadline.     │ │
│ │ [ Analyse Request → ]                     < Cancel >    │ │                                │ │
│ └─────────────────────────────────────────────────────────┘ └────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Client guided prompts:** on the client role, a collapsible "Help me write it" card appears above the textarea (collapsed by default on mobile, expanded on desktop if the textarea is empty). Fields: "What are you building?" (input), "Must-have features" (2-row textarea), "When do you need it?" (input, placeholder "e.g. end of March"), "Budget (optional)" (input, placeholder "e.g. Rs 150,000 or not sure"). Secondary button **Put it in my request** composes 2–4 plain sentences into the textarea (replacing empty text or appending when the textarea already has content — ask with a small inline choice? Simpler: appends below with a blank line and focuses the textarea; toast "Draft added. Edit it as you like."). The guided fields are not saved separately; only the textarea text is submitted. This implements the "guided form" in D-08 without a second pipeline.

### 2.3 Mobile wireframe (390 px)

```
┌─ TOP BAR ─────────────────────────────┐
│ [☰] Dashboard / New Analysis   [?] (H)│
├─ MAIN ────────────────────────────────┤
│ New Analysis                          │
│ Paste the request you received...     │
│                                       │
│ [Help me write it ▾]  (clients only;  │
│  collapsed)                           │
│                                       │
│ Project title (optional)              │
│ [ e.g. E-commerce website          ]  │
│ Project type (optional)               │
│ [ Web app                        ▼ ]  │
│                                       │
│ Client request *                      │
│ Paste the message exactly as received.│
│ ┌───────────────────────────────────┐ │
│ │ I need a modern e-commerce ...    │ │ 240 px min
│ │                                   │ │
│ └───────────────────────────────────┘ │
│ 0 / 5,000 characters                  │
│ At least 30 characters.               │
│ Try a sample:                         │
│ (E-commerce) (Portfolio) (Booking)    │ chips wrap
│ [ Analyse Request → ]                 │ full width 48 px
│ < Cancel >                            │
│ ┌─ What CLARUS will check ▾ ────────┐ │ helper panel below
│ │ ✓ Confirmed  ! Unclear  ✕ Missing │ │ (plain card, not sticky)
│ └───────────────────────────────────┘ │
└───────────────────────────────────────┘
```

### 2.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Content grid | ≥1200 px: 12-col grid, form spans 7.5 cols (62%), helper panel 4.5 cols (38%), 24 px gap. 992–1199: 7/5 columns. <992: single column; helper panel after the form. |
| Form container | The form sits in a `surface/card` panel, radius 24, border, padding 24 desktop / 16 mobile. Helper panel: `surface/card`, radius 16, border, padding 24; sticky at top 88 px on ≥992 px. |
| Inputs | Project title: label "Project title (optional)", helper "We'll create a title from your request if you leave it empty.", placeholder "e.g. E-commerce website"; max 150 chars, counter hidden. Project type: select with options "Not sure" (default, value `unsure`), "Web app", "E-commerce", "Mobile app", "Other"; 48 px tall. Both fields side by side ≥768 px, stacked mobile. |
| Textarea | Label "Client request *" (client: "Your project idea *") 14 px 600; helper text above or below label, 14 px `text/secondary`; textarea min-height 300 px desktop / 240 px mobile, `surface/subtle`, border `border/input`, radius 12, padding 14 px, 16 px text, line-height 1.6, resize vertical, placeholder is the e-commerce sample in `text/muted`. Character counter right-aligned under the textarea: "0 / 5,000 characters" (tabular). Helper "At least 30 characters." on the left. |
| Counter states | 0–4,499: `text/muted`; 4,500–5,000: `#FBBF24` (amber) + helper "You are close to the limit."; at 5,000: `#FBBF24` + helper "You have reached the 5,000 character limit."; over 5,000 (paste): counter `#FCA5A5` + error "The request is too long by X characters." Submit disabled. |
| Sample row | Label "Try a sample:" 14 px secondary + 3 secondary chips/buttons 44 px min height, 14 px, with `bi-lightning-charge` or none: "E-commerce", "Portfolio", "Booking app". These are secondary small buttons, not filled. |
| Clear | Ghost button with `bi-x-lg` "Clear", 44 px, placed beside the counter row (right). If text is empty, hidden or disabled. Clears text + resets counter, keeps optional title/type, focuses textarea, shows toast "Request cleared." with Undo (5 s). |
| Primary | **Analyse Request** (client: **Analyse My Project**), 48 px, auto width desktop, full width mobile, with arrow-right icon. Disabled when trimmed text < 30 or > 5,000 characters; helper directly below the button (or beside on desktop): "Add at least 30 characters to continue." When disabled, the button has `aria-disabled="true"` and `title`/tooltip with the same reason. |
| Cancel | Ghost link `< Cancel` → `/dashboard/`; in edit mode → `/projects/<id>/`. If there are unsaved changes in edit mode or after typing, show a confirm dialog "Discard this request?" with Keep editing / Discard. |
| Helper panel content | Title "WHAT CLARUS WILL CHECK"; four rows, each with a status-style icon + word + one line: Confirmed (`bi-check-circle-fill`, green tint icon), Unclear (`bi-exclamation-triangle-fill`, amber), Missing (`bi-x-circle-fill`, red), Questions & brief (`bi-question-circle-fill`, indigo/cyan). These are **legends**, not live results — do not use live-result badges that look clickable. Then "WHAT HAPPENS NEXT" 5 mini steps: Analyse → Results → Questions → Brief → Checklist (list, 13 px). Then "TIPS FOR A GOOD REQUEST" 3 bullets 13–14 px secondary. Optional small "Try the sample to see what a good request looks like." |
| Info banner (edit mode) | `surface/subtle` info alert with `bi-info-circle` (cyan): "This will save request version {n+1} and start a new analysis. Your old results stay saved in the project history." |
| Loading | Button spinner + "Saving…" then page navigates to the loading screen. Fields disabled; button width steady. |

### 2.5 States

| State | Display |
|---|---|
| Default (empty) | Placeholder visible; counter 0 / 5,000; helper "At least 30 characters."; primary disabled; sample chips; helper panel. |
| Typing | Counter updates live; at ≥30 chars and ≤5,000 the primary enables; errors clear as the user fixes them. |
| Too short (on submit/blur) | Error under the textarea: `bi-exclamation-circle` + "Add a little more detail. The request must be at least 30 characters." Keep the text. Primary stays disabled. |
| Too long | Error under the textarea: "The request is too long by X characters." Counter red. Submit disabled. |
| Only spaces | Treated as empty (<30 after trim): "Add a little more detail. The request must be at least 30 characters." |
| Sample loaded | Textarea filled with the sample text; counter updates; primary enabled; toast "Sample request loaded. You can edit it." with Undo (5 s). |
| Clear | Textarea empty; primary disabled; focus on textarea; toast "Request cleared." with Undo. |
| Saving | Button spinner "Saving…"; fields disabled; on success → loading screen. |
| Save error | Inline alert at the top of the form: "We could not save your request. Please try again." + all values kept; focus alert. |
| Guided prompts (client) | Fields empty until typed; "Put it in my request" appends a plain draft; textarea focuses at the end; user can edit. If all 4 guided fields are empty, the button is disabled with helper "Fill at least one prompt to add it." |
| Edit mode | Info banner; pre-filled textarea; primary **Save & Analyse**; page title "Edit Request"; Cancel returns to Project Details. |
| Offline | Top banner "You are offline. Check your internet connection."; submit disabled. |

### 2.6 Interactions and motion

- Textarea auto-grows? No — fixed min-height with vertical resize (keeps layout stable).
- Character count uses `Intl.NumberFormat` for thousands separators, tabular figures.
- Ctrl/Cmd + Enter submits when valid; hint in helper: "Tip: press Ctrl + Enter to analyse." (optional, 13 px muted).
- Sample chips replace the textarea text. If the textarea already has text, the previous text is kept for Undo via the toast.
- Guided prompt append: 150 ms focus; no animation.
- Primary button: hover lift 1 px, active press; loading spinner.
- Clear and sample toasts: 4 s, with Undo button; pause on hover/focus.
- On submit, the page shows a loading button for the save step, then navigates. No exit fade.

### 2.7 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Layout | 62/38 columns, helper sticky | 60/40 columns, helper sticky | Single column; helper panel after the form |
| Title + type | 2 columns | 2 columns | Stacked |
| Textarea | 300 px min | 260 px min | 240 px min; 16 px text |
| Counter row | Counter + helper left, Clear right | Same | Same; wraps if needed |
| Sample chips | Row of 3 | Row of 3 | Wrap into 2 rows |
| Primary | Auto width | Auto width | Full width, 48 px |
| Helper panel | Full list | Full list | Condensed: check list visible; "What happens next" and tips in `<details>` collapsed |

### 2.8 Accessibility

- Visible `<label>` for title, type, textarea. Helper text and errors linked with `aria-describedby`; `aria-invalid` on the textarea when in error.
- Character counter in a polite live region? Do not announce every keystroke. Announce only at thresholds (4,500, 5,000, over limit) via `role="status"`.
- Primary button: real `disabled` attribute + helper; do not rely on colour/opacity alone.
- Sample chips are buttons (`type="button"`), 44 px tall. Guided prompts have labels.
- Error alert at the top of the form has `role="alert"` and `tabindex="-1"`; focus moves there on submit failure; field error is linked.
- Textarea 16 px on mobile to prevent iOS zoom; no autofocus on mobile.

---

## 3. Analysis Loading — `/projects/<id>/analysis/<analysis_id>/loading/`

### 3.1 Purpose

Show honest progress while CLARUS runs the analysis in one synchronous request (D-13). Keep the user calm, explain what is happening, never fake progress.

| Question | Answer |
|---|---|
| Where am I? | The analysis is running for my saved request. |
| What can I do here? | Watch the real stages. Keep the tab open. |
| What should I do next? | Wait for the results. If it fails, **Try Again** or **Back to Projects**. |

**Access:** owner only. **No sidebar** — a focused, full-screen state.

**Backend note:** Stage progress needs the `stage` field on `Analysis` and the optional status endpoint from Phase 1 File 09 (`GET /analyses/<id>/status/`). The analysis still runs synchronously (no task queue). If the team does not implement stage updates, the page uses **Mode B** (honest indeterminate state). Both modes are specified in File 04, Section 8. This is design assumption A-01 in File 00.

### 3.2 Desktop wireframe

```
┌─ FOCUSED PAGE (no sidebar) ─────────────────────────────────────────────────────────────────┐
│ [◈ CLARUS]  (not a link while running)                                                      │
│                                                                                             │
│                 ┌────────────────────────────────────────────────┐                          │
│                 │ E-commerce website for clothing business       │                          │
│                 │ [● Analysing request]                          │                          │
│                 │                                                │                          │
│                 │                  (( Clu ))                      │                          │
│                 │           Building clarity from                │                          │
│                 │              your request.                     │                          │
│                 │                                                │                          │
│                 │  ✓  1. Reading your request                    │                          │
│                 │  ◌  2. Finding requirements           ← active  │                          │
│                 │     Pulling out features, dates and limits.    │                          │
│                 │  ○  3. Spotting unclear words                  │                          │
│                 │  ○  4. Checking missing details                │                          │
│                 │  ○  5. Preparing questions and your brief      │                          │
│                 │                                                │                          │
│                 │  [███████░░░░░░░░░░░░░░░░░░░░]  Stage 2 of 5   │                          │
│                 │  (no percentage text)                          │                          │
│                 │                                                │                          │
│                 │  This usually takes 10–30 seconds.             │                          │
│                 │  Keep this tab open. Your request is saved.    │                          │
│                 └────────────────────────────────────────────────┘                          │
└─────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Mode B wireframe change:** replace the 5-stage list with a neutral list under the heading "What CLARUS is checking" (icons only, no check marks, no active row) and the bar becomes an indeterminate sweep with the label "Analysing your request…". No "Stage X of 5". No percentage.

### 3.3 Mobile wireframe (390 px)

```
┌──────────────────────────────┐
│ [◈ CLARUS]                   │
│ ┌──────────────────────────┐ │
│ │ [● Analysing request]    │ │
│ │ E-commerce website...    │ │
│ │        (( Clu )) 96 px   │ │
│ │  Building clarity from   │ │
│ │     your request.        │ │
│ │ ✓ 1. Reading your request│ │
│ │ ◌ 2. Finding requirements│ │
│ │   Pulling out features...│ │
│ │ ○ 3. Spotting unclear... │ │
│ │ ○ 4. Checking missing... │ │
│ │ ○ 5. Preparing questions │ │
│ │ [██████░░░░░░░░░░░░]     │ │
│ │ Stage 2 of 5             │ │
│ │ This usually takes 10–30 │ │
│ │ seconds. Keep this tab   │ │
│ │ open. Your request is    │ │
│ │ saved.                   │ │
│ └──────────────────────────┘ │
└──────────────────────────────┘
```

### 3.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Background | `surface/base` + static hero spotlight at the top; no dot grid (calm). |
| Logo | Top-left at 24 px page padding, 72 px from the top; full lockup at 28 px mark; static (not a link while running; it becomes a link on the error state). |
| Card | Centered; max-width 640 px; `surface/card`; radius 24; 1 px border; `shadow/raised`; padding 32 desktop / 20 mobile; margin 48 px top/bottom. |
| Card top | Project title 13 px `text/secondary` (one line, ellipsis, title tooltip) + status chip `[● Analysing request]` (indigo dot + `#A5B4FC` text on `brand/soft`, border `brand-soft-border`, no animation on the dot). |
| Clu | 120 px desktop / 96 mobile, centred; thinking expression; no pointer tracking while thinking (File 03). No bounce. |
| Heading | H1 "Building clarity from your request." Manrope 700, 28–32 px, centred. |
| Stage list | Max-width 440 px, centred; 5 rows, min-height 48 px, 8 px gap. Circle 28 px: pending = 1 px `#33455F` ring with number 13 px `text/muted`; active = 24 px indigo spinner ring (`brand/500` arc on `brand/soft` track) + label 15 px 600 `text/primary` + detail 13 px `text/secondary`; done = 28 px circle `#0D2B1E` with 16 px confirmed green check + label 15 px `text/secondary`. Rows are not interactive. |
| Progress — Mode A | Track 8 px `surface/subtle`, radius pill; fill `brand/500`, width = (confirmed stages done) / 5 × 100%. Label right/below: "Stage 2 of 5" 13 px 600 `text/secondary` (tabular). Fill animates 300 ms ease/out only when the number changes. No `%`. |
| Progress — Mode B | Track 8 px; a 35%-wide soft indigo highlight sweeps left → right every 1.6 s with a gentle ease-in-out; label "Analysing your request…". No stage numbers, no ticks. |
| Reassurance | 14 px `text/secondary`, centred, max 380 px: "This usually takes 10–30 seconds. Keep this tab open." + 13 px `text/muted`: "Your request is saved. If something fails, you can try again." |
| Complete state | All 5 rows done, bar full, Clu celebrates once (900 ms), live region "Analysis complete. Opening your results."; a **Open Results** primary appears for the last 500 ms and the page redirects; under reduced motion redirect immediately. If the redirect fails, the button stays. |
| Error state | Same card, stage list replaced: 64 px error icon circle (`#2B1517`, `bi-exclamation-octagon`), Clu concerned, H2 "We could not finish the analysis.", text "Your request is saved. Nothing was lost." + plain reason, primary **Try Again**, secondary **Back to Projects**. |
| Error reasons (plain) | Busy: "The AI service is busy right now." / Timeout: "The AI service took too long to answer." / Bad response: "We could not read the AI response safely." / Other: "Something went wrong on our side." Never show technical text, status codes or stack traces. |

### 3.5 States

| State | Display |
|---|---|
| Running — Mode A | Real stages tick only when the backend reports them; Clu thinking; stage caption live; polling every 800 ms. |
| Running — Mode B | Indeterminate bar + static "What CLARUS is checking" list + "Analysing your request…". No fake stage ticks. |
| Complete | All stages done, celebrate once, brief redirect. |
| Error | Error panel + Try Again (starts a new analysis from the same saved request) + Back to Projects. Header logo becomes a link. |
| Long wait (> 30 s) | Add one extra sentence under the reassurance line: "Still working. Some requests take a little longer." No fake progress change. Keep the spinner. |
| Timeout (backend) | Show the error state with "The AI service took too long to answer." + Try Again. |
| Reduced motion | Static spinner ring/dot; no Clu animation; instant stage swaps; no bar sweep (Mode B bar static with label). |

### 3.6 Interactions and motion

- No user controls while running. Do not add a "Cancel" button (a synchronous request cannot be cleanly cancelled in the MVP).
- Stage changes fade the row label 150 ms; spinner runs while active; bar moves 300 ms.
- Error panel fades in 200 ms; focus moves to the error H2 (`tabindex="-1"`).
- Clu celebrate 900 ms; reduced motion: no animation, immediate redirect.
- Tab hidden: polling continues at a reduced rate or pauses and catches up on return (do not drop the final redirect). Use `visibilitychange` to re-check immediately when the tab returns.

### 3.7 Responsive behaviour

| Element | Desktop ≥992 | Tablet 768–991 | Mobile <768 |
|---|---|---|---|
| Card | 640 px centered, padding 32 | 600 px, padding 28 | Full width − 32 px, padding 20, radius 20 |
| Clu | 120 px | 112 px | 88–96 px |
| H1 | 32 px | 30 px | 26 px |
| Stage rows | 48 px, detail line visible on active | Same | 44 px min, 14 px labels; detail wraps |
| Progress | Full width of the stage list | Same | Same |
| Page padding | 24 px | 24 px | 16 px |

### 3.8 Accessibility

- Running container: `aria-busy="true"`. The page `<h1>` is the heading.
- Progress bar: `role="progressbar"`; Mode A `aria-valuemin="0" aria-valuemax="5" aria-valuenow` + `aria-valuetext="Stage 2 of 5: Finding requirements"`; Mode B has no `aria-valuenow`, `aria-valuetext="Analysing your request"`.
- Stage changes announced politely via `role="status" aria-live="polite" aria-atomic="true"` (one caption region, not each row).
- Error panel: `role="alert"` or focus on heading; buttons are real buttons; focus visible; Try Again is the only primary.
- No focusable elements while running, so keyboard users do not land in dead controls.
- Clu `aria-hidden="true"`; no information is lost without the mascot.
- Reduced motion: no spinner rotation (static ring + "Working…" text), no bar sweep, no bounce.

---

## 4. Analysis Results — `/projects/<id>/analysis/<analysis_id>/`

### 4.1 Purpose

Show what is confirmed, unclear and missing — with evidence — and lead to the questions. This is the core product page.

| Question | Answer |
|---|---|
| Where am I? | The results of one analysis (step 2 of 5). |
| What can I do here? | Read the summary, filter findings, see quotes in the original request, review vague words and contradictions. |
| What should I do next? | **View Clarification Questions**. Secondary: **Edit Request**. |

**Access:** owner only. **Role labels:**

| Element | Freelancer / team / agency | Client |
|---|---|---|
| Request panel title | Original request / Client request | Your request |
| Summary sentence | "We found 2 confirmed, 2 unclear and 6 missing items." | "We found 2 things you clearly said, 2 that need more detail and 6 that were not mentioned yet." |
| Results heading | Findings | Your results |
| Next-step line | "Next: review the questions to ask before you agree on scope." | "Next: review the questions to answer before you share your brief." |
| Primary button | **View Clarification Questions** | **See Questions to Answer** |

### 4.2 Desktop wireframe

```
Breadcrumb: My Projects / E-commerce website for clothing business / Results
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ E-commerce website for clothing business                              [✓ Analysis complete]  │
│ Analysed 25 Dec 2026 · Request v1            ( Edit Request )   < Back to Projects >          │
│                                                                                              │
│ ① Request ━━━ ② Results ━━━ ③ Questions ━━━ ④ Brief ━━━ ⑤ Checklist    (step 2 active)        │
│                                                                                              │
│ ┌─ Hint (dismissible) ─────────────────────────────────────────────────────────────────────┐ │
│ │ How to read this page: Confirmed = clearly said · Unclear = needs detail · Missing = not  │ │
│ │ mentioned yet. Click any quote to see it in the request.                            [✕]  │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                              │
│ We found 2 confirmed, 2 unclear and 6 missing items.                                          │
│ ┌─ All 10 ─┐ ┌─ ✓ Confirmed 2 ─┐ ┌─ ! Unclear 2 ─┐ ┌─ ✕ Missing 6 ─┐ ┌─ ? Questions 9 → ─┐  │
│ │ (active) │ │  (filter)        │ │  (filter)     │ │  (filter)      │ │  (link to page)   │  │
│ └──────────┘ └──────────────────┘ └───────────────┘ └────────────────┘ └───────────────────┘  │
│                                                                                              │
│ ┌─ ORIGINAL REQUEST · 38% · sticky ─┐ ┌─ RESULTS · 62% ───────────────────────────────────┐  │
│ │ CLIENT REQUEST       v1 · 100 ch  │ │ ✓ CONFIRMED REQUIREMENTS (2)                       │  │
│ │ ┌───────────────────────────────┐ │ │ ┌────────────────────────────────────────────────┐ │  │
│ │ │ "I need a modern e-commerce   │ │ │ │ [✓ Confirmed]  Project type                    │ │  │
│ │ │  website for my clothing      │ │ │ │ E-commerce website                             │ │  │
│ │ │  business. Add payment        │ │ │ │ Clear and specific: names the type of website. │ │  │
│ │ │  options and complete it ASAP."│ │ │ │ Client said: "e-commerce website"  [View]     │ │  │
│ │ │  ░░░░░ highlight ░░░░░        │ │ │ └────────────────────────────────────────────────┘ │  │
│ │ └───────────────────────────────┘ │ │ ┌────────────────────────────────────────────────┐ │  │
│ │ Highlighted words are quotes from │ │ │ [✓ Confirmed]  Domain                           │ │  │
│ │ the request.                      │ │ │ Clothing business                              │ │  │
│ │                                   │ │ │ Client said: "for my clothing business" [View] │ │  │
│ └───────────────────────────────────┘ │ └────────────────────────────────────────────────┘ │  │
│                                       │                                                    │  │
│                                       │ ! UNCLEAR REQUIREMENTS (2)                         │  │
│                                       │ ┌────────────────────────────────────────────────┐ │  │
│                                       │ │ [! Unclear]  Feature        [↑ High]           │ │  │
│                                       │ │ Payment options                                │ │  │
│                                       │ │ Client said: "Add payment options"       [View]│ │  │
│                                       │ │ Why unclear: No payment methods named.         │ │  │
│                                       │ │ Question: "Which payment methods do you want   │ │  │
│                                       │ │ to offer?"                        Open question →│ │  │
│                                       │ └────────────────────────────────────────────────┘ │  │
│                                       │ ┌────────────────────────────────────────────────┐ │  │
│                                       │ │ [! Unclear]  Deadline       [↑ High]           │ │  │
│                                       │ │ Complete ASAP                                  │ │  │
│                                       │ │ Client said: "complete it ASAP"          [View]│ │  │
│                                       │ │ Why unclear: "ASAP" has no date.               │ │  │
│                                       │ └────────────────────────────────────────────────┘ │  │
│                                       │                                                    │  │
│                                       │ ✕ MISSING INFORMATION (6)                          │  │
│                                       │ ┌────────────────────────────────────────────────┐ │  │
│                                       │ │ [✕ Missing]  Scope          [↑ High]           │ │  │
│                                       │ │ Product count                                  │ │  │
│                                       │ │ — Not mentioned by client                      │ │  │
│                                       │ │ Why it matters: It changes the catalog and     │ │  │
│                                       │ │ admin work.                                    │ │  │
│                                       │ │ Ask: "How many products do you plan to sell    │ │  │
│                                       │ │ at launch?"                         View question →│ │  │
│                                       │ └────────────────────────────────────────────────┘ │  │
│                                       │ (5 more missing cards ...)                         │  │
│                                       │                                                    │  │
│                                       │ VAGUE WORDS (2)                                    │  │
│                                       │ [! "modern"] "modern" — What style? Ask for refs.  │  │
│                                       │ [! "ASAP"] "ASAP" — No date. Ask for the exact day.│  │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘  │
│                                                                                              │
│ ┌─ NEXT STEP BAR (sticky bottom on mobile) ────────────────────────────────────────────────┐  │
│ │ Next: review the questions to ask before you agree on scope.                             │  │
│ │ ( Edit Request )                                   [ View Clarification Questions → ]    │  │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Contradiction callout (only when contradictions exist):** shown above the status groups when All is selected and at the top of the filtered view:

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ [⇄ Contradiction]  The client said two different things.                      │
│ "The website should have 5 pages."      ⇄      "The website must contain 8 pages." │
│ Ask which one is correct.                                   [ Open question → ] │
└──────────────────────────────────────────────────────────────────────────────┘
```

### 4.3 Mobile wireframe (390 px)

```
┌─ TOP BAR ─────────────────────────────┐
│ [☰] My Projects / E-commerce ... [?](H)│
├─ MAIN ────────────────────────────────┤
│ E-commerce website for clothing       │
│ business                  [✓ Complete]│
│ Analysed 25 Dec · v1                  │
│ [ Edit Request ]                      │
│ ① Request ━ ② Results ━ ③ Q ━ ④ B ━ ⑤ C│ horizontal scroll stepper
│ We found 2 confirmed, 2 unclear and   │
│ 6 missing items.                      │
│ [All 10][✓ 2][! 2][✕ 6]   Questions 9 →│ 2×2 tiles; tiles wrap
│ ┌─ ▸ Original request (collapsed) ──┐ │
│ │ Tap to show the full message       │ │ expands; highlights scroll
│ └───────────────────────────────────┘ │
│ ✓ CONFIRMED REQUIREMENTS (2)          │
│ ┌─ card ───────────────────────────┐  │
│ │[✓ Confirmed]  Project type       │  │
│ │E-commerce website                │  │
│ │Clear and specific: ...           │  │
│ │Client said: "e-commerce website" │  │
│ │[ View in request ]               │  │
│ └──────────────────────────────────┘  │
│ ! UNCLEAR REQUIREMENTS (2)            │
│ ... cards stack ...                   │
│ ✕ MISSING INFORMATION (6)             │
│ ...                                   │
│ VAGUE WORDS                           │
│ ...                                   │
│ ┌─ sticky bottom bar ──────────────┐  │
│ │ [ View Clarification Questions → ]│  │ full width
│ └──────────────────────────────────┘  │
└───────────────────────────────────────┘
```

### 4.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Background | `surface/base`; cards `surface/card`; request panel `surface/card` with the message text in a `surface/subtle` well. |
| Page header | H1 project title (`type/h1` 28–32 px in app; long titles wrap; max 2 lines on mobile). Meta line 13 px `text/muted`: "Analysed 25 Dec 2026 · Request v1". Status chip `[✓ Analysis complete]` (confirmed tint, icon + word). Secondary **Edit Request** (44 px) + ghost **Back to Projects**. |
| Stepper | 5 horizontal steps, 28 px circles + 14 px labels + 2 px connectors; rendered as a list (`aria-label="Project steps"`). Done = confirmed green check; current = indigo ring + bold label + `aria-current="step"`; available = `#33455F` ring + label; locked = lock icon + muted with tooltip. Labels: Request, Results, Questions, Brief, Checklist. On mobile: horizontal scroll with no page overflow, or compact "Step 2 of 5 · Results" + dots; choose horizontal scroll with snap and 44 px tap targets. |
| Summary sentence | 16 px `text/primary` (or 18 px), directly above the tiles. |
| Filter tiles | 5 tiles: All (count), Confirmed (icon + count), Unclear, Missing, Questions (count + arrow → questions page). Each status tile is a toggle button (`aria-pressed`) 44 px min height; `surface/card`, radius 12, border; label 13 px 600 + number 24 px Manrope 700 tabular; icon in status colour at the left. Active tile: border `brand/500`, background `brand/soft`, number `text/primary`. Inactive hover: border `border/strong`. The Questions tile is a link (not a filter) with `bi-arrow-right` and indigo accent. On mobile: 2 × 2 grid + All? Use a wrapping flex: All, Confirmed, Unclear, Missing in a 2 × 2 grid, then Questions as a full-width link row below. |
| Filtering | Clicking All/Confirmed/Unclear/Missing filters the right column and the summary line stays; group headers show only the selected status with its count. On mobile, filtering scrolls to the results heading (below the request accordion) without jumping the page harshly (use `block: "start"`). URL query `?status=unclear` is P1; MVP is client-side. Live region announces "Showing Unclear. 2 items." |
| Original request panel | ≥992 px: sticky at top 88 px, spans 5 of 12 columns; header overline "CLIENT REQUEST" (client: "YOUR REQUEST") + `v1 · 100 characters` 13 px muted; body 15 px/1.65 `text/primary` on `surface/subtle`, padding 16, radius 12; quoted text is the raw request; highlighted span: `<mark>` `#1E3A8A`, `#F8FAFC`, padding 1px 2px, radius 4, 1 px underline; footnote 13 px muted: "Highlighted words are quotes from the request." On <992 px: collapsible card above the results (`<details>` / button with chevron, default collapsed if the text is longer than 600 chars, open if a "View in request" is clicked). On open + highlight, scroll the mark into view and focus the panel heading or mark. |
| Results column | ≥992 px: 7 of 12 columns; sections stacked with 24 px gap; group header 13 px overline in `text/secondary` with icon + status word + count (e.g., "✓ CONFIRMED REQUIREMENTS (2)"); no big coloured section backgrounds. |
| Result card | `surface/card`, radius 16, border `border/subtle`, padding 18–20. Layout: top row badges (status badge + category tag on the left; priority chip on the right for Unclear/Missing when a linked question exists); title 17 px Inter 600 `text/primary`; explanation/why line 14 px `text/secondary` (label in 500 weight); quote block or "Not mentioned" line; suggested question row; action link. Cards never lift on hover; border → `border/strong` on hover/focus-within. |
| Status badge | Per File 02: Confirmed `#4ADE80` on `#0D2B1E` border `#1E6B45`; Unclear `#FBBF24` on `#2A1F0B` border `#6B4A12`; Missing `#FCA5A5` on `#2B1517` border `#6B262B`. Pill, 26 px tall, 12 px 600, 14 px icon + 6 px gap. |
| Category tag | Neutral chip: 12 px 500 `text/secondary`, `surface/subtle`, border `border/subtle`, radius pill, height 24 px. Categories: Project type, Domain, Feature, Deliverable, Date, Constraint, Responsibility, Scope, Quality. |
| Priority chip | Outlined/tinted chip (High red tint, Medium amber tint, Low slate tint) with icon + word (File 02). Shown only on Unclear/Missing cards that link to a question. |
| Quote block (Confirmed / Unclear) | `surface/subtle`, radius 8, padding 10 px 12 px, left border 3 px `brand/500`; label "Client said:" 12 px 600 `text/muted`; quote 15 px `text/secondary` (upright, not italic); action **View in request** ghost link 13 px `brand/400` with `bi-highlighter` icon, 44 px min tap area. Long quotes wrap; never truncate. |
| Evidence highlight rules | Only Confirmed and Unclear cards have quotes and "View in request". Missing cards show a neutral row: `bi-dash-circle` + "Not mentioned by client" (13 px `text/muted`) — no quote, no highlight button. Unverified AI claims never appear here (backend rule). |
| Unclear extra | "Why unclear:" 14 px `text/secondary` with `bi-info-circle` in `#FBBF24`; suggested question line in a `surface/subtle` box or plain row: "Question: {text}" 14 px `text/primary` + ghost link "Open question →" to `/projects/<id>/questions/#question-<id>`. |
| Missing extra | "Why it matters:" 14 px `text/secondary`; "Suggested question" 14 px `text/primary` in a `surface/subtle` box (or plain row with label "Ask:") + "View question →" link. No checkbox, no "done" action. |
| Contradiction callout | Full width above groups: `surface/card`, radius 16, left border 3 px `#F59E0B`; badge `[⇄ Contradiction]` amber tint; title 15 px 600 "The client said two different things."; two quote blocks side by side (50/50; stacked on mobile) with quotes 15 px; note "Ask which one is correct."; ghost link "Open question →". Both statements stay visible; never pick one. |
| Vague words panel | Below the groups in the results column: overline "VAGUE WORDS (n)"; rows separated by 1 px dividers: amber-outlined term chip (`"modern"`, `"ASAP"`), the quote context, one line "Why: vague word — what does it mean here?", and "Ask: {question}" or "Open question →". Rows are not cards. Hide when none. Vague-word flags are separate from requirement counts and may overlap with an Unclear card (e.g., ASAP). |
| Next-step bar | Desktop: card at the bottom of main, radius 16, border, padding 16–20; text left 14 px secondary; primary right **View Clarification Questions** (client: **See Questions to Answer**) 48 px; ghost/secondary "Edit Request" (or rely on header secondary). Only one filled primary. Mobile: sticky at the bottom of the viewport, `position: sticky; bottom: 0;` inside main; background `surface/card` with top border and `padding-bottom: max(12px, env(safe-area-inset-bottom))`; primary full width. Add 88 px bottom padding to main so content is not hidden. |

### 4.5 Content model (sample analysis — used across docs)

| # | Status | Category | Title | Evidence quote | Explanation / why | Linked question (priority) |
|---|---|---|---|---|---|---|
| 1 | Confirmed | Project type | E-commerce website | "e-commerce website" | Clear and specific: names the type of website. | — |
| 2 | Confirmed | Domain | Clothing business | "for my clothing business" | Clear and specific: names the business domain. | — |
| 3 | Unclear | Feature | Payment options | "Add payment options" | No payment methods are named. | "Which payment methods do you want to offer…?" (High) |
| 4 | Unclear | Date | Complete ASAP | "complete it ASAP" | "ASAP" has no date, so the delivery time is unknown. | "What is the exact delivery date, and is it fixed?" (High) |
| 5 | Missing | Scope | Product count | — | The number of products changes the catalog and admin work. | "How many products do you plan to sell at launch?" (High) |
| 6 | Missing | Delivery | Shipping and delivery rules | — | Checkout needs to know how orders are delivered. | "How should orders be delivered or shipped…?" (Medium) |
| 7 | Missing | Admin | Admin panel | — | The client needs a way to manage products and orders. | "Do you need an admin panel…?" (Medium) |
| 8 | Missing | Responsibility | Content ownership | — | Someone must add product photos and descriptions. | "Who will add the product photos and descriptions…?" (High) |
| 9 | Missing | Feature | Customer accounts | — | Guest checkout and accounts need different work. | "Do you need a customer login and order history…?" (Medium) |
| 10 | Missing | Date | Exact delivery date | — | "ASAP" is not a measurable deadline. | Covered by the ASAP question (combined; one question, no duplicate). |

**Vague words panel (sample):** "modern" (design style — what does it look like? Medium question) and "ASAP" (no date — High question, also Unclear card #4). The panel lists both; the Unclear count stays 2. **Contradictions:** none in the sample. **Counts:** All 10 · Confirmed 2 · Unclear 2 · Missing 6 · Questions 9 (4 High, 4 Medium, 1 Low).

### 4.6 States

| State | Display |
|---|---|
| Default | Header, stepper, hint (if not dismissed), summary, filter tiles, request panel, groups, vague words panel (if any), contradiction callout (if any), next-step bar. |
| Filtered | Only the selected group is shown; active tile pressed; results heading updates; live region announces the count. All → all groups again. |
| First-time hint dismissed | Hint row hidden; dismissal stored in `localStorage` `clarus.resultsHint.dismissed`. |
| Contradictions present | Callout above groups; both quotes; link to the contradiction question. |
| Zero items | Hide summary numbers, filter tiles (except Questions if any) and groups; show empty state: Clu gentle 96 px, H2 "We could not find clear requirements in this request.", text "Try adding more details — for example, what pages or features you need and your deadline.", primary **Edit Request** → edit-request page. |
| Analysis failed (opened directly) | The page shows the analysis error state: icon + H2 "We could not finish the analysis.", text "Your request is saved. Nothing was lost.", plain reason, primary **Try Again**, secondary **Back to Projects**. Do not show empty counts. |
| Loading (direct open while running) | Redirect to the loading screen, or show the loading state in place. |
| Mobile | Request panel collapsed; filter tiles wrap; sticky next-step bar; stepper scrolls horizontally. |
| Error loading a quote | "View in request" shows a toast "We could not find that quote in this version." and does not highlight. |
| Not found / not owner | Custom 404 page (File 08). |

### 4.7 Interactions and motion

- **View in request:** finds the quote offsets in the displayed request version; applies `<mark>` to the span; opens the request panel if collapsed (mobile); smooth-scrolls the mark into view (400 ms; instant under reduced motion); highlights for 2.5 s then keeps a subtle persistent mark while focus stays on the card. Focus stays on the "View in request" button (the user can keep reading); screen reader live region says "Quote highlighted in the original request."
- **Filter:** 150 ms crossfade; no re-stagger. Scroll to the results heading on mobile only if the heading is not visible.
- **Dismiss hint:** immediate removal + toast "Tip hidden." with Undo.
- **First-load reveal:** per File 04, Section 9.1. Summary → tiles → request → cards (stagger 60 ms, max 6) → vague words → next-step bar. Total ≤ 800 ms. Under reduced motion, instant.
- **Question link:** navigates to `/projects/<id>/questions/#question-<id>`; the target question is highlighted for 2 s on arrival (outline indigo, not colour only — add a left bar).
- **Hover:** result cards border only; "View in request" gets underline; filter tiles border/brand tint.
- **Copy?** No copy button on results in the MVP; copy belongs to questions and the brief.
- **Reduced motion:** no reveal, instant filter, instant highlight scroll.

### 4.8 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Grid | Request 5/12 sticky + results 7/12 | Request 5/12 sticky + results 7/12 (tighter padding) | Single column: request accordion above results |
| Header | Title + status chip left, actions right | Same, actions wrap if needed | Title + chip; meta; Edit Request button full width or auto |
| Stepper | Full horizontal | Full horizontal | Horizontal scroll; 44 px targets; current step visible on load |
| Summary / tiles | Sentence + 5 tiles in one row | Sentence + 5 tiles (wrap to 3 + 2) | Sentence; 2 × 2 status tiles + Questions link row |
| Result cards | Padding 20; quote block inline | Padding 18 | Padding 16; badges wrap; quote block full width; "View in request" full-width-ish ghost row (min 44 px) |
| Request panel | Sticky; scrolls internally if > viewport | Sticky | Accordion; collapsed by default for long texts; opens on View in request |
| Contradiction quotes | Side by side | Side by side | Stacked (A above B) |
| Next-step bar | Card at bottom | Card at bottom | Sticky bottom, full-width primary, safe-area padding |

### 4.9 Accessibility

- One `<h1>` (project title); summary sentence; each group header is an `<h2>` (e.g., "Confirmed requirements, 2 items"); cards are `<article>` with `<h3>`.
- Filter tiles are `<button aria-pressed>` (All/Confirmed/Unclear/Missing); Questions tile is an `<a>`. Tabs vs toggle buttons: toggle buttons are simpler here and work with Enter/Space. Focus stays on the tile after filtering; live region announces "Showing Unclear. 2 items."
- "View in request" buttons have accessible names that include the item ("View 'e-commerce website' in the request"); highlighted text is wrapped in `<mark>` and announced via live region. Scroll does not trap focus.
- Badges are icon + word; priority chips include the word; the quote block left border is decorative (not the only indicator of status).
- Missing items never show a quote button; no interactive element suggests they can be verified.
- Request panel `<details>`/button has `aria-expanded`; on mobile, opening it via "View in request" moves focus to the mark or panel heading.
- Colour contrast: all text pairings from File 02; badge text pairs ≥ 8.7:1; primary button 6.29:1.
- Sticky bottom bar does not cover focused elements; main has bottom padding; `scroll-margin-bottom` on cards.
- Stepper has `aria-label="Project steps"`; current step `aria-current="step"`; locked steps have a focusable tooltip trigger? Make locked steps non-focusable text with an adjacent visible hint when needed; the page's next action is always the primary button.
- Reduced motion: no reveal, instant scroll/highlight, no spinner (not on this page).

Next: **File 07 — Wireframes: Clarification Questions, Project Brief Editor and Deliverables Checklist**.
