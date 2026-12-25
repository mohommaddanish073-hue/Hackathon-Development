# CLARUS — Website Page Structure, Navigation and Zero-Confusion UX

**Deliverables:** 15. Website Page Structure, 16. Navigation Architecture
**Phase 1 Tasks:** 10, 11

---

## 1. Page map (15 MVP pages + 1 deferred)

| # | Page | URL (planned) | Access | Primary CTA |
|---|---|---|---|---|
| 1 | Landing Page | `/` | Public | **Get Started** |
| 2 | Login | `/accounts/login/` | Public | **Log In** |
| 3 | Signup | `/accounts/signup/` | Public | **Create Account** |
| 4 | Role Selection | Step 2 inside `/accounts/signup/` (no separate page needed; route `/accounts/role/` if separated) | Public | **Continue** |
| 5 | Dashboard | `/dashboard/` | Login | **Start New Analysis** |
| 6 | New Analysis | `/projects/new/` | Login | **Analyse Request** |
| 7 | Analysis Results | `/projects/<id>/analysis/<analysis_id>/` | Owner | **View Clarification Questions** |
| 8 | Clarification Questions | `/projects/<id>/questions/` | Owner | **Generate Project Brief** |
| 9 | Project Brief Editor | `/projects/<id>/brief/` | Owner | **Generate Checklist** (or **Download PDF**) |
| 10 | Deliverables Checklist | `/projects/<id>/checklist/` | Owner | **Export Brief as PDF** |
| 11 | My Projects | `/projects/` | Login | **New Analysis** |
| 12 | Project Details | `/projects/<id>/` | Owner | **Open Latest Results** |
| 13 | Help Centre | `/help/` | Public | **Get Started** (or **Back to Dashboard** if logged in) |
| 14 | Profile | `/profile/` | Login | **Save Profile** |
| 15 | Settings | `/settings/` | Login | **Save Settings** |
| 16 | Professional Discovery *(deferred, post-MVP)* | `/professionals/` | Public | **Contact** (mailto) |

**Global layout rules:**

- Public pages: top navigation + footer.
- App pages (5–12, 14, 15): left sidebar + top bar + breadcrumb. Sidebar becomes an off-canvas drawer under 992 px.
- Every page shows at most **one** primary (filled blue) button. Secondary actions are outline or ghost buttons.
- Status is always shown with **icon + text**, never colour alone.
- Every error message says what happened and what to do next.

---

## 2. Page specifications

### 2.1 Landing Page — `/`

| Aspect | Detail |
|---|---|
| Purpose | In one screen, explain what CLARUS does, who it is for, and how to start. |
| Layout | Public top nav → Hero (2 columns on desktop: text left, sample result preview card right; stacked on mobile) → "How it works" 3 steps → Status legend preview (Confirmed / Unclear / Missing example) → "Who is it for" (Freelancer + Client cards) → Sample demo (read-only sample analysis preview) → "Why evidence matters" small trust section → Final CTA banner → Footer. |
| Main sections | 1. Hero with headline "Stop guessing what your client means." / subtitle "Paste a client request. CLARUS shows what is clear, what is unclear and what is missing — with proof from their own words." / **Get Started** (primary) + **See a sample** (secondary). 2. "How it works": Paste request → Review findings → Share clear brief. 3. Role cards: "I'm a freelancer" / "I'm a client". 4. Sample result preview with real sample output. 5. Footer. |
| Navigation | Top nav: logo (left); links: How it works, Sample, Help, Log in (ghost), **Get Started** (primary). Sticky with solid dark background. |
| Buttons | **Get Started** (primary, top nav + hero + final CTA), **See a sample** (secondary; scrolls to sample or opens read-only demo), "Log in" text link. |
| Interactions | Smooth scroll for "How it works"; sample preview is static or loads one read-only demo; mobile menu toggle; hover lift is subtle. |
| Data displayed | Static marketing text + one fixed sample result (2 confirmed, 2 unclear, 3 missing). No user data. |
| Empty state | Not applicable. |
| Error state | If demo sample fails to load, show static fallback text; the page still works. |
| Next action | **Get Started** goes to Signup. "Log in" goes to Login. |
| Logo & tagline | Logo "CLARUS" + small tagline "Clarity." in footer and hero eyebrow. |

