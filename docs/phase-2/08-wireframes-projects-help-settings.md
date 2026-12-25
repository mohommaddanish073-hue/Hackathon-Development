# CLARUS — Phase 2: Wireframes and High-Fidelity Specs — Projects, Help, Settings and Errors

**Deliverables:** 7. Page wireframes · 8. High-fidelity UI direction · 9–11. Desktop, tablet and mobile layouts
**Pages in this file:** 12. My Projects / My Briefs · 13. Project Details · 14. Help Centre · 15. Profile & Settings · 16. Error and offline states
**Status:** Draft. Design specification only. No application code. Uses the app shell from File 06, Section 0.

---

## 1. My Projects — `/projects/` (and My Briefs — `/projects/?view=briefs`)

### 1.1 Purpose

Find, open and manage saved projects. "My Briefs" is the same page template with `view=briefs`, showing only projects that have a brief. This avoids a new page while keeping the Phase 1 "Saved Briefs" feature (sidebar label updated to "My Briefs" per the Phase 2 brief).

| Question | Answer |
|---|---|
| Where am I? | All my saved projects (or my briefs). |
| What can I do here? | Search, filter, open, edit, export, delete projects. |
| What should I do next? | Open a project or start **New Analysis**. |

**Access:** owner sees only their own projects. **Role labels:** client sees "Describe My Project" instead of "New Analysis"; the rest is the same.

### 1.2 Desktop wireframe — My Projects

```
Breadcrumb: Dashboard / My Projects
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ My Projects  (4)                                                        [ + New Analysis ]    │
│ Every request you have analysed, in one place.                                               │
│                                                                                              │
│ Search projects                                                                              │
│ [ 🔍 Search by project name or request text                          ]  [ Clear ]            │
│ Filter by status                                                                             │
│ [ All 4 ] [ Draft 0 ] [ ✓ Analysed 2 ] [ ▯ Brief ready 1 ] [ ✓ Approved 1 ] [ Archived 0 ]     │
│                                                                                              │
│ ┌──────────────────────────────────────────────────────────────────────────────────────────┐ │
│ │ PROJECT                           │ STATUS            │ UPDATED       │ ACTIONS          │ │
│ ├───────────────────────────────────┼───────────────────┼───────────────┼──────────────────┤ │
│ │ [E] E-commerce website            │ [✓ Analysed]      │ 2 hours ago   │ ( Open )   [⋯]   │ │
│ │     "I need a modern e-commerce…" │                   │ 25 Dec 2026   │                  │ │
│ ├───────────────────────────────────┼───────────────────┼───────────────┼──────────────────┤ │
│ │ [B] Booking app                   │ [▯ Brief ready]   │ 1 day ago     │ ( Open )   [⋯]   │ │
│ │     "I need an app for booking…"  │                   │ 24 Dec 2026   │                  │ │
│ ├───────────────────────────────────┼───────────────────┼───────────────┼──────────────────┤ │
│ │ [P] Photography portfolio         │ [✓ Approved]      │ 20 Dec 2026   │ ( Open )   [⋯]   │ │
│ ├───────────────────────────────────┼───────────────────┼───────────────┼──────────────────┤ │
│ │ [C] Cafe landing page             │ [✎ Draft]         │ 18 Dec 2026   │ ( Open )   [⋯]   │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
│ Showing all 4 projects                                                        (no pagination) │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Row menu (`[⋯]`):** 220 px dropdown: Open, Edit request, Export PDF (only when a brief exists), divider, Delete (danger text). P1 items (Re-analyse, Archive) appear as disabled rows with tooltip "Coming in a later update" only if the team wants to show them; default: hide P1 items in the MVP.

**Empty state (no projects):**

```
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ My Projects                                                                                   │
│ Every request you have analysed, in one place.                                               │
│                                                                                              │
│ ┌──────────────────────────────────────────────────────────────────────────────────────────┐ │
│ │                              (( Clu · gentle · 96 px ))                                   │ │
│ │                                  No projects yet.                                         │ │
│ │              Your analysed requests and briefs will appear here.                          │ │
│ │                                                                                           │ │
│ │                         [ Start New Analysis → ]   ( Try a Sample )                       │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

**No search/filter results:** small card with `bi-search` icon, "No projects match your search." (or "No projects with this status."), helper "Try a different word or clear the filters.", secondary **Clear filters**. The header primary stays visible.

### 1.3 Desktop wireframe — My Briefs (`/projects/?view=briefs`)

```
Breadcrumb: Dashboard / My Briefs
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ My Briefs  (2)                                                          [ + New Analysis ]    │
│ Briefs that are ready to review, edit or share.                                              │
│                                                                                              │
│ [ All 2 ] [ ✦ AI draft 1 ] [ ✎ Edited by you 1 ]                                             │
│ ┌──────────────────────────────────────────────────────────────────────────────────────────┐ │
│ │ PROJECT                           │ BRIEF STATUS      │ UPDATED       │ ACTIONS          │ │
│ ├───────────────────────────────────┼───────────────────┼───────────────┼──────────────────┤ │
│ │ [E] E-commerce website            │ [✦ AI draft]      │ 2 hours ago   │ ( Open brief )   │ │
│ │     Brief v1                      │                   │               │ [⋯]              │ │
│ ├───────────────────────────────────┼───────────────────┼───────────────┼──────────────────┤ │
│ │ [P] Photography portfolio         │ [✎ Edited by you] │ 20 Dec 2026   │ ( Open brief )   │ │
│ └──────────────────────────────────────────────────────────────────────────────────────────┘ │
│ (menu: Open brief, Export PDF, Copy brief, Open project, Delete)                             │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Empty state (no briefs):** Clu gentle; "No briefs yet."; "Analyse a request, then generate a brief."; primary **Start New Analysis**; secondary **Back to Results**? No — keep primary + "Try a Sample" secondary.

### 1.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Header | H1 "My Projects" or "My Briefs" + count in `text/secondary` 18 px (count excluded from the H1 accessible name? Fine to include as "(4)"). Subline 15 px secondary. Primary **New Analysis** (client: **Describe My Project**) top-right desktop; full width below the subline on mobile. Hidden in empty state. |
| Toolbar | Two labelled controls: 1) Search: visible label "Search projects" (13 px 600 secondary) above a 48 px input with `bi-search` leading icon, placeholder "Search by project name or request text", clear X button (44 px, `aria-label="Clear search"`), `type="search"`. 2) Filter: visible group label "Filter by status" (13 px 600 secondary) above a row of pill buttons with counts: All, Draft, Analysed, Brief ready, Approved, Archived. 44 px tall; active = `brand/soft` + `brand-400` border + text primary; inactive = transparent + `text/secondary` + border transparent (hover `surface/elevated`). `aria-pressed`. |
| Search behaviour | Filters as you type (200 ms debounce) across project title + latest request text; case-insensitive. Works together with the status filter (AND). Client-side for MVP if the list is already rendered; server `?q=&status=` is P1. Announce result count in a polite live region. |
| List container | `surface/card`, radius 16, border, padding 0; rows separated by 1 px `border/subtle`; min-height 72 px; padding 14 px 16 px. Desktop grid columns: Project (flex, min 280 px) · Status (150 px) · Updated (130 px) · Actions (Open 96 px + menu 44 px). |
| Project cell | Initial tile 36 px (`brand/soft`, radius 10, 13 px 600 `brand/300` letter; or `bi-cart`/type icon), title 15 px 600 `text/primary` (wraps, no truncation) + request preview 13 px `text/muted`, one line ellipsis with full text in `title`. |
| Status badges | Same set as Dashboard: Draft (neutral, `bi-pencil`), Analysed (info/cyan, `bi-check2-circle`), Brief ready (indigo, `bi-file-earmark-check`), Approved (confirmed, `bi-check-circle-fill`), Archived (muted, `bi-archive`). Brief status in My Briefs: AI draft (`bi-stars`, info tint), Edited by you (`bi-pencil`, neutral), Approved (`bi-check-circle-fill`, confirmed). |
| Updated column | 13 px `text/secondary`: relative for < 7 days ("2 hours ago") + exact date underneath 12 px `text/muted` ("25 Dec 2026"); exact date only after 7 days. `<time datetime="…">`. |
| Actions | Secondary **Open** link (44 px, auto width) → `/projects/<id>/`; overflow icon button 44 × 44 (`bi-three-dots`, `aria-label="Actions for {project title}"`, `aria-haspopup="menu"`, `aria-expanded`). Menu: Open, Edit request, Export PDF (if brief), divider, Delete (danger text with `bi-trash`). Menu items 44 px; arrow keys; Esc closes and returns focus to the button. |
| Row click | Optional convenience: clicking the row (not a button/link/menu) opens the project. The **Open** button is the accessible action; do not rely on row click alone. |
| My Briefs | Same template; filter chips: All, AI draft, Edited by you, Approved (P1) with counts; search searches title + request; actions: secondary **Open brief** → `/projects/<id>/brief/` + menu (Open brief, Export PDF, Copy brief, Open project, Delete). |
| Delete confirmation | Modal max 480 px: icon `bi-trash` in a `#2B1517` circle; title "Delete '{project title}'?"; body "This deletes the request, every analysis, the questions, the brief and the checklist. This cannot be undone."; actions: **Cancel** secondary + **Delete Project** danger-filled (`#B91C1C`, white text). Backdrop click does NOT close; Esc cancels; focus trap; focus returns to the menu button. Requires confirmation POST (CSRF). |
| Footer line | "Showing all 4 projects" 13 px muted (or "Showing 2 of 4 projects" when filtered). |

### 1.5 States

| State | Display |
|---|---|
| Default | Header + primary, search, filter chips with counts, rows (max 5–20 per page; no pagination in MVP). |
| Search typing | Instant filter (debounce 200 ms); counts on chips stay global (not filtered by search) or update? Keep chip counts = totals for the current search? Simpler: chip counts are global; list is filtered by search + status. State this in a helper? Not needed. |
| No results | Inline empty card (not the illustrated first-use empty state) + Clear filters. |
| First-use empty | Illustrated empty state; header primary hidden (one primary). |
| My Briefs empty | Illustrated empty state "No briefs yet." |
| Loading | Skeleton list container: 4 rows with block placeholders; shimmer 1.4 s; `aria-busy="true"`. Server-rendered pages skip this. |
| Load error | Inline alert: "We could not load your projects. Refresh to try again." + secondary **Try Again**. |
| Delete success | Modal closes; toast "Project deleted."; row removed; if the list becomes empty → first-use empty state appears (header primary hidden). |
| Delete failure | Modal stays open? Better: modal closes and shows error toast "We could not delete the project. Nothing was changed. Try again." Keep the project; user can retry. Or show inline error inside the modal and keep it open — safer: inline alert in the modal + keep buttons active. Use inline. |
| Archived projects | Shown only under the Archived filter; Archived rows have no "Open Latest Results" restriction — they open normally with a banner "This project is archived." (P1 for archive itself). |
| Offline | Delete/edit actions disabled with tooltip; banner at top. |

### 1.6 Interactions and motion

- Search debounce 200 ms; clear button resets and focuses the input; live region announces "3 projects match your search."
- Filter chip click: list crossfades 150 ms; active state moves; live region announces "Showing Brief ready. 1 project."
- Row hover: `surface/elevated` 150 ms; focus ring on Open and menu buttons.
- Menu: fade + 4 px shift 150 ms; Esc/outside click closes; focus returns.
- Modal per File 04; danger button does not shake; on delete success the row is removed instantly and a toast shows.
- **No count-up, no stagger**; the page is a workspace.
- Reduced motion: instant filter/menu/modal swaps.

### 1.7 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Header | Title left, primary right | Same | Stacked; primary full width |
| Search / filter | Side by side or stacked: search 100%, chips row below | Same | Search full width; filter chips horizontal scroll row with 44 px height and scroll snap |
| Rows | 4-column list | 4-column list, Updated column shows date only | Card list: initial + title, status + updated, preview 1 line, actions row [ Open (flex 1) ] [⋯] |
| Menu | Dropdown anchored right | Same | Bottom sheet or dropdown anchored right; 48 px items |
| Empty state | Centered card | Centered card | Full-width card; buttons full width |

### 1.8 Accessibility

- Page `<h1>` with count; list is a `<ul>` of `<li>` items; each item's title is a heading (`<h2>` or `<h3>`).
- Search input has a visible label; clear button has an accessible name; live region announces result counts.
- Filter group uses `role="group" aria-label="Filter by status"`; buttons `aria-pressed` with count in the accessible name ("Brief ready, 1 project").
- Menu button `aria-haspopup="menu"`, `aria-expanded`; menu uses `role="menu"` / `menuitem` with arrow-key support; Delete item has an accessible name including the project title.
- Modal: `role="dialog" aria-modal="true"`, labelled by the title, described by the body; focus trap; Esc cancels; focus returns to the triggering menu button.
- Dates in `<time datetime>`; relative dates have the exact date as `title` and in visible secondary text.
- Status is icon + word everywhere.

---

## 2. Project Details — `/projects/<id>/`

### 2.1 Purpose

The single hub for one project: latest analysis, links to every step, request text and history. Kept from Phase 1 File 07 even though the Phase 2 brief page list omits it — it is needed for returning users (recorded as decision P2-D04 in File 00).

| Question | Answer |
|---|---|
| Where am I? | The overview of one project. |
| What can I do here? | Open results, questions, brief or checklist; view request versions and analysis history; edit the request; delete the project. |
| What should I do next? | **Open Latest Results** (or **Run Analysis** if draft, **Try Again** if failed). |

### 2.2 Desktop wireframe