### 2.2 Login — `/accounts/login/`

| Aspect | Detail |
|---|---|
| Purpose | Returning users sign in fast. |
| Layout | Centered card (max 420 px) on dark background; logo above; email + password fields; primary button; links below. |
| Main sections | Title "Welcome back", email field, password field with show/hide toggle, **Log In** (primary), "Forgot password?" (P1 link or note), "New to CLARUS? Create an account". |
| Navigation | Back to home link; no sidebar. |
| Buttons | **Log In** primary; "Create an account" secondary link. |
| Interactions | Inline validation; keep email on error; show generic error for wrong credentials. |
| Data displayed | None. |
| Empty state | Not applicable. |
| Error state | Inline under fields: "Email or password is incorrect." Empty field: "Enter your email." |
| Next action | Dashboard (or the page requested before login). |

### 2.3 Signup — `/accounts/signup/`

| Aspect | Detail |
|---|---|
| Purpose | Create an account and choose a role in one short flow. |
| Layout | Centered card (max 480 px). Step 1: name, email, password, password strength hint. Step 2 (same page or next card): role cards (Freelancer, Client, Small team, Agency) with one-line descriptions. |
| Main sections | Title "Create your CLARUS account"; fields; role cards (Freelancer default); **Create Account** (primary); "Already have an account? Log in". |
| Navigation | Back to home; link to Login. |
| Buttons | **Create Account** primary; role cards are selectable radios (keyboard accessible). |
| Interactions | Password rule hint shown above field; inline errors; role card selected state visible with border + check icon. |
| Data displayed | None. |
| Empty state | Not applicable. |
| Error state | "Email is already registered. Try logging in." / "Password needs at least 8 characters, including a letter and a number." Field values kept. |
| Next action | Role Dashboard with welcome message. |

### 2.4 Role Selection (step inside Signup)

| Aspect | Detail |
|---|---|
| Purpose | Set the right labels and guidance (D-08, D-09). |
| Layout | 4 selectable cards in a 2×2 grid on desktop, stacked on mobile with icon, name, one-line description. |
| Main sections | "How will you use CLARUS?" — Freelancer / Developer ("I analyse client requests") · Client ("I have a project idea") · Small team ("We review requests together") · Agency ("Our team handles many projects"). |
| Navigation | Part of signup; can change later in Settings. |
| Buttons | **Continue** primary (or role selection is part of the single signup submit). |
| Interactions | Single-select radio cards, keyboard arrows, visible focus. |
| Data displayed | None. |
| Empty state | Not applicable. |
| Error state | If no role selected: "Choose one option to continue." (Default Freelancer selected, so this is rare.) |
| Next action | Dashboard. |

### 2.5 Dashboard — `/dashboard/`

| Aspect | Detail |
|---|---|
| Purpose | The home base: see status, start new work, return to recent projects. |
| Layout | Sidebar + top bar + breadcrumb (hidden on Dashboard) + content: greeting → 4 summary cards → "Start a new analysis" card (with **Start New Analysis** primary) → Recent projects table/list → Getting Started card (new users) → Saved Briefs quick list. |
| Main sections | Greeting ("Welcome, Hamza" + role label); counts: Projects, Analyses, Briefs ready, Checklist done; quick start card with one-line explanation + **Start New Analysis**; **Try a Sample** secondary; Recent projects (5 rows with status badge); Getting Started 3 steps. |
| Navigation | Sidebar: Dashboard (active), New Analysis, My Projects, Saved Briefs, Help Centre; bottom: Profile, Settings, Log out. |
| Buttons | **Start New Analysis** (only primary button); "Try a Sample" secondary; "View all projects" text link. |
| Interactions | Clicking a project opens Project Details; clicking a summary card scrolls/filters; Getting Started card can be dismissed and stays dismissed. |
| Data displayed | Counts and list for the logged-in user only. |
| Empty state | New user: cards show 0; main card says "No projects yet. Paste your first client request — or try a sample." with **Start New Analysis** + **Try a Sample**. Recent list hidden or replaced by illustration + guidance. |
| Error state | If data fails to load: friendly inline card "We could not load your projects. Refresh the page." with **Try Again**. |
| Next action | New Analysis. |
| Client labels | "Start New Analysis" → "Describe My Project"; "Client request" → "Your idea"; "Briefs ready" → "My briefs". |