```
Breadcrumb: My Projects / E-commerce website for clothing business / Overview
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ E-commerce website for clothing business   [✓ Analysed]  [E-commerce]        ( Edit Request ) │
│ Created 25 Dec 2026 · Updated 25 Dec 2026 · 2 requests · 3 analyses                  [⋯]     │
│                                                                                              │
│ ① Request ━━━ ② Results ━━━ ③ Questions ━━━ ④ Brief ━━━ ⑤ Checklist    (step 2 current)     │
│                                                                                              │
│ ┌─ LATEST ANALYSIS · 2/3 ─────────────────────────────────┐ ┌─ PROJECT STEPS · 1/3 ────────┐ │
│ │ LATEST ANALYSIS                    ✓ Analysis complete  │ │ PROJECT STEPS                │ │
│ │ Analysed 25 Dec 2026 · Request v1                       │ │ Results      Ready        →  │ │
│ │ We found 2 confirmed, 2 unclear and 6 missing items.    │ │ Questions    9 open       →  │ │
│ │ ┌─ ✓ Confirmed 2 ─┐ ┌─ ! Unclear 2 ─┐ ┌─ ✕ Missing 6 ─┐  │ │ Brief        AI draft     →  │ │
│ │ │                 │ │               │ │               │  │ │ Checklist    Not generated│ │
│ │ └─────────────────┘ └───────────────┘ └───────────────┘  │ │              yet        →  │ │
│ │                              [ Open Latest Results → ]   │ │                              │ │
│ └──────────────────────────────────────────────────────────┘ │ TBC CALLOUT                  │ │
│                                                              │ │ [? 8 items still to be       │ │
│ ┌─ REQUEST v2 (current) · 2/3 ───────────────────────────┐  │ │  confirmed.]                 │ │
│ │ CLIENT REQUEST · v2 · 512 characters      ( Edit )     │  │ │ Review TBC items →           │ │
│ │ "I need a modern e-commerce website for my clothing    │  │ └──────────────────────────────┘ │
│ │  business. Add payment options and complete it ASAP.   │  │                                │ │
│ │  We want 40 products at launch."     [ Show full ]     │  │                                │ │
│ └─────────────────────────────────────────────────────────┘  │                                │ │
│                                                                                              │
│ ┌─ ANALYSIS HISTORY · full width ─────────────────────────────────────────────────────────┐ │
│ │ Version │ Date          │ Status     │ Confirmed │ Unclear │ Missing │ Questions │ Action │ │
│ │ v2 / R2 │ 25 Dec 2026   │ ✓ Completed│ 2         │ 2       │ 6       │ 9         │ View   │ │
│ │ v1 / R1 │ 24 Dec 2026   │ ✓ Completed│ 2         │ 2       │ 6       │ 9         │ View   │ │
│ │ v1 / R1 │ 24 Dec 2026   │ ✕ Failed   │ —         │ —       │ —       │ —         │ View   │ │
│ └─────────────────────────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 2.3 High-fidelity direction

| Aspect | Specification |
|---|---|
| Header | H1 project title (wraps; max 150 chars); status badge (Draft / Analysed / Brief ready / Approved / Archived) + project type chip (neutral); meta line 13 px muted: created/updated dates, request count, analysis count. Actions: secondary **Edit Request** → `/projects/<id>/edit-request/`; overflow menu `[⋯]`: Open latest results, View questions, Open brief, Open checklist, divider, Delete project (danger). P1 rows (Re-analyse, Archive) hidden unless built. |
| Stepper | Nodes computed from data (see File 09, Section 4): Request (done), Results (current if latest completed analysis exists; else available/locked as per rules), Questions (available if analysis complete), Brief (available if a brief exists, else locked with tooltip "Generate a brief from your questions first."), Checklist (available if checklist exists, else locked "Generate a checklist from your brief first."). On this page, the current step = the furthest available step. |
| Latest analysis card | `surface/card`, radius 16, border, padding 24; overline "LATEST ANALYSIS"; status chip; meta "Analysed 25 Dec 2026 · Request v2"; summary sentence; 3 count tiles (Confirmed / Unclear / Missing) as small stat blocks (icon + count + word, not interactive); primary **Open Latest Results** → `/projects/<id>/analysis/latest/`; ghost links "View questions" / "Open brief" when they exist. |
| Project steps card | `surface/card`, radius 16, border, padding 20; rows 44 px: label + state text + arrow: Results ("Ready" / "Not run yet"), Questions ("9 open" / "None needed" / "Not generated"), Brief ("AI draft" / "Edited by you" / "Approved" / "Not generated yet"), Checklist ("4 of 9 done" / "Not generated yet"). Each row links to its page when available; locked rows show a lock icon and a tooltip/hint line (not a dead link). |
| TBC callout | Inside the steps card or separate small card: `? TBC` badge + "8 items still to be confirmed." + link "Review TBC items →" → `/projects/<id>/brief/#to-be-confirmed` (if brief exists) or `/projects/<id>/questions/` (if no brief). If 0 unresolved: "Everything is confirmed." with confirmed tint. |
| Request card | `surface/card`, radius 16, border, padding 24; overline "CLIENT REQUEST · v{n} · {chars} characters"; text in `surface/subtle` well, max-height 160 px with a fade + **Show full request** toggle (expands; button text changes to "Show less"); secondary **Edit** → `/projects/<id>/edit-request/`. Text is rendered as plain text (escaped; line breaks preserved). |
| Analysis history | `surface/card`, radius 16, border; desktop table: Version (request version + analysis number, e.g., "v2 · A3"), Date, Status (Completed confirmed tint / Failed error tint), Confirmed, Unclear, Missing, Questions, Action ("View" link → `/projects/<id>/analysis/<id>/`; for a failed analysis, "View" opens the failure state with Try Again). Row 52 px; header 12 px overline; counts tabular. Max 10 rows visible with internal scroll? Keep all (analyses are few); if > 10, show the latest 10 + "Show older analyses" ghost toggle. Empty: "No analyses yet." |
| Draft state | If the project has no completed analysis: Latest card shows "This request has not been analysed yet." + primary **Run Analysis** (POST analyse). Steps: Request done, Results current (locked until analysed). History shows the failed/draft rows if any. |
| Failed latest | If the latest analysis failed: Latest card shows an error inline panel: `bi-exclamation-octagon` + "The last analysis did not finish." + "Your request is saved." + primary **Try Again** (new analysis from the same request) + ghost "View questions" hidden. History still lists the failed row. |
| Delete | Same confirmation modal as My Projects; on success redirect to `/projects/` with toast "Project deleted." |
| Not found / not owner | Custom 404 page with the contextual "Project not found" copy (Section 5). |

### 2.4 States

| State | Display |
|---|---|
| Analysed | Latest analysis card + primary **Open Latest Results**; steps; history. |
| Draft (no analysis) | Empty latest card + primary **Run Analysis**. |
| Latest failed | Error panel + primary **Try Again**. |
| Brief ready / approved | Status badge updates; Latest card ghost link "Open brief"; steps card row status updates; primary stays "Open Latest Results" (results are always the hub). |
| Empty history | "No analyses yet." inside the history card. |
| Archived (P1) | Archived banner under the header: "This project is archived." + (P1) Unarchive action. |
| Loading | Skeleton header + cards. |
| Error | Inline alert "We could not load this project. Refresh to try again." + Try Again. |
| 404 | Custom 404 page. |

### 2.5 Interactions and motion

- Show full request toggles instantly (text expands/collapses; no height animation; chevron rotates 150 ms).
- History row "View" navigates to that analysis version.
- Overflow menu and delete modal per File 04.
- Copy? No copy on this page.
- Page reveal: optional 120 ms content fade; no stagger.
- Reduced motion: instant toggles and overlays.

### 2.6 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Header | Title + badges left, actions right | Same, wraps | Title; badges; meta; Edit Request full width; menu right |
| Grid | Latest 2/3 + steps 1/3 | 2/3 + 1/3 | Single column: latest card, steps card, request card, history |
| Count tiles | 3 in a row | 3 in a row | 3 in a row (compact) |
| History | Table | Table (Action column stays) | Stacked cards: "v2 · 25 Dec 2026", status + counts the viewer has, counts 2 × 2, View link 44 px |
| Request card | Collapsed to 160 px + toggle | Same | Same; full-width toggle |

### 2.7 Accessibility

- H1 project title; cards use `<section aria-labelledby>`; history is a real `<table>` on desktop with `<th scope="col">`; on mobile use a `<ul>` of cards (the responsive switch happens server-side or with CSS + ARIA duplication? Design: use a semantic table and allow horizontal scroll on narrow screens? No horizontal page scroll allowed. Better: render as a list of `<article>` rows on all sizes with a definition-list-like grid on desktop — screen-reader friendly and responsive. Use list of rows with labelled values (`<dl>`), not a table. State that in the spec: "History rows are list items with a `<dl>` of labelled values; no table semantics needed." Update wireframe says table visually only.)
- Stepper: `aria-label="Project steps"`; current `aria-current="step"`; locked items are not links and include visible/tooltip reason.
- "Show full request" is a button with `aria-expanded` and `aria-controls`.
- History "View" links include the version in their accessible name ("View analysis v2 from 25 Dec 2026").
- Delete modal per Section 1.
- TBC callout uses badge + text; link 44 px.

---

## 3. Help Centre — `/help/`

### 3.1 Purpose

Teach a first-time user how CLARUS works, what the statuses mean, and how to get help — without frustration. It is also the target for the footer's About, Contact, Privacy and Terms links (no extra pages in the MVP).

**Access:** public. Layout: public top nav when logged out; app shell when logged in. **Primary CTA at the bottom:** logged out → **Get Started** (`/accounts/signup/`); logged in → **Start New Analysis** (`/projects/new/`).

### 3.2 Desktop wireframe

```
Public nav (logged out) OR app shell (logged in). Breadcrumb (app): Dashboard / Help Centre
┌─ INTRO ─────────────────────────────────────────────────────────────────────────────────────┐
│ HELP CENTRE                                                      ╭──────────╮              │
│ How can we help?                                                 │   Clu    │ 112 px       │
│ Short guides and answers for using CLARUS.                      ╰──────────╯              │
│ Jump to: [Getting started] [Analyse a request] [Statuses] [Brief] [FAQ] [Contact]            │
└──────────────────────────────────────────────────────────────────────────────────────────────┘

┌─ ON THIS PAGE · 220 px sticky ─┐ ┌─ CONTENT · max 760 px ───────────────────────────────────┐
│ ON THIS PAGE                   │ │ 1  GETTING STARTED                                        │
│ 1 Getting started              │ │ Five short steps from message to shareable brief.         │
│ 2 Analyse a request            │ │ ① Create an account →  ② Paste or describe a request →    │
│ 3 Confirmed, Unclear, Missing  │ │ ③ Review your results →  ④ Review the questions →         │
│ 4 Generate a brief             │ │ ⑤ Generate, edit and share your brief.                    │
│ 5 FAQ                          │ │                                                           │
│ 6 About CLARUS                 │ │ 2  HOW TO ANALYSE A REQUEST                               │
│ 7 Contact                      │ │ ... sample request in a quote block + 3 tips ...           │
│ 8 Privacy & data               │ │                                                           │
│ 9 Terms                        │ │ 3  UNDERSTANDING CONFIRMED, UNCLEAR AND MISSING            │
│ 10 Glossary                    │ │ ┌─ ✓ Confirmed ─┐ ┌─ ! Unclear ─┐ ┌─ ✕ Missing ─┐           │
│ 11 Password help               │ │ │ The client    │ │ Mentioned,   │ │ Not mentioned│           │
│                                │ │ │ clearly said  │ │ needs detail │ │ by the client│           │
│ (scroll-spy highlights the     │ │ │ this.         │ │ ...          │ │ ...          │           │
│  current section)              │ │ └───────────────┘ └──────────────┘ └──────────────┘           │
│                                │ │ [How evidence works: quotes, no quote for missing,         │
│                                │ │  contradictions show both sides]                          │
│                                │ │                                                           │
│                                │ │ 4  HOW TO GENERATE A BRIEF                               │
│                                │ │ ... steps + TBC rule + edit/copy/PDF ...                   │
│                                │ │                                                           │
│                                │ │ 5  FREQUENTLY ASKED QUESTIONS                             │
│                                │ │ ▸ Is my request private?                              [+] │
│                                │ │ ▸ Does CLARUS write the contract or legal documents?  [+] │
│                                │ │ ▸ ... (10 items, native <details>)                        │
│                                │ │                                                           │
│                                │ │ 6  ABOUT CLARUS / 7 CONTACT / 8 PRIVACY / 9 TERMS / ...    │
│                                │ │                                                           │
│                                │ │ ┌─ Still need help? ────────────────────────────────────┐ │
│                                │ │ │ [ Get Started → ]  (logged in: Start New Analysis)     │ │
│                                │ │ └────────────────────────────────────────────────────────┘ │
└────────────────────────────────┘ └───────────────────────────────────────────────────────────┘
```

### 3.3 Mobile wireframe (390 px)

```
┌─ public nav (or top bar) ─────────────┐
│ [◈] CLARUS   [Get Started] or [☰]     │
├─ MAIN ────────────────────────────────┤
│ HELP CENTRE                           │
│ How can we help?                      │
│ Short guides and answers...  ((Clu))  │ 80 px
│ [ On this page ▼ ]                    │ <details>
│ 1 GETTING STARTED ...                 │
│ 2 HOW TO ANALYSE A REQUEST ...        │
│ 3 UNDERSTANDING CONFIRMED, UNCLEAR    │
│   AND MISSING                         │
│ ┌─ ✓ Confirmed ────────────────────┐  │
│ └──────────────────────────────────┘  │
│ ┌─ ! Unclear ──────────────────────┐  │
│ └──────────────────────────────────┘  │
│ ┌─ ✕ Missing ──────────────────────┐  │
│ └──────────────────────────────────┘  │
│ 4 HOW TO GENERATE A BRIEF ...         │
│ 5 FAQ (accordions, 48 px rows)        │
│ 6–11 About / Contact / Privacy /      │
│      Terms / Glossary / Password help │
│ [ Get Started → ]                     │ full width 48 px
└───────────────────────────────────────┘
```