### 2.6 New Analysis — `/projects/new/`

| Aspect | Detail |
|---|---|
| Purpose | Collect the client request and start the analysis. |
| Layout | Two-column on desktop (form left ~60%, tips/help panel right ~40%); single column on mobile. Sidebar + breadcrumb "New Analysis". |
| Main sections | Page title "New Analysis" + helper line; optional project title and project type; request text area with label + character counter (live, "0 / 5,000"); Sample buttons ("Try: E-commerce · Portfolio · Booking app"); **Analyse Request** primary; right panel: "Tips for a good request" + "What happens next" 3 bullets + sample statuses preview. Client role: guided form labels (prompts for goal, must-have features, deadline, budget optional). |
| Navigation | Sidebar; breadcrumb: Dashboard / New Analysis; Cancel link returns to Dashboard. |
| Buttons | **Analyse Request** primary (disabled until valid); sample chips (secondary); "Clear" ghost; "Cancel" link. |
| Interactions | Live counter; button enables at ≥30 chars; sample fills the text area and focuses it; submit shows loading screen. |
| Data displayed | Nothing saved until submit. |
| Empty state | Text area placeholder shows an example request in muted text; tips panel helps. |
| Error state | Inline: "Add a little more detail. The request must be at least 30 characters." / "The request is too long by X characters." / "We could not save your request. Please try again." Input kept. |
| Next action | After submit → loading screen → Analysis Results (or friendly failure + Retry). |
| Loading screen | Centered card with spinner + caption sequence: "Reading your request…" → "Finding requirements…" → "Checking evidence…" → "Preparing your results…". Caption changes every ~4 s; a note says "This usually takes 10–30 seconds." |

### 2.7 Analysis Results — `/projects/<id>/analysis/<analysis_id>/`

| Aspect | Detail |
|---|---|
| Purpose | Show what is confirmed, unclear and missing, with evidence and contradictions. |
| Layout | Top: project title + analysed date + status summary; 5-step stepper (Step 2 active). Main: left column original request card (sticky on desktop), right column results. Results: 4 count cards → tab filter (All / Confirmed / Unclear / Missing) → grouped requirement cards. Below: Vague terms panel + Contradictions panel (only when present). Bottom "Next step" bar. |
| Main sections | Original request with highlighted quotes; count cards (Confirmed, Unclear, Missing, Questions); tabs; requirement cards: category icon, text, status badge, quote ("Client said: …") + "View in request" button; unclear flags ("Why unclear: 'ASAP' has no date"); Missing: "Not mentioned by client"; vague terms panel; contradictions panel (side-by-side); next-step bar. |
| Navigation | Sidebar + breadcrumb: My Projects / <Project> / Results. Links: "Edit Request", "Re-analyse" (P1), "Back to Projects". |
| Buttons | **View Clarification Questions** primary; "Edit Request" secondary; "Back to Projects" ghost; "View in request" small per card; "Try Again" only on failure. |
| Interactions | Tabs filter without page reload (or small GET param); clicking "View in request" highlights and scrolls to the quote; status filter in URL for share/back; keyboard focus on cards. |
| Data displayed | Requirements grouped by status, counts, original request, vague terms, contradictions, analysis date, role-specific wording. |
| Empty state | Analysis with 0 items: "We could not find clear requirements in this request. Try adding more details — for example, what pages or features you need and your deadline." with **Edit Request** primary. |
| Error state | Failed analysis page: "We could not finish the analysis. Your request is saved." + reason in plain words + **Try Again** primary + "Back to Projects". Never show technical text. |
| Next action | Clarification Questions. |

### 2.8 Clarification Questions — `/projects/<id>/questions/`