### 3.4 Content specification

| Section (anchor) | Content |
|---|---|
| **1. Getting Started** (`#getting-started`) | 5 steps as a numbered list with links: 1) "Create your account" → `/accounts/signup/` (logged in: skip) · 2) "Paste a client request or describe your idea" → `/projects/new/` · 3) "Review what is confirmed, unclear and missing" → Results link · 4) "Review the questions and mark what is resolved" → Questions · 5) "Generate, edit and share your brief" → Brief. Each step has one short line. Logged-out links to app pages redirect to Login (FR-04), which is fine. |
| **2. How to analyse a request** (`#analyse`) | 3 numbered steps: choose a sample or paste your own (30–5,000 characters, English); read the results; move to the questions. Tips list (3): paste the client's exact words; do not add details they did not write; one message per version. Sample request quote block (the e-commerce sample). Button (secondary): "See the read-only sample" → `/#demo` (logged in: "Open New Analysis" → `/projects/new/`). |
| **3. Confirmed, Unclear and Missing** (`#statuses`) | Three explanation cards using real badges: **Confirmed** — "The client clearly said this. The quote below comes from their message." Example: "E-commerce website" — "Client said: 'e-commerce website'". **Unclear** — "The client mentioned this, but it needs more detail before work can start." Example: "Payment options" — "No payment methods named." **Missing** — "The client did not mention this. It is a common need for this type of project." Example: "Product count — Not mentioned by client." Then a short "How evidence works" block: every Confirmed and Unclear item shows the exact words from the request; Missing items never have a quote; contradictions keep both statements and add a High priority question; only verified quotes become Confirmed. Link "See a sample analysis" → `/#demo`. |
| **4. How to generate a brief** (`#brief`) | Short steps: open Questions → review/edit/copy questions → **Generate Project Brief** → edit sections on the brief page → unresolved items stay "To be confirmed" → save, copy, export PDF → generate the checklist. Note: "CLARUS never moves an unconfirmed item into the confirmed sections." |
| **5. FAQ** (`#faq`) | 10 `<details>` items (Questions below). |
| **6. About CLARUS** (`#about-clarus`) | 2 short paragraphs: what CLARUS does, who it is for, tagline "Clarity Before Creativity.", and "CLARUS is not a marketplace. It does not handle bids, payments, orders, contracts or commissions." |
| **7. Contact & support** (`#contact`) | "Email us at **support@clarus.app**" (placeholder address — replace with the real team address before deployment) with a `mailto:` link; note "Include the project name and what you expected to happen. Never send your password." No invented response-time promise. |
| **8. Privacy & data** (`#privacy`) | Plain-language summary: what is stored (account email, display name, role, requests, analyses, questions, briefs, checklist items); what is sent to the AI service (only the request text, not your name, email, password or account ID); why (to produce the analysis); deletion (delete a project in My Projects, or delete your account in Settings → Danger zone; deletion removes related data); no selling of data; no ads. Closing note: "This is a plain-language summary for the hackathon project, not legal advice. A formal privacy policy must be added before a public launch." |
| **9. Terms of use** (`#terms`) | Plain-language summary: CLARUS provides requirement-analysis suggestions, not legal, financial or professional advice; you must review and verify results before sharing; you keep ownership of your content; you are responsible for having the right to paste the request; acceptable use (no illegal, harmful or abusive content); no marketplace, payments, contracts or commissions; the service is provided as-is during the hackathon. Closing note: "This is a summary, not legal advice. A formal Terms document must be added before a public launch." |
| **10. Glossary** (`#glossary`) | Definition list: Request, Requirement, Evidence, Confirmed, Unclear, Missing, TBC, Contradiction, Vague word, Brief, Checklist, Analysis. Each 1–2 plain sentences. |
| **11. Password help** (`#password-help`) | "Password reset by email is not available in this version. If you cannot log in, contact support from the email you signed up with." + link to `#contact`. (The Login "Forgot password?" link points here in the MVP; assumption A-03.) |

**FAQ questions and answers (summary):**

| Question | Answer (short) |
|---|---|
| Is my request private? | Only you can see your projects. The request text is sent to the AI service only to produce your analysis. See Privacy & data. |
| Does CLARUS write the contract or legal documents? | No. It helps clarify requirements. It does not give legal advice or create contracts. |
| Does CLARUS send messages to my client? | No. CLARUS prepares questions and a brief that you copy and share yourself. |
| How accurate is the analysis? | CLARUS uses rules plus AI and verifies every quote. It can still miss things or suggest a wrong question. Always review the results; suggested questions are not final words. |
| What happens if the AI fails? | Your request is saved. You see a plain message and a **Try Again** button. Nothing is lost. |
| Can I edit the AI's suggestions? | Yes. You can edit questions, mark them resolved, edit the brief and tick checklist items. |
| Will missing items become confirmed automatically? | No. They stay "To be confirmed" in the brief and appear as pending items in the checklist. A new analysis is needed before an item can become Confirmed. |
| What language and length can I use? | English text from 30 to 5,000 characters. |
| Who can see my projects? | Only you. Another account cannot open your project links (they get a "not found" page). |
| How do I delete my data? | Delete a single project from My Projects, or delete your account in Settings → Danger zone. Both remove the related data. |

### 3.5 High-fidelity direction

| Aspect | Specification |
|---|---|
| Layout | Public nav + footer when logged out; app shell when logged in. Two columns ≥992 px: ToC 220 px sticky (top 88 px) + content max 760 px; 32 px gap. <992: ToC becomes a `<details>` "On this page" block above the content (or a labelled `<select>` jump menu); single column. |
| Intro | `surface/base` with static hero spotlight; overline "HELP CENTRE"; H1 "How can we help?" 36–40 px; subline 16–18 px secondary; Clu 112 px (desktop) / 80 px (mobile) at the right on desktop, above the title on mobile. Quick-jump chips row under the intro: Getting started, Analyse a request, Statuses, Brief, FAQ, Contact — secondary small pills 44 px tall; on mobile wrap/scroll. |
| ToC | Link list 14 px; 36 px min height; active section: `brand/400` text + 2 px left bar; scroll-spy (IntersectionObserver); links are anchors; separators none. |
| Content cards | Sections are plain content on `surface/base` with 1 px dividers, not a wall of cards. Use cards for: status examples (3 cards side by side desktop, stacked mobile), the sample request quote, the FAQ accordions, the final CTA panel, and the email contact block. Section spacing 40 px; heading H2 24–28 px; body 16 px/1.65 max 70ch. |
| Status examples | Three cards (`surface/card`, radius 16, border, padding 20): real status badge at top, H3 meaning line, example title + quote/missing line, and a "What to do" line ("Ask: which payment methods?"). Use the real badge colours and icons from File 02. |
| FAQ | Native `<details>/<summary>`; summary 16 px 600, min-height 48 px, chevron `bi-chevron-down` rotates 180° on open (150 ms); content 15 px secondary, padding-bottom 16 px; 1 px divider between items; all closed by default. |
| Final CTA | Panel radius 24, `surface/card`, border, static spotlight, padding 40; H2 "Ready to make your next request clear?"; primary **Get Started** or **Start New Analysis**; secondary ghost "Back to the sample" (logged out → `/#demo`) or "Open Help Centre"? Logged in secondary "Back to Dashboard". Only one primary. |
| Footer | Same footer as landing when logged out; none in app shell (sidebar covers navigation). |

### 3.6 States

| State | Display |
|---|---|
| Default | Static content; all FAQ closed; ToC first item active. |
| Logged in / out | CTA and quick links differ; the app shell vs public nav/footer differ. |
| FAQ open | Chevron rotates; content shown; multiple items may stay open (native details). |
| Anchor jump | `scroll-margin-top: 88px`; target heading receives focus (or at least the scroll lands correctly); ToC active updates. |
| Error / loading | Static page; no known error state. If a link target requires login, Django redirects to Login and returns to the target after login (FR-04). |
| Print | Optional: print styles hide nav/ToC/footer and show content in black on white? Not in MVP; skip. |

### 3.7 Interactions and motion

- ToC anchor links smooth-scroll (400 ms ease/out; instant reduced motion) with sticky offset.
- FAQ chevron rotates 150 ms; content opens with a 200 ms fade/grid-rows transition or instantly (native details fallback). No height animation via JS.
- Status cards are static (not clickable).
- Clu: neutral, gentle blink, eyes follow pointer on desktop; static on touch/reduced motion.
- No reveal animations on Help (content must be immediately readable; it is a reference page).

### 3.8 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Layout | ToC 220 sticky + content 760 | ToC becomes `<details>` "On this page" above content; content full width max 760 centered | Single column; "On this page" `<details>` |
| Intro | Text left, Clu right | Text left, Clu 96 right | Clu 80 centered above title |
| Quick-jump chips | Row | Row, wraps | Horizontal scroll row |
| Status cards | 3 columns | 3 columns (tight) | Stacked |
| FAQ | 48 px rows | Same | 48 px rows, 16 px text |
| Final CTA | Panel padding 40 | Panel padding 32 | Padding 24; button full width |

### 3.9 Accessibility

- One `<h1>`; each section is `<section aria-labelledby>` with an `<h2>`; FAQ questions are `<summary>` (keyboard accessible); glossary uses `<dl>`.
- ToC `<nav aria-label="On this page">`; anchor targets have `scroll-margin-top`; skip-to-content works.
- Touch targets 44 px (FAQ summary 48 px, ToC links 36 px with 44 px hit area via padding).
- Status examples show icon + word + explanation; no colour-only meaning.
- Contact email is a real `mailto:` link; placeholder address is flagged in File 00 open items.
- Clu `aria-hidden="true"`.
- Text contrast: body `#F8FAFC`/`#94A3B8` on base/card; links `#818CF8`.
- The "not legal advice" and "placeholder policy" notes are visible, not hidden in tooltips.

---

## 4. Profile & Settings — `/profile/` and `/settings/`

### 4.1 Purpose

One combined page template with two tabs. `/profile/` opens the Profile tab; `/settings/` opens the Settings tab. The sidebar keeps both items (Phase 1), and both routes render the same template.

| Question | Answer |
|---|---|
| Where am I? | My profile or my account settings. |
| What can I do here? | Edit my name and role; review security, appearance, notifications, privacy; delete my account; log out. |
| What should I do next? | **Save Profile** or **Save Settings**; otherwise **Back to Dashboard**. |

**Access:** login required (own account only).

### 4.2 Desktop wireframe — Profile tab (`/profile/`)

```
Breadcrumb: Dashboard / Profile
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ Profile & Settings                                                                           │
│ Manage your details and your CLARUS account.                                                │
│ [ Profile ]  [ Settings ]                                                (tabs, 44 px)     │
│                                                                                              │
│ ┌─ ACCOUNT SUMMARY · 300 px ─────────┐ ┌─ PROFILE · max 640 px ─────────────────────────────┐ │
│ │        ( H )  64 px avatar        │ │ PERSONAL DETAILS                                   │ │
│ │        Hamza Khan                 │ │ Display name                                       │ │
│ │        hamza@example.com          │ │ [ Hamza Khan                                   ]   │ │
│ │        [Freelancer]               │ │ This is the name shown in your workspace.          │ │
│ │        Member since 25 Dec 2026   │ │                                                    │ │
│ │ ───────────────────────────────   │ │ Email                                              │ │
│ │ ( Log out )                       │ │ [ hamza@example.com                    ] [lock]    │ │
│ │                                   │ │ Email is your login. Changing it is not available  │ │
│ │                                   │ │ in this version.                                   │ │
│ │                                   │ │ Role                                               │ │
│ │                                   │ │ [ Freelancer                                  ▼ ]  │ │
│ │                                   │ │ This changes labels and guidance only. Your        │ │
│ │                                   │ │ analyses stay the same.                            │ │
│ │                                   │ │                                                    │ │
│ │                                   │ │ [ Save Profile ]   < Cancel >                      │ │
│ └───────────────────────────────────┘ └────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 4.3 Desktop wireframe — Settings tab (`/settings/`)

```
Breadcrumb: Dashboard / Settings
┌─ MAIN ───────────────────────────────────────────────────────────────────────────────────────┐
│ Profile & Settings                                                                           │
│ Manage your details and your CLARUS account.                                                │
│ [ Profile ]  [ Settings ]                                                (Settings active)   │
│                                                                                              │
│ ┌─ ACCOUNT SUMMARY · 300 px ─────────┐ ┌─ SETTINGS · max 640 px ────────────────────────────┐ │
│ │ ( H ) Hamza Khan                  │ │ ACCOUNT                                            │ │
│ │ hamza@example.com [Freelancer]    │ │ Email   hamza@example.com (login)                  │ │
│ │ Member since 25 Dec 2026          │ │ Role    Freelancer · Change in Profile             │ │
│ │ ( Log out )                       │ │                                                    │ │
│ │                                   │ │ SECURITY                                           │ │
│ │                                   │ │ Password         ( Change Password )               │ │
│ │                                   │ │ Password changes are not available in this version.│ │
│ │                                   │ │ (When built: modal with Current / New / Confirm.)  │ │
│ │                                   │ │                                                    │ │
│ │                                   │ │ APPEARANCE                                         │ │
│ │                                   │ │ (●) Dark theme (default)                           │ │
│ │                                   │ │ ( ) Light theme — not available yet   [disabled]   │ │
│ │                                   │ │                                                    │ │
│ │                                   │ │ NOTIFICATIONS                                      │ │
│ │                                   │ │ [off] Analysis finished   — not available yet      │ │
│ │                                   │ │ [off] Project updates     — not available yet      │ │
│ │                                   │ │ [off] Product news        — not available yet      │ │
│ │                                   │ │ Email notifications are not part of this version.  │ │
│ │                                   │ │                                                    │ │
│ │                                   │ │ PREFERENCES                                        │ │
│ │                                   │ │ [✓] Show the Getting Started card on my dashboard  │ │
│ │                                   │ │ You can also dismiss the card on the dashboard.    │ │
│ │                                   │ │                                                    │ │
│ │                                   │ │ DATA & PRIVACY                                     │ │
│ │                                   │ │ We store your account details and projects...      │ │
│ │                                   │ │ Privacy & data summary →                           │ │
│ │                                   │ │                                                    │ │
│ │                                   │ │ [ Save Settings ]   You have no unsaved changes.   │ │
│ │                                   │ │                                                    │ │
│ │                                   │ │ ┌─ DANGER ZONE ────────────────────────────────┐  │ │
│ │                                   │ │ │ Delete account                               │  │ │
│ │                                   │ │ │ This deletes your account and every project. │  │ │
│ │                                   │ │ │ This cannot be undone.   [ Delete Account ]  │  │ │
│ │                                   │ │ └───────────────────────────────────────────────┘  │ │
│ └───────────────────────────────────┘ └────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Delete account modal:**