| Aspect | Detail |
|---|---|
| Purpose | Give the user a prioritised list of questions to ask the client. |
| Layout | Top: stepper (Step 3 active), title, short explainer ("Ask these before you agree on scope"). Tabs/chips: All · High · Medium · Low. Question cards with checkbox, priority chip, question text (editable), "Why this matters", linked finding chip, status action. Bottom action bar with **Generate Project Brief** primary and **Copy Selected Questions** secondary. |
| Main sections | Priority groups; each question card: checkbox (included in copy), priority badge, question text, why-it-matters line, "About: <finding>" link back to result, edit button, mark as "Asked" / "Dismissed" menu, optional answer text box ("Paste client's answer — optional"). Low priority collapsed in "Nice to ask (n)". Clients see "Things to decide or tell your developer". |
| Navigation | Sidebar; breadcrumb: Project / Questions; "Back to Results" link. |
| Buttons | **Generate Project Brief** primary; "Copy Selected Questions" secondary; "Select all" ghost; "Back to Results" link; per-question "Edit", "Mark asked", "Dismiss". |
| Interactions | Edit opens inline text area with Save/Cancel; checkbox toggle updates copy count; copy shows toast "9 questions copied"; status change saved instantly; client answer saved on blur (1.5 s debounce). |
| Data displayed | Generated questions, priorities, linked findings, statuses, saved answers. |
| Empty state | "No questions needed — everything looks confirmed." with a note and **Generate Project Brief** primary. If questions were all dismissed: "You dismissed all questions." + "Restore all" link. |
| Error state | If loading fails: "We could not load your questions. Refresh to try again." Copy failure: fallback modal with selectable text + "Copy manually". Save failure: inline toast "Could not save. Try again." and control reverts. |
| Next action | Generate Project Brief. |

### 2.9 Project Brief Editor — `/projects/<id>/brief/`

| Aspect | Detail |
|---|---|
| Purpose | Review and edit the brief; the final document to share. |
| Layout | Top: stepper (Step 4 active), status line ("AI draft — review before sharing" or "Edited by you" or "Approved"), last saved time. Editor: section cards stacked, or two-column with outline on desktop (outline hidden on mobile). Bottom sticky action bar. |
| Main sections | Sections: Project Overview, Client Goals, Confirmed Requirements (read-only list generated from confirmed items, with quotes; not free-edited as a block), Deliverables, Timeline, Constraints, Responsibilities, Budget, **To Be Confirmed** (read-only generated list with TBC badges), Client Answers appendix. Editable fields have visible labels and helper text ("Keep deadlines exact. Do not add unconfirmed promises."). |
| Navigation | Sidebar; breadcrumb: Project / Brief; links: Back to Questions, Reset (restore last saved). |
| Buttons | **Generate Checklist** primary; "Download PDF" secondary; "Copy Brief" secondary; "Save Brief" secondary; "Back to Questions" link. P1: "Approve Brief" toggle. |
| Interactions | Autosave after 1.5 s of no typing; manual Save; unsaved-changes warning; regenerate asks for confirmation if edits exist; TBC items cannot be moved into confirmed sections (they are read-only). |
| Data displayed | Structured brief content, edits, saved time, status. |
| Empty state | If no brief yet: "No brief yet. Generate one from your confirmed requirements." with **Generate Project Brief** primary. |
| Error state | Save fails: red banner at top of editor "Could not save your changes. Your text is still here — try saving again." + **Retry Save**; text kept. PDF fails: toast + suggest Copy Brief. |
| Next action | Generate Checklist (or Download PDF). |

### 2.10 Deliverables Checklist — `/projects/<id>/checklist/`

| Aspect | Detail |
|---|---|
| Purpose | Turn the brief into a trackable to-do list with pending items. |
| Layout | Top: stepper (Step 5 active), title, progress bar ("4 of 9 work items done — 44%"). Two groups: "Work items" list (checkboxes) and "Pending — waiting for confirmation" list (lock icon, reason, no checkbox). Bottom: export bar. |
| Main sections | Progress summary; Work items with checkbox, title, source tag (Deliverable / Feature / Date / Yours); Pending items with reason ("Waiting for: payment methods"); "Add item" (P1); "Export Brief as PDF" + "Copy Brief" + "Download Checklist PDF" (P1). |
| Navigation | Sidebar; breadcrumb: Project / Checklist; links: Back to Brief, Back to Project. |
| Buttons | **Export Brief as PDF** primary; "Copy Brief" secondary; "Back to Brief" link. |
| Interactions | Toggle checkbox → saves immediately → updates progress; failure reverts and shows toast. Pending items show tooltip "Available after the client confirms." |
| Data displayed | Work and pending items, progress %, source tags. |
| Empty state | If no checklist: "No checklist yet. Generate one from your brief." with **Generate Checklist** primary. If all items done: success card "All work items are done. Pending items are still waiting for the client." |
| Error state | "Could not update this item. Check your connection and try again." Control reverts. |
| Next action | Export or return to Project Details. |

### 2.11 My Projects — `/projects/`

| Aspect | Detail |
|---|---|
| Purpose | Find and reopen any project. |
| Layout | Title + **New Analysis** primary; search box + status filter chips (All, Draft, Analysed, Brief ready, Approved, Archived); project cards/rows: title, request preview, status badge, updated date, quick actions (Open, Export if brief exists, menu: Re-analyse, Archive, Delete). |
| Main sections | Search and filters; project list; empty state. |
| Navigation | Sidebar; breadcrumb: Dashboard / My Projects. |
| Buttons | **New Analysis** primary; card click opens Project Details; "Delete" opens confirm dialog. |
| Interactions | Search filters as you type (P1); filter by status; delete confirm modal names the project and what will be removed. |
| Data displayed | User's own projects only. |
| Empty state | Card: "No projects yet. Your analysed requests and briefs will appear here." + **Start New Analysis** + "Try a Sample". |
| Error state | "We could not load your projects. Refresh to try again." |
| Next action | Project Details or New Analysis. |

### 2.12 Project Details — `/projects/<id>/`

| Aspect | Detail |
|---|---|
| Purpose | The single hub for one project: request, history, and links to all steps. |
| Layout | Header: title, status badge, project type, actions menu ("Edit Request", "Re-analyse" P1, "Archive", "Delete"). Stepper (shows current step). Two columns: latest results summary + history timeline. |
| Main sections | Overview card (latest analysis date, counts: Confirmed / Unclear / Missing / Questions); "Latest Results" with **Open Latest Results** primary; "Analysis history" table (version, date, model/prompt version, counts, status, "View" link); request text card (with Edit Request); Deliverables/“Go to” links: Results, Questions, Brief, Checklist; Export button when brief exists; TBC count callout. |
| Navigation | Sidebar; breadcrumb: My Projects / <Project> / Overview. |
| Buttons | **Open Latest Results** primary; "Edit Request" secondary; "Delete Project" danger ghost; "Back to Projects" link. |
| Interactions | History row opens that analysis; delete confirm; archive toggles. |
| Data displayed | Project, requests versions, analyses history, latest counts. |
| Empty state | If latest analysis failed: "The last analysis did not finish. Your request is saved." + **Try Again** primary. |
| Error state | Project not found: custom 404 page "Project not found" with "Back to My Projects". |
| Next action | Open Latest Results (or Brief if already generated). |

### 2.13 Help Centre — `/help/`

| Aspect | Detail |
|---|---|
| Purpose | Teach a first-time user without frustration. |
| Layout | Public top nav or app sidebar; two-column with sticky table of contents on desktop; single column on mobile. |
| Main sections | Getting Started (5 steps with links), How the analysis works (plain words, short diagram), What Confirmed / Unclear / Missing mean (coloured example badges + explanation), Understanding evidence and quotes, Writing a good question, FAQ (8–10 questions: Is my data private? Does CLARUS write the contract? Does it send messages? How accurate is it? What if AI fails? Can I edit results?), Glossary (request, requirement, evidence, contradiction, brief, TBC), Feedback note. |
| Navigation | Top nav link; sidebar; in-page ToC. |
| Buttons | Links to **Get Started** (public) or **Start New Analysis** (logged in) as primary CTA. |
| Interactions | ToC scroll, FAQ accordions (native `<details>` or Bootstrap collapse). |
| Data displayed | Static content. |
| Empty state | Not applicable. |
| Error state | Static; no known errors. |
| Next action | Start a new analysis or return to Dashboard. |

### 2.14 Profile — `/profile/`