```
┌─ modal · max 480 px ─────────────────────────────────────────────────────────────┐
│ [!] Delete your account?                                                          │
│ This removes your account and every project, request, analysis, question, brief  │
│ and checklist item. This cannot be undone.                                       │
│                                                                                  │
│ Type your email address to confirm: hamza@example.com                            │
│ [                                                                              ] │
│                                                                                  │
│                               ( Cancel )   [ Delete Account ]  (danger, disabled) │
└──────────────────────────────────────────────────────────────────────────────────┘
```

**Change password modal (P1 design — disabled in MVP):**

```
┌─ modal · max 480 px ─────────────────────────────────────────────────────────────┐
│ Change password                                                                   │
│ Current password    [••••••••••••••••                              ]             │
│ New password        [••••••••••••••••                        [👁] ]             │
│ At least 8 characters, with a letter and a number. [strength bar + label]         │
│ Confirm new password[••••••••••••••••                        [👁] ]             │
│                                        ( Cancel )   [ Update Password ]          │
└──────────────────────────────────────────────────────────────────────────────────┘
```

### 4.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Tabs | Two real links: Profile → `/profile/`, Settings → `/settings/`; 44 px tall; active: `brand/soft` background + `brand-400` border + text primary; inactive: transparent + `text/secondary`; `aria-current="page"`. Tabs sit below the page H1 and subline. Page H1 "Profile & Settings" (the tab labels and sidebar items tell the user exactly where they are; breadcrumb current = "Profile" or "Settings"). |
| Layout | ≥992 px: account summary 300 px + content max 640 px; gap 32 px. <992 px: stacked; account summary becomes a compact top card (avatar 48, name, email, role, Log out) above the tabs. |
| Account summary | `surface/card`, radius 16, border, padding 24; avatar 64 px circle (`brand/soft`, initials `brand/300` 22 px 700; no photo upload in the MVP); display name 18 px 600; email 14 px secondary (wrap); role chip (neutral: `bi-person` + role label); "Member since 25 Dec 2026" 13 px muted; divider; ghost **Log out** (POST form). |
| Form card | `surface/card`, radius 16, border, padding 24 desktop / 16 mobile; section titles 13 px overline; fields 48 px; labels visible; helpers 13 px secondary; read-only fields shown with `bi-lock` and helper text (not disabled input colouring alone). |
| Profile fields | Display name: input, required 1–80 chars, `autocomplete="name"`. Email: read-only text row with lock + note. Role: select (Freelancer, Client, Small team, Agency) + helper "This changes labels and guidance only. Your analyses stay the same."; `aria-describedby` helper. Actions: primary **Save Profile** + ghost **Cancel** (resets to last saved values; disabled when no changes). |
| Settings sections | Cards/rows separated by 1 px dividers; each section has an overline title. Security: **Change Password** secondary button; helper "Password changes are not available in this version."; in the MVP the button is disabled with a tooltip, and the P1 modal design is ready. Appearance: two radio rows; Dark checked (static); Light disabled with visible text "Not available yet" + tooltip "CLARUS is dark-only for now." Notifications: three disabled switches with visible "Not available yet" text and a section helper "Email notifications are not part of this version." (Do not show enabled switches that save nothing.) Preferences: checkbox "Show the Getting Started card on my dashboard" (default checked; stored in `localStorage` `clarus.gettingStarted.dismissed` inverted; no DB change). Data & privacy: short plain-language paragraph + link "Privacy & data summary →" `/help/#privacy` (brand/400, 44 px target). Danger zone: card with border `#6B262B`, background `surface/card`; title "Delete account"; text; danger-outline button **Delete Account** (`#FCA5A5` text, `#6B262B` border, 44 px; hover bg `#2B1517`). Danger fill `#B91C1C` with white text is used only for the modal's confirm button. |
| Save Settings | Primary **Save Settings** at the bottom of the settings column; enabled only when the preference checkbox changed; helper "You have no unsaved changes." when disabled; on save: write localStorage, toast "Settings saved.", status line "Saved at 10:42" (polite live region). (Other settings are read-only or disabled, so this is the only saveable preference in the MVP.) |
| Delete account modal | Max 480 px; `role="dialog" aria-modal="true"`; title "Delete your account?"; consequences text; label "Type your email address to confirm: {email}" + input (`autocomplete="off"`, spellcheck false); helper "This must match your account email exactly."; actions **Cancel** secondary + **Delete Account** danger-filled (`#B91C1C`) disabled until exact match (case-insensitive); backdrop click does not close; Esc cancels; focus trap; on success redirect to landing with a flash message/toast "Your account and data were deleted."; on failure inline alert "We could not delete your account. Nothing was changed. Try again." and modal stays open. |
| Log out | Real POST form; button styled ghost; in the sidebar, account summary card, and avatar menu. |
| Toast placement | Bottom-right desktop; top-centre mobile. |

### 4.5 States

| State | Display |
|---|---|
| Profile default | Fields prefilled; Save Profile enabled? Enable only when a field changed; helper "You have no unsaved changes." when disabled. Cancel disabled too. |
| Profile saved | Toast "Profile saved."; saved state cleared; header name/greeting updates next load. |
| Profile error | Inline alert at the top of the form + field errors ("Enter your name." / "Choose a role."); entered values kept. |
| Settings default | Preference checkbox reflects localStorage; Save Settings disabled with helper. |
| Settings saved | Toast "Settings saved."; status line; button disabled again. |
| Change password | Disabled button + helper + tooltip in MVP; P1 modal states: default, weak password inline error, mismatch error, wrong current password alert, loading "Updating…", success toast "Password updated." |
| Delete modal | Email input empty → confirm disabled; mismatch → helper text + confirm disabled; exact match → confirm enabled; loading "Deleting…"; failure inline alert; success redirect. |
| Loading (page) | Skeleton account card + form. |
| Error (load) | Inline alert "We could not load your account details. Refresh to try again." + Try Again. |
| Session expired on save | Inline alert "Your session expired. Log in again to save your changes." + link to Login. |