| Aspect | Detail |
|---|---|
| Purpose | View and update basic personal details. |
| Layout | Card with account summary avatar initials, name, email, role; form for display name and role; "Save Profile" primary. |
| Main sections | Account info; form; link to Settings; link to Help. |
| Navigation | Sidebar bottom (Profile); breadcrumb: Dashboard / Profile. |
| Buttons | **Save Profile** primary; "Cancel" ghost. |
| Interactions | Inline validation; success toast "Profile saved". |
| Data displayed | Name, email, role, join date. |
| Empty state | Not applicable. |
| Error state | "Could not save profile. Try again." Values kept. |
| Next action | Back to Dashboard or Settings. |

### 2.15 Settings — `/settings/`

| Aspect | Detail |
|---|---|
| Purpose | Control account security and data. |
| Layout | Sections as cards: Account & Role, Password (P1), Data & Privacy, Danger Zone (delete account). |
| Main sections | Role change (with note: changes labels only); change password (P1); data notice (what is stored, Gemini processing, how to delete); "Delete Account" opens confirmation modal listing consequences. |
| Navigation | Sidebar bottom (Settings); breadcrumb: Dashboard / Settings. |
| Buttons | **Save Settings** primary; "Change Password" secondary (P1); "Delete Account" danger. |
| Interactions | Confirmation modal requires typing account email to confirm delete; toasts for success/errors. |
| Data displayed | Current settings; privacy note. |
| Empty state | Not applicable. |
| Error state | Delete failure: "We could not delete your account. Nothing was changed. Try again." |
| Next action | Back to Dashboard. |

### 2.16 Professional Discovery *(deferred, post-MVP)* — `/professionals/`

| Aspect | Detail |
|---|---|
| Purpose | Optional, simple opt-in directory. Only exists if D-07 is approved after the MVP. |
| Layout | Public top nav; search by skill; grid of profile cards; one link from Brief page and footer. Never inside the 5-step stepper. |
| Main sections | Search; profile cards (display name, headline, skills chips, portfolio link, location optional, **Contact** mailto button); note "CLARUS does not manage payments, contracts or bids."; empty state. |
| Navigation | Top nav/footer only; "Back to brief" link. |
| Buttons | **Contact** (mailto link) per card; no bidding or payment buttons. |
| Interactions | Client-side search filter; contact opens user's email app. |
| Data displayed | Only opt-in visible profiles. |
| Empty state | "No professionals have listed themselves yet. You can still share your brief with any developer." |
| Error state | "We could not load professionals right now." |
| Next action | Contact a professional directly, or copy/download the brief. |

---

## 3. Zero-Confusion UX architecture (Task 11)

### 3.1 What a visitor sees first

- **Hero (first screen):** product name, tagline, one-sentence explanation, **one primary button (Get Started)** and a sample result preview image/card showing Confirmed, Unclear and Missing badges.
- **Role clarity:** two simple cards below the hero: "I'm a freelancer / developer" and "I'm a client with an idea". Each has one line: what you will do next.
- **Everyone starts in the same place:** **Get Started** → Signup → role cards → Dashboard. Clients do not need a separate URL or hidden page.

### 3.2 How clients and professionals know their journey

| Signal | Where |
|---|---|
| Role chosen at signup with plain descriptions | Signup step 2 |
| Greeting on Dashboard names the role ("Freelancer" / "Client") | Dashboard |
| Client labels everywhere ("Describe My Project", "Things to decide") | Buttons, page titles, empty states |
| Role can be changed in Settings | Settings |
| No different hidden flow to learn | Same engine, same pages |

### 3.3 Navigation hierarchy

```mermaid
flowchart TD
    ROOT[CLARUS]

    ROOT --> PUBLIC[Public]
    ROOT --> APP[After Login]

    PUBLIC --> P1[Landing /]
    PUBLIC --> P2[Login /accounts/login/]
    PUBLIC --> P3[Signup /accounts/signup/]
    PUBLIC --> P4[Help Centre /help/]
    PUBLIC -. post-MVP .-> P5[Professional Directory /professionals/]

    APP --> SIDEBAR[Left Sidebar]
    APP --> TOPBAR[Top Bar]

    SIDEBAR --> S1[Dashboard]
    SIDEBAR --> S2[New Analysis]
    SIDEBAR --> S3[My Projects]
    SIDEBAR --> S4[Saved Briefs]
    SIDEBAR --> S5[Help Centre]
    SIDEBAR --> S6[Profile]
    SIDEBAR --> S7[Settings]
    SIDEBAR --> S8[Log Out]

    S2 --> F1[Projects /new]
    S3 --> F2[Project Details]
    F2 --> F3[Results]
    F2 --> F4[Questions]
    F2 --> F5[Brief Editor]
    F2 --> F6[Checklist]
    F2 --> F7[Export PDF / Copy]
```