### 4.6 Interactions and motion

- Tabs are real links (full page load) — no sliding animation; 150 ms state change on the active pill.
- Dirty tracking: inputs compare against initial values; Save/Cancel enable/disable instantly.
- Save Profile: button spinner "Saving…" (width fixed); success toast; no page reload needed, but the header/avatar name updates on next load (or update the account summary name immediately after save).
- Delete modal: typing enables the danger button when it matches; no shake; focus trap; Esc cancels; focus returns to the Delete Account button.
- Preference checkbox: native checkbox with a 44 px row; toggling enables Save Settings; saving writes localStorage and shows the toast.
- Reduced motion: instant; spinners replaced by text.

### 4.7 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Layout | 300 px summary + 640 px content | 260 px summary + rest | Single column: compact summary card → tabs → content |
| Summary card | Full (64 px avatar, details, Log out) | Full (56 px avatar) | Compact: avatar 48 + name/email/role inline; Log out ghost button at the right/below |
| Tabs | Inline row | Inline row | Two equal-width tabs (44 px) |
| Forms | 48 px fields | 48 px fields | 48 px fields, 16 px text |
| Settings rows | Label left, control right | Same | Stacked label + control; switches full row 44 px |
| Modals | Centered 480 px | Centered 480 px | Near full-width sheet from the bottom (max height 90vh, scroll inside), sticky action row |
| Danger zone | Card at the bottom | Same | Stacked button full width |

### 4.8 Accessibility

- Tabs are navigation links with `aria-current="page"`; page `<h1>` "Profile & Settings" plus section headings in order.
- Visible labels for all inputs; helpers/errors linked with `aria-describedby`; invalid fields `aria-invalid`; error summary `role="alert"`; focus to first invalid field.
- Read-only fields are plain text with a lock icon and explanation (not a disabled input that can confuse screen readers).
- Disabled controls (password button, light theme, notification switches) have visible "not available" text and accessible descriptions; they are not focusable dead controls (or are focusable with `aria-disabled="true"` and explanation — choose real `disabled` + visible text).
- Modal: `role="dialog" aria-modal="true"`, labelled by title, described by consequences; focus moves to the first field/title; focus trap; Esc cancels; focus returns to the trigger. Delete confirm enabled only on exact match; error announced.
- Save status/toasts use `role="status"` / `aria-live="polite"`; errors `role="alert"`.
- Log out is a real POST form button with CSRF.
- Checkbox row 44 px; touch targets 44 px.
- Contrast: danger outline text `#FCA5A5` on card 6.7:1+; danger fill white on `#B91C1C` ≥ 5.9:1 (check in Phase 4); muted helpers ≥ 4.99:1.

---

## 5. Error and offline states

### 5.1 404 — Page or project not found

```
┌─ public nav or minimal app shell ───────────────────────────────────────────────────────────┐
│                                                                                             │
│                    ┌────────────────────────────────────────────────┐                       │
│                    │             (( Clu · gentle · 96 px ))          │                       │
│                    │                 404 · NOT FOUND                 │                       │
│                    │            We can't find that page.             │                       │
│                    │   That page does not exist, or the project is  │                       │
│                    │   not yours.                                   │                       │
│                    │                                                │                       │
│                    │        [ Back to Dashboard → ]  ( Help Centre ) │                       │
│                    └────────────────────────────────────────────────┘                       │
└─────────────────────────────────────────────────────────────────────────────────────────────┘
```

- Logged out: overline "404 · NOT FOUND", H1 "We can't find that page.", text "That page does not exist, or it does not belong to this account." Primary **Go Home** → `/`; secondary **Help Centre** → `/help/`.
- Logged in (page not found): text "That page does not exist, or it is not yours." Primary **Back to Dashboard** → `/dashboard/`; secondary **Help Centre**.
- Project URL not found / not owner: H1 "Project not found."; text "That project does not exist, or it is not yours." Primary **Back to My Projects** → `/projects/`; secondary **Back to Dashboard**. This follows FR-05: ownership failures return 404, not 403.
- Design: centered card max 520 px, `surface/card`, radius 24, border, padding 32–40; overline, H1 30 px, body 16 px secondary, buttons; Clu gentle 96 px (static on touch/reduced motion). No "404" giant art. One primary.
- Accessibility: H1, standard buttons, no auto-redirect; page title "Page not found · CLARUS".

### 5.2 500 — Server error

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                    ┌────────────────────────────────────────────────┐                       │
│                    │             (( Clu · gentle · 96 px ))          │                       │
│                    │              SOMETHING FAILED                     │                       │
│                    │        Something went wrong on our side.        │                       │
│                    │   Your saved projects are safe. Try again in   │                       │
│                    │   a moment.                                    │                       │
│                    │        [ Back to Dashboard → ]  ( Reload )       │                       │
│                    │   Need help? Open the Help Centre.             │                       │
│                    └────────────────────────────────────────────────┘                       │
```

- Text: "Something went wrong on our side." / "Your saved projects are safe. Try again in a moment." Primary **Back to Dashboard** (logged in) or **Go Home** (logged out); secondary **Reload** (`location.reload()`); ghost link Help Centre.
- Never show stack traces, error codes or technical text. Use the friendly overline "SOMETHING FAILED" (not "500") and log the real error server-side.
- Same card design as 404.

### 5.3 Offline banner and 429

| State | Design |
|---|---|
| **Offline** | Banner inside the layout under the sticky nav/top bar (not covering it): background `#2A1F0B`, border-bottom `#6B4A12`, text `#FBBF24`; `bi-wifi-off` icon + "You are offline. Check your internet connection."; 13–14 px; slides in 200 ms; stays until the `online` event, then fades out. Forms/actions that need the server are disabled with a tooltip; content stays readable. `role="status"` on appear. |
| **429 login throttle** | Inline alert in the Login card: `bi-clock-history` + "Too many attempts. Please wait a minute and try again." Focus moves to the alert; button disabled for 60 s with a countdown label? Keep simple: message only; user can retry after a minute (optionally disable the button with countdown "Try again in 45 s"). |
| **403** | Not displayed by design: ownership failures return 404. Django CSRF failures show the generic error page with the 500 copy and no technical text. |
| **Session expired** | When a save/toggle gets a 401/redirect to login, show an inline alert in place: "Your session expired. Log in again to keep your changes." with a **Log In** link carrying `next`. Keep the text in the field where possible. |

### 5.4 Error page accessibility and motion

- Focus moves to the H1 on load (`tabindex="-1"`), and the document title reflects the error.
- Buttons are real links/buttons; 44 px min; Clu `aria-hidden="true"`.
- No animation except an optional 150 ms fade; reduced motion = instant.
- Offline banner announced once via `role="status"` (not repeatedly); not a focus trap.

Next: **File 09 — Navigation and Interaction Flows**.