### 3.4 Sidebar (app pages)

| Position | Item | Icon | Notes |
|---|---|---|---|
| Top | CLARUS logo + "Clarity." | Logo | Links to Dashboard |
| Main | Dashboard | grid | Active state: blue-tinted pill |
| Main | New Analysis | plus-circle | Client label: "New Project" / "Describe My Project" |
| Main | My Projects | folder | Client label: "My Projects" |
| Main | Saved Briefs | file-text | Only projects with briefs |
| Bottom group | Help Centre | question-circle | Also available publicly |
| Bottom group | Profile | person | — |
| Bottom group | Settings | gear | — |
| Bottom group | Log out | box-arrow-right | POST form |
| Mobile | Hamburger opens off-canvas drawer; closes on Escape and on link click; focus returns to toggle | — | — |

### 3.5 Top bar

- Left: hamburger (mobile/tablet) + breadcrumb on app pages.
- Right: Help icon (small, links to Help Centre), user avatar menu (Profile, Settings, Log out).
- Kept minimal. No global search, no notifications bell in the MVP (not needed; fewer things to confuse).

### 3.6 Buttons hierarchy

| Type | Style | Use |
|---|---|---|
| Primary | Filled electric blue (#2563EB), white text, min height 44 px | One per page/section: the next step |
| Secondary | Outline, white text | Optional alternative (Copy, Save, Back) |
| Ghost/text | Text only with subtle hover | Cancel, Back links, View in request |
| Danger | Red text/border, filled red only in confirm dialog | Delete project/account |
| Icon button | 44×44 px, icon with accessible label | Menu, close, show password |

**Label rule:** a button label says what happens next ("Generate Project Brief"), not "Submit" or "Go". After a click, the next page title matches the button wording.

### 3.7 Stepper (progress indicator)

Shown from the first analysis onward: **Request → Results → Questions → Brief → Checklist**.

| State | Look |
|---|---|
| Done | Green check icon + label, clickable to that step |
| Current | Blue ring + bold label, `aria-current="step"` |
| Locked | Muted grey + lock icon, tooltip explains what is needed first |
| Failed on current result | Current step shows amber warning dot + text label "Needs retry" |

Rules: identical on desktop (horizontal) and mobile (horizontal scroll or compact dots + current step label). Clients see friendly names: "Describe project → Results → Questions to answer → My brief → Checklist".

### 3.8 Breadcrumbs

Format: `My Projects / <Project title> / Results`. Truncate long titles with tooltip showing full text. Present on all project pages; not on Dashboard.

### 3.9 Tooltips and contextual help

| Element | Tooltip / help text |
|---|---|
| Confirmed badge | "The client clearly said this. The quote below is from their message." |
| Unclear badge | "The client mentioned this, but it needs more detail before work can start." |
| Missing badge | "The client did not mention this. It is a common need for this type of project." |
| TBC badge | "To be confirmed — this is not agreed yet." |
| Vague word chip | "This word means different things to different people. Ask a concrete question." |
| High/Medium/Low priority | "High: affects cost, time or core scope. Medium: affects build details. Low: nice to know." |
| "View in request" | "Show the client's exact words." |
| Pending checklist item | "Available after the client confirms this item." |
| AI draft label | "Created by AI from confirmed items. Review and edit before sharing." |
| Why this matters | Inline helper text, not tooltip, for questions |

Tooltips: Bootstrap tooltip/popover, keyboard focusable trigger, Escape closes, aria-describedby. Do not hide required info in a tooltip only.

### 3.10 Onboarding for first-time users

1. **Landing:** "How it works" 3 steps + sample result preview.
2. **After signup:** one short welcome card on Dashboard (not a multi-screen tour) with 3 steps and "Try a Sample" secondary button. Dismissible; dismissal saved.
3. **New Analysis:** right-side tips panel and placeholder example; sample buttons.
4. **First results:** a small dismissible "How to read this page" hint row: "Confirmed = clearly said · Unclear = needs detail · Missing = not mentioned. Click any quote to see it in the request."
5. **Contextual:** tooltips on badges, locked stepper steps, "Why this matters" under questions.
6. **Help Centre:** always one click away from top bar and sidebar.

### 3.11 Empty states (all pages)

| Page | Empty state message | Primary action |
|---|---|---|
| Dashboard | "No projects yet. Paste your first client request — or try a sample." | **Start New Analysis** (secondary: **Try a Sample**) |
| My Projects | "No projects yet. Your analysed requests and briefs will appear here." | **Start New Analysis** |
| Saved Briefs | "No briefs yet. Analyse a request, then generate a brief." | **Start New Analysis** |
| Results (0 items) | "We could not find clear requirements in this request. Try adding more details." | **Edit Request** |
| Questions | "No questions needed — everything looks confirmed." | **Generate Project Brief** |
| Brief | "No brief yet. Generate one from your confirmed requirements." | **Generate Project Brief** |
| Checklist | "No checklist yet. Generate one from your brief." | **Generate Checklist** |
| Checklist all done | "All work items are done. Pending items are still waiting for the client." | **Export Brief as PDF** |
| Professionals (deferred) | "No professionals have listed themselves yet." | Copy/Download brief |

Every empty state: icon, short title, one explanation line, one action.

### 3.12 How users understand results and know what to do next

| Question a user may ask | Answer in the UI |
|---|---|
| What does this page show? | One-line summary at the top: "We found 2 confirmed, 2 unclear and 6 missing items." |
| Why is this item Unclear? | Inline reason line: "Needs detail: which payment methods?" or "Vague word: 'ASAP' — no date given." |
| Where did this come from? | Quote under each Confirmed/Unclear item + "View in request" highlight. Missing items say "Not mentioned by client." |
| What do I do now? | Bottom next-step bar with one primary button that matches the stepper. |
| What if I disagree with the AI? | Edit Request (new analysis) or edit brief; AI suggestions are labelled separately from client facts. |
| Can I go back? | Completed stepper steps, breadcrumbs, and "Back to …" links are always present. |

### 3.13 Returning users

- Login lands on Dashboard.
- Dashboard recent projects and My Projects open Project Details.
- Project Details is the hub: latest results primary, history timeline lists every analysis (date, counts, status), links to Brief/Checklist/Export.
- Saved Briefs lists all projects with a brief.
- Browser back works on tabs and filters because filters can use URL parameters (`?status=unclear`) — P1; MVP tabs can be client-side.

### 3.14 Error-page guidance

| Code | Page | Content |
|---|---|---|
| 404 | "Page or project not found" | "That page does not exist, or it is not yours." + **Back to Dashboard** (or **Go Home**) |
| 403 | "You cannot open this page" | Only if needed; ownership returns 404 by design |
| 500 | "Something went wrong on our side" | "Your saved projects are safe. Try again in a moment." + **Back to Dashboard** + link to Help |
| 429 (login throttle) | Inline | "Too many attempts. Please wait a minute and try again." |
| Offline | Banner | "You are offline. Check your internet connection." |

### 3.15 Primary CTA per important page (summary)

| Page | Primary CTA | Next page |
|---|---|---|
| Landing | Get Started | Signup |
| Signup | Create Account | Dashboard |
| Login | Log In | Dashboard |
| Dashboard | Start New Analysis | New Analysis |
| New Analysis | Analyse Request | Results |
| Results | View Clarification Questions | Questions |
| Questions | Generate Project Brief | Brief Editor |
| Brief Editor | Generate Checklist | Checklist |
| Checklist | Export Brief as PDF | PDF download |
| Project Details | Open Latest Results | Results |
| Help Centre | Get Started / Start New Analysis | Signup / New Analysis |

**Rule:** the bottom next-step bar never shows two filled buttons. If a secondary action exists, it is outline style.
