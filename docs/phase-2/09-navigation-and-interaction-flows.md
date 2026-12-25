# CLARUS — Phase 2: Navigation and Interaction Flows

**Deliverable:** 12. Complete navigation flow · 14. Interaction specifications (navigation side)
**Phase:** 2 — UI/UX Design
**Status:** Draft. Design specification only. No application code.
**Skill check (`ui-ux-pro-max`):** predictable back, deep links, max 5 bottom-nav items (not used; sidebar + drawer instead), clear focus, no overloaded nav, every page has one next action.

---

## 1. Navigation principles

1. **One shell for the workspace.** Every logged-in app page has the same sidebar, top bar and breadcrumb. Only the content changes.
2. **One primary action per page.** It is always the next step in the project flow, or the first step when no project is open.
3. **Every page answers three questions** (Section 3): Where am I? What can I do here? What should I do next?
4. **The next page title matches the button label.** "Generate Project Brief" opens the Project Brief page; "View Clarification Questions" opens the Clarification Questions page.
5. **Nothing important is hidden in a menu.** Edit/Copy/Export are visible buttons where they matter; the overflow menu holds secondary and destructive actions.
6. **Back is always possible.** Breadcrumb + stepper + "Back to …" links. Browser back works because navigation is normal page loads (no SPA router).
7. **Guests see the product before signup** through the read-only landing demo (D-10). They cannot run their own analysis without an account (Q-02 default).
8. **No marketplace navigation.** No "Find talent", "Post a job", "Bids", "Payments" or "Messages" anywhere.

---

## 2. Site map

```mermaid
flowchart TD
    ROOT["CLARUS"] --> PUB["Public"]
    ROOT --> AUTH["Signup / Login flow"]
    ROOT --> APP["Workspace (login required)"]

    PUB --> L["Landing /"]
    PUB --> HC["Help Centre /help/"]
    PUB --> LI["Login /accounts/login/"]
    L -->|"sample tabs (read-only, on page)"| DEMO["Read-only demo #demo"]
    L -->|"footer links"| HC
    L -->|"Get Started / Analyse a Project"| SU
    L -->|"Log in"| LI

    AUTH --> SU["Signup /accounts/signup/ (Step 1 of 2)"]
    AUTH --> LI
    AUTH --> OB["Onboarding /onboarding/ (Step 2 of 2)"]
    SU -->|"Create Account"| OB
    OB -->|"Continue"| DB
    LI -->|"Log In"| DB

    APP --> DB["Dashboard /dashboard/"]
    APP --> MP["My Projects /projects/"]
    APP --> MB["My Briefs /projects/?view=briefs"]
    APP --> PR["Profile & Settings /profile/ and /settings/"]
    APP --> HC

    DB -->|"New Analysis / Describe My Project"| NA["New Analysis /projects/new/"]
    DB -->|"Recent project"| PD["Project Details /projects/:id/"]
    DB -->|"Try a Sample"| NA
    MP -->|"Open"| PD
    MB -->|"Open brief"| BR

    NA -->|"Analyse Request"| LO["Analysis Loading"]
    PD -->|"Edit Request"| ER["Edit Request /projects/:id/edit-request/"]
    ER -->|"Save & Analyse"| LO
    LO -->|"Completed"| RES["Results /projects/:id/analysis/:aid/"]
    LO -->|"Failed"| ERR["Error panel + Try Again"]

    PD --> RES
    PD --> Q["Questions /projects/:id/questions/"]
    PD --> BR["Brief Editor /projects/:id/brief/"]
    PD --> CL["Checklist /projects/:id/checklist/"]

    RES -->|"View Clarification Questions"| Q
    Q -->|"Generate Project Brief"| BR
    BR -->|"Generate Checklist"| CL
    BR -->|"Copy / Export PDF"| OUT["Clipboard or PDF download"]
    CL -->|"Export Brief as PDF"| OUT
    CL -->|"Copy Brief"| OUT

    PR -->|"Log out (POST)"| L
    HC -->|"Get Started / Log in"| SU
```

### 2.1 Page map and next actions

| # | Page | URL | Access | Primary actions (one filled) | Secondary actions | Next page |
|---|---|---|---|---|---|---|
| 1 | Landing | `/` | Public (role-aware if logged in) | **Get Started** / **Analyse a Project** | See How It Works, Start as a Client/Freelancer (outline), Try the sample, demo tabs | Signup (logged in: New Analysis) |
| 2 | Login | `/accounts/login/` | Public | **Log In** | Create an account, Forgot password → Help `#password-help`, Back to home | Dashboard or safe `next` |
| 3 | Signup (Step 1) | `/accounts/signup/` | Public | **Create Account** | Log in, Back to home, Terms/Privacy links | Onboarding |
| 4 | Onboarding (Step 2) | `/onboarding/` | Login (after signup) | **Continue** | Log out | Dashboard |
| 5 | Dashboard | `/dashboard/` | Login | **New Analysis** (client: **Describe My Project**); empty state: **Create Your First Analysis** (client: **Create Your First Project**) | Try a Sample, View all projects, Help, My Briefs, recent rows | New Analysis / Project Details |
| 6 | New Analysis | `/projects/new/` | Login | **Analyse Request** (client: **Analyse My Project**) | Try a sample chips, Clear, Cancel, guided prompts (client) | Analysis Loading |
| 7 | Analysis Loading | `/projects/<id>/analysis/<aid>/loading/` | Owner | None while running; on error **Try Again** | Back to Projects (error only) | Results / error panel |
| 8 | Analysis Results | `/projects/<id>/analysis/<aid>/` | Owner | **View Clarification Questions** (client: **See Questions to Answer**) | Edit Request, Back to Projects, filter tiles, View in request, Open question | Questions |
| 9 | Clarification Questions | `/projects/<id>/questions/` | Owner | **Generate Project Brief** (client: **Generate My Project Brief**) | Copy Selected Questions, Select all, Edit, Copy, Mark resolved, Dismiss, Add answer | Brief Editor |
| 10 | Project Brief Editor | `/projects/<id>/brief/` | Owner | **Generate Checklist** | Save Brief, Copy Brief, Export PDF, Back to Questions, outline links | Checklist |
| 11 | Deliverables Checklist | `/projects/<id>/checklist/` | Owner | **Export Brief as PDF** | Copy Brief, Back to Brief, Open question | PDF download / Brief |
| 12 | My Projects | `/projects/` | Login | **New Analysis** (client: **Describe My Project**) | Search, filters, Open, Edit request, Export PDF, Delete | Project Details / New Analysis |
| 13 | My Briefs | `/projects/?view=briefs` | Login | **New Analysis** (client: **Describe My Project**); empty: **Start New Analysis** | Search, brief-status filters, Open brief, Export PDF, Copy brief, Open project, Delete | Brief Editor |
| 14 | Project Details | `/projects/<id>/` | Owner | **Open Latest Results** (draft: **Run Analysis**; failed: **Try Again**) | Edit Request, step links, Show full request, menu: Delete | Results / Questions / Brief / Checklist |
| 15 | Help Centre | `/help/` | Public (app shell if logged in) | **Get Started** (logged in: **Start New Analysis**) | ToC, quick-jump chips, FAQ, Contact email, Back to sample | Signup / New Analysis / in-page anchors |
| 16 | Profile & Settings | `/profile/`, `/settings/` | Login | **Save Profile** / **Save Settings** | Tabs, Cancel, Change Password (P1), Delete Account, Log out | Stay / Dashboard (via sidebar) |
| 17 | Error pages | any | Public / login | **Back to Dashboard** / **Go Home** / **Back to My Projects** | Reload, Help Centre | Recovery page |
| — | Professional Discovery (deferred) | `/professionals/` | Post-MVP only | — | — | Not designed for the MVP (D-07) |

**Pages kept from Phase 1 that are not in the Phase 2 brief page list:** Project Details (page 14) is kept as the project hub. "Saved Briefs" becomes My Briefs (a saved view of My Projects). Role selection is merged into Onboarding (Step 2 of signup). These are recorded in File 00.

---

## 3. Every page answers three questions

| Page | 1. Where am I? | 2. What can I do here? | 3. What should I do next? |
|---|---|---|---|
| Landing | Public home of CLARUS | Understand the product, try the sample, start an account | **Analyse a Project** / **Get Started** |
| Login | Login page | Sign in | **Log In** |
| Signup | Step 1 of 2 · Account | Create my account | **Create Account** → Step 2 |
| Onboarding | Step 2 of 2 · Your goal | Choose my goal | **Continue** → Dashboard |
| Dashboard | Overview (sidebar active, no breadcrumb) | See counts, recent projects, quick actions | **New Analysis** / first-run CTA |
| New Analysis | Dashboard / New Analysis | Paste or describe a request, try a sample | **Analyse Request** |
| Loading | Analysing request | Watch real stages; keep tab open | Wait → Results (or Try Again) |
| Results | My Projects / … / Results · Step 2 | Read findings, filter, see quotes | **View Clarification Questions** |
| Questions | … / Questions · Step 3 | Review, edit, copy, resolve questions; add answers | **Generate Project Brief** |
| Brief | … / Brief · Step 4 | Edit the document, keep TBC items, copy/export | **Generate Checklist** |
| Checklist | … / Checklist · Step 5 | Tick work items, see pending items, export | **Export Brief as PDF** |
| My Projects | Dashboard / My Projects | Search, filter, open, edit, delete | Open a project or **New Analysis** |
| My Briefs | Dashboard / My Briefs | Find and open a brief | **Open brief** or **New Analysis** |
| Project Details | My Projects / … / Overview | Open results, jump to steps, see history | **Open Latest Results** |
| Help Centre | Help Centre | Learn the statuses and flow, find answers | **Get Started** / **Start New Analysis** |
| Profile & Settings | Dashboard / Profile (or Settings) | Edit name/role or account settings | **Save Profile** / **Save Settings** |
| 404 / 500 | Error page | Recover | **Back to Dashboard** / **Go Home** |

---

## 4. Global navigation components

### 4.1 Public top navigation (Landing, Help logged out)

| Part | Rule |
|---|---|
| Height / style | 72 px, sticky, translucent dark base with light blur; bottom border appears after 8 px scroll; z-index 100. |
| Left | Full logo → `/`. |
| Centre | Home, How It Works (`#how-it-works`), Features (`#features`), For Clients (`#for-clients`), For Freelancers (`#for-freelancers`). Shown ≥992 px. Active section: text primary + 2 px indigo underline. |
| Right | **Log in** (ghost, 44 px) + **Get Started** (primary, 44 px). Logged in: **Dashboard** + **New Analysis**. |
| Mobile (<992) | Logo + 44 px hamburger (`bi-list`, `aria-expanded`, `aria-controls`). Right-side drawer `min(320px, 86vw)`: links 48 px, then **Log in** secondary + **Get Started** primary (full width). Focus trap, Esc, backdrop click, focus returns. |
| Accessibility | `<nav aria-label="Main">`; skip link before it; `aria-current="location"` for the active section (optional scroll-spy). |

### 4.2 App sidebar

| Part | Rule |
|---|---|
| Items | Overview · New Analysis (client: New Project) · My Projects · My Briefs · Help Centre · Profile · Settings · Log out |
| Active state | `aria-current="page"`, `brand/soft` background, 3 px indigo left bar, text primary, icon indigo. |
| Grouping | Main workspace items at top; spacer; Help Centre; divider; Profile; Settings; Log out. No collapsible groups (keeps it obvious). |
| Fixed vs drawer | Fixed 248 px at ≥992 px; off-canvas drawer <992 px from the left (`min(280px, 84vw)`), opened by the top-bar hamburger. |
| Drawer behaviour | Focus trap; Esc closes; backdrop closes; link click closes; body scroll lock; focus returns to the hamburger. |
| Log out | POST form with CSRF. |

### 4.3 Top bar, breadcrumb, avatar menu

- Sticky 64 px; left: hamburger (<992) + breadcrumb (hidden on Dashboard → label "Overview"); right: Help icon link + avatar menu.
- Breadcrumb format: `My Projects / <Project title> / <Page>` (e.g., Results, Questions, Brief, Checklist, Overview); 14 px; current page is not a link; long project titles truncate at 32ch with a tooltip.
- Dashboard has no breadcrumb: "Overview" label.
- Avatar menu: name + email + role header; Profile; Settings; divider; Log out (POST). Role badge uses the role label.
- No global search, no notifications bell (MVP).

### 4.4 Stepper (project steps)

**Order:** 1 Request → 2 Results → 3 Questions → 4 Brief → 5 Checklist.
**Shown on:** Project Details, Results, Questions, Brief, Checklist. Not on Dashboard, New Analysis (before save), Loading, My Projects, My Briefs, Help, Profile & Settings.

| State | Look | Behaviour |
|---|---|---|
| **Done** | 28 px circle with confirmed green tint and check icon; label `text/secondary` | Clickable link to that step (if the data still exists) |
| **Current** | 28 px circle `brand/soft` + indigo ring; label `text/primary` 600; `aria-current="step"` | Not a link (you are here) |
| **Available** | 28 px circle `surface/subtle` + `#33455F` border, number 13 px; label `text/secondary` | Clickable link (step data exists, e.g., a brief already generated) |
| **Locked** | 28 px circle with lock icon `text/muted`; label `text/muted` | Not a link; reason shown in a tooltip and as `aria-description` text: Brief → "Generate a brief from your questions first." Checklist → "Generate a checklist from your brief first." |

**Availability rules (data-based, so no new backend feature is needed):**

| Step | Available when | Locked when |
|---|---|---|
| 1 Request | Always, for a saved project | Never |
| 2 Results | A completed analysis exists | No completed analysis yet |
| 3 Questions | A completed analysis exists (questions may be 0 → empty state) | No completed analysis yet |
| 4 Brief | A brief record exists | No brief yet → lock with "Generate a brief from your questions first." |
| 5 Checklist | A checklist exists (at least one item) | No checklist yet → lock with "Generate a checklist from your brief first." |

- **Current** = the page's own step on Results/Questions/Brief/Checklist. On Project Details, the furthest available step gets an indigo "Next" ring (and `aria-current="step"` named "Next step").
- **Done** = steps earlier in the order than the current page (or the furthest available step on Project Details) that are available.
- Client labels: Describe project · Results · Questions to answer · My brief · Checklist.
- Mobile (<768): horizontal scroll with scroll snap, 44 px targets; the current step is scrolled into view on load; a compact text line above ("Step 2 of 5 · Results") is shown for screen readers and small screens. Connectors 2 px lines: filled indigo up to the current step, `#33455F` after.
- Interaction: no animation when clicking; 150–300 ms colour/connector transition when a step unlocks after generation.

### 4.5 Footer (public pages)

- Columns: brand + tagline; Platform (About CLARUS, Features, How It Works, Help Centre); Support & Legal (Contact, Privacy Policy, Terms).
- Links: About/Contact/Privacy/Terms → Help Centre anchors (no extra pages in the MVP). Features/How It Works → landing anchors. Help Centre → `/help/`.
- Bottom line: "© 2026 CLARUS. Clarity Before Creativity." + "CLARUS helps you clarify requirements. It does not give legal advice. CLARUS is not a marketplace and does not handle payments or contracts."
- Not shown inside the app shell (sidebar + top bar cover navigation).

---

## 5. Primary user flows

### 5.1 Flow A — Freelancer: first project from a client message

```mermaid
flowchart LR
    A["Landing /"] -->|"Get Started"| B["Signup — Step 1: name, email, password, terms"]
    B -->|"Create Account"| C["Onboarding — Step 2: Understand a client's request"]
    C -->|"Continue"| D["Dashboard — empty state: Create Your First Analysis"]
    D -->|"Create Your First Analysis"| E["New Analysis — paste request / Load sample"]
    E -->|"Analyse Request"| F["Analysis Loading — real stages, no fake %"]
    F -->|"Completed"| G["Results — 2 Confirmed, 2 Unclear, 6 Missing"]
    G -->|"View Clarification Questions"| H["Questions — review, edit, mark resolved, copy"]
    H -->|"Generate Project Brief"| I["Brief Editor — edit, TBC items stay TBC"]
    I -->|"Generate Checklist"| J["Checklist — tick work items, pending stay locked"]
    J -->|"Export Brief as PDF"| K["PDF downloaded / Copy Brief"]
    K -->|"My Projects"| L["My Projects / Project Details hub"]
```

| Step | Page | User action | System response | If it fails |
|---|---|---|---|---|
| 1 | Landing | Clicks **Get Started** (or **Analyse a Project**) | Opens Signup Step 1 (goal query saved if clicked from a role card) | — |
| 2 | Signup | Enters name, email, password, confirms, ticks terms, clicks **Create Account** | Inline validation; account created; redirect to Onboarding | Errors under fields; values kept; email-exists message with Login link |
| 3 | Onboarding | Selects "Understand a client's request", clicks **Continue** | Role set to freelancer; dashboard opens with Getting Started card | Inline alert; selection kept |
| 4 | Dashboard (empty) | Clicks **Create Your First Analysis** or **Try a Sample** | Opens New Analysis (sample pre-filled if Try a Sample) | Inline error + Try Again if data fails |
| 5 | New Analysis | Pastes the request (30–5,000 chars) or loads a sample; optional title/type; clicks **Analyse Request** | Saves project + request, opens Loading screen | Form errors; save error alert; text kept |
| 6 | Loading | Waits; keeps tab open | Real stages tick (Mode A) or honest indeterminate state (Mode B); Clu thinking | Error panel: "We could not finish the analysis. Your request is saved." **Try Again** / **Back to Projects** |
| 7 | Results | Reads summary; filters; clicks **View in request**; clicks **View Clarification Questions** | Highlights quote in request; marks hint (dismissible) | Quote not found → toast; page load error → alert + refresh |
| 8 | Questions | Reviews/edits questions; unticks what they do not need; marks some resolved; copies selected; clicks **Generate Project Brief** | Saves edits/status; copy toast or fallback modal; builds brief; opens Brief Editor | Save/copy errors keep text; toast + retry/copy manually |
| 9 | Brief Editor | Reviews AI draft; edits fields; sees TBC list; optionally copies/exports; clicks **Generate Checklist** | Autosaves after 1.5 s; status updates; checklist generated; opens Checklist | Save error banner + Retry Save; text kept; PDF error → Copy Brief |
| 10 | Checklist | Ticks work items; opens a pending item's question; clicks **Export Brief as PDF** | Toggle saves; progress updates; PDF downloads | Toggle reverts + toast; PDF error toast with Copy Brief |

### 5.2 Flow B — Client: from an idea to a brief

```mermaid
flowchart LR
    A["Landing — For Clients card"] -->|"Start as a Client"| B["Signup — Step 1 (goal=client saved)"]
    B -->|"Create Account"| C["Onboarding — Step 2: Define my own project requirements (pre-selected)"]
    C -->|"Continue"| D["Dashboard — client labels: Describe My Project"]
    D -->|"Describe My Project"| E["Describe Your Project — optional guided prompts + textarea"]
    E -->|"Analyse My Project"| F["Loading — friendly captions"]
    F -->|"Completed"| G["Results — 'Your request', friendlier summary"]
    G -->|"See Questions to Answer"| H["Questions to Answer — decide or tell your developer; add notes"]
    H -->|"Generate My Project Brief"| I["My Project Brief — edit, TBC stays TBC"]
    I -->|"Generate My Checklist"| J["Checklist — work items + pending items"]
    J -->|"Export Brief as PDF"| K["Share the brief with a developer (copy or PDF)"]
```

| Difference from Flow A | Client version |
|---|---|
| Entry | "Start as a Client" → signup; onboarding pre-selects "Define my own project requirements" |
| Onboarding result | Role = client; dashboard labels switch (Describe My Project, Questions to Answer, My Briefs) |
| New Analysis | H1 "Describe Your Project"; guided "Help me write it" card; textarea label "Your project idea"; primary **Analyse My Project** |
| Results | Summary sentence "We found 2 things you clearly said, 2 that need more detail and 6 that were not mentioned yet."; request panel "Your request"; primary **See Questions to Answer** |
| Questions | H1 "Questions to Answer"; primary **Generate My Project Brief**; copy works the same |
| Brief / Checklist | Title "My Project Brief" / same checklist rules; primary "Export Brief as PDF" |

**Small team and agency:** same flow and labels as the freelancer journey. They can choose "Team" or "Agency" in Profile → Role.

### 5.3 Flow C — Returning user

```mermaid
flowchart TD
    A["Login /accounts/login/"] -->|"Log In"| B["Dashboard"]
    L["Landing (already logged in)"] -->|"Dashboard"| B
    B -->|"Recent project"| C["Project Details hub"]
    B -->|"View all projects"| D["My Projects"]
    D -->|"Open"| C
    B -->|"My Briefs"| E["My Briefs"]
    E -->|"Open brief"| F["Brief Editor"]
    C -->|"Open Latest Results"| G["Results"]
    C -->|"Step links"| H["Questions / Brief / Checklist"]
    C -->|"Edit Request"| I["Edit Request — new version"]
    I -->|"Save & Analyse"| J["Loading → new Results"]
```

- Login respects a safe internal `next` parameter (FR-04), e.g., a bookmarked Results URL returns the user there after login.
- Project Details is the hub for a saved project: latest results, step links, request text, analysis history, delete.
- Old analyses and briefs stay accessible after a new request version (history rows).
- **Saved views:** no new pages; My Briefs is `/projects/?view=briefs`.

### 5.4 Flow D — Guest tries the sample, then signs up

1. Guest on Landing scrolls to `#demo` (or clicks "See How It Works" → then "See the sample analysis").
2. Clicks sample tabs (E-commerce / Portfolio / Booking app) and filter tabs (All / Confirmed / Unclear / Missing); clicks a card to highlight its quote. No data is saved; no API call.
3. Clicks **Analyse a Project** (demo CTA) or **Get Started** (nav) → Signup Step 1.
4. After signup + onboarding → Dashboard → New Analysis. The guest can click **Try a Sample** to load the same e-commerce request into the form, review it, and run a real analysis. (The demo data is not carried into the account automatically; this keeps the flow simple and avoids hidden state.)

### 5.5 Flow E — Error and recovery paths

| Situation | Page | What the user sees | Recovery |
|---|---|---|---|
| Request too short / too long | New Analysis | Inline error under the textarea; counter; values kept | Fix text; primary enables |
| Save request fails | New Analysis | Inline alert at top of form + values kept | Try again |
| Analysis fails | Loading | Error panel in the card: "We could not finish the analysis. Your request is saved." + plain reason | **Try Again** (new analysis from same request) or **Back to Projects** |
| Quote not found | Results | Toast "We could not find that quote in this version." | No highlight; user can still read the card |
| Edit question fails | Questions | Inline error in the card; text kept | Save again |
| Answer save fails | Questions | Inline error under the answers box; text kept | Save again / blur retries |
| Copy blocked | Questions, Brief, Checklist | "Copy manually" modal with selected text | Select + copy manually, Close |
| Toggle checklist fails | Checklist | Checkbox + progress revert; error toast | Toggle again |
| Brief autosave fails | Brief Editor | Red banner + Retry Save; text kept | Retry Save; manual Save Brief |
| PDF fails | Brief, Checklist | Toast with "Copy brief" action | Copy instead; retry later |
| Delete fails | My Projects, Project Details, Settings | Inline alert; nothing changed | Retry |
| Signed out / session expired | Any app save | Inline alert "Your session expired. Log in again to keep your changes." | Login with `next`; text kept where possible |
| Offline | Any page | Offline banner under the nav/top bar; server actions disabled | Reconnect; banner fades |
| 404 / not owner | Any URL | 404 card ("That page does not exist, or it is not yours.") | Back to Dashboard / My Projects / Home |
| 500 | Any URL | "Something went wrong on our side. Your saved projects are safe." | Back to Dashboard, Reload |
| Rate limited login | Login | Inline alert "Too many attempts. Please wait a minute and try again." | Wait and retry |

---

## 6. Button and link label dictionary

Use these labels everywhere. The label says what happens next.

| Action | Label | Style | Where |
|---|---|---|---|
| Start signup from landing | **Get Started** | Primary | Public nav, final CTA |
| Start signup from hero/demo | **Analyse a Project** | Primary | Hero, demo |
| Start as a role | **Start as a Client** / **Start as a Freelancer** | Secondary outline | Landing role cards |
| Sign in | **Log In** | Primary | Login |
| Create account | **Create Account** | Primary | Signup |
| Finish onboarding | **Continue** | Primary | Onboarding |
| Open login | Log in | Ghost/link | Public nav, auth pages |
| New request (freelancer) | **New Analysis** (header) / **Create Your First Analysis** (first-run empty state) | Primary | Dashboard, My Projects, sidebar |
| New request (client) | **Describe My Project** (header) / **Create Your First Project** (first-run empty state) | Primary | Dashboard, My Projects, sidebar "New Project" |
| Load sample request | **Try a Sample** | Secondary | Dashboard (card + empty state), My Projects empty, landing final CTA scrolls to demo |
| Sample chips | E-commerce / Portfolio / Booking app | Secondary small | New Analysis |
| Guided prompts (client) | **Put it in my request** | Secondary | New Analysis |
| Start analysis | **Analyse Request** (client: **Analyse My Project**) | Primary | New Analysis |
| Edit + re-analyse | **Save & Analyse** | Primary | Edit Request |
| Clear textarea | Clear | Ghost | New Analysis |
| Cancel input | Cancel | Ghost | New Analysis, Profile, modals |
| Results next step | **View Clarification Questions** (client: **See Questions to Answer**) | Primary | Results, next-step bar |
| Edit request | **Edit Request** | Secondary | Results, Project Details, My Projects menu |
| Show evidence | View in request | Ghost link | Results cards |
| Open a finding's question | Open question | Ghost link | Results, Brief TBC rows |
| Questions next step | **Generate Project Brief** (client: **Generate My Project Brief**) | Primary | Questions, next-step bar |
| Copy selected questions | **Copy Selected Questions** (mobile: Copy) | Secondary | Questions |
| Copy one question | Copy | Ghost | Question card |
| Edit question | Edit | Ghost | Question card |
| Resolve | **Mark resolved** / Reopen | Ghost | Question card |
| Dismiss question | Dismiss | Ghost (menu) | Question card menu |
| Restore dismissed | Restore all | Ghost link | Questions footer / empty state |
| Brief next step | **Generate Checklist** (client: **Generate My Checklist**) | Primary | Brief, next-step bar |
| Save brief | **Save Brief** | Secondary | Brief header |
| Copy brief | **Copy Brief** | Secondary | Brief, Checklist |
| Export | **Export PDF** (brief header) / **Export Brief as PDF** (checklist + next-step bar) | Secondary / Primary | Brief, Checklist |
| Retry save | **Retry Save** | Secondary | Brief error banner |
| Back | Back to Questions · Back to Brief · Back to Results · Back to Projects · Back to My Projects | Ghost link | Contextual |
| Checklist open question | Open question | Ghost link | Pending item |
| Projects list open | **Open** / **Open brief** | Secondary | My Projects, My Briefs, Project Details |
| Project hub next step | **Open Latest Results** (draft: **Run Analysis**; failed: **Try Again**) | Primary | Project Details |
| Save profile | **Save Profile** | Primary | Profile tab |
| Save settings | **Save Settings** | Primary | Settings tab |
| Password | **Change Password** / **Update Password** | Secondary / Primary (modal, P1) | Settings |
| Delete project | **Delete Project** (confirm, danger fill) | Danger | Delete modal |
| Delete account | **Delete Account** | Danger outline (opens modal) / Danger fill (confirm) | Settings, modal |
| Log out | Log out | Ghost | Sidebar, account card, avatar menu |
| Generic error retry | **Try Again** | Primary | Loading error, error panels |
| Error exit | **Back to Dashboard** / **Back to My Projects** / **Go Home** | Primary | 404 / 500 |
| Reload | Reload | Secondary | 500 |
| Modal cancel | Cancel | Secondary | All modals |
| Copy fallback close | Close | Secondary | Copy modal |
| Desktop layout | Desktop ≥992 | Yes (eye tracking, hero story) | Simplified |
| Mobile header action | **Create Your First Analysis** / **Create Your First Project** | Primary | Dashboard empty, My Projects empty |

**Rules:** no "Submit", "Go", "Click here", "OK" or "Yes". Use the real action word. In confirmation dialogs, the confirm button repeats the action ("Delete Project", "Update Checklist") and Cancel says "Cancel".

---

## 7. Back, return and history behaviour

| Situation | Behaviour |
|---|---|
| Browser Back | Normal page loads; browser history works for every page. Filters/tabs are client-side in the MVP, so Back returns to the previous page, not the previous filter (P1: GET params for shareable filters). |
| Breadcrumb | Always visible on project pages (not Dashboard); links to My Projects and the project hub. |
| Stepper | Done/available steps are links; current is not. |
| "Back to …" links | Present on: Questions (Back to Results via breadcrumb/stepper; empty state), Brief (Back to Questions), Checklist (Back to Brief), Project Details (Back to Projects via breadcrumb), New Analysis (Cancel → Dashboard / Project Details in edit mode), Help (in-page ToC only). |
| Unsaved changes in Brief | Autosave; leaving while a save is in flight shows no blocking prompt (saves are quick). If a save failed, the error banner remains until retried; leaving loses nothing already stored, and the user sees a beforeunload prompt only if there are unsaved changes after a failed save (optional; recommended). |
| Unsaved changes in New Analysis / Edit Request | Cancel with non-empty text asks: "Discard this request?" (Keep editing / Discard). |
| After login | Return to the safe internal `next` path, otherwise Dashboard. |
| After signup + onboarding | Dashboard with Getting Started card. |
| After deleting a project | My Projects (or Dashboard if deletion was started from Project Details?) → My Projects with toast "Project deleted." |
| After logout | Landing with toast? A simple flash message "You have been logged out." on Landing/Login. |
| After generating brief | Brief Editor (stay on page). |
| After generating checklist | Checklist page. |
| 404 | No auto-redirect; user chooses a recovery link. |
| External links | Only Mailto (contact) and Google Fonts (asset, not a link). No links that open new tabs except Terms/Privacy from Signup/Login (to protect form values). |

---

## 8. Focus and keyboard behaviour

| Interaction | Keys |
|---|---|
| Move through controls | Tab / Shift+Tab (logical order: skip link → public nav or sidebar → top bar → main → footer/bottom bar) |
| Activate button/link | Enter (links/buttons), Space (buttons, checkboxes, switches) |
| Close overlay | Esc (modal, drawer, dropdown, tooltip); focus returns to the trigger |
| Menus | Arrow Up/Down moves items; Home/End; Enter selects; Esc closes |
| Radio cards (Onboarding, guided goal) | Arrow keys change selection; Space selects |
| Checkbox lists | Space toggles |
| FAQ / Low priority / client answer | Enter/Space opens `<details>` |
| Submit request | Ctrl/Cmd + Enter in the textarea (when valid) |
| Focus ring | `:focus-visible` ring on every focusable element; never removed. Inset ring inside the sidebar. |
| After page load | Full page load starts at the top; skip link is first. Error pages move focus to the H1. |
| After modal close | Focus returns to the trigger. |
| After filter/tab change | Focus stays on the filter button; live region announces the result. |
| After question edit | Focus moves into the textarea; Save/Cancel returns focus to Edit. |
| After "View in request" | Focus stays on the button; live region announces the highlighted quote; the user can keep reading. |
| Sticky bars | Never cover the focused element; `scroll-padding-top: 88px` and bottom padding for mobile bars. |

---

## 9. Mobile navigation specifics

- Public nav → right drawer (links + Log in + Get Started). App → left sidebar drawer.
- Top bar 64 px: hamburger 44 px, breadcrumb truncated, Help icon 44 px, avatar 44 px.
- Stepper scrolls horizontally with snap; current step scrolled into view.
- Next-step bars are sticky at the bottom: one full-width primary (48 px); secondary copy actions live above or in the header.
- Result/question cards stack; filters wrap or scroll horizontally; no horizontal page overflow at 320–430 px.
- Touch targets ≥ 44 × 44 px with 8 px spacing; inputs 48 px; textarea text 16 px (no iOS zoom).
- Safe areas: sticky bottom bars use `padding-bottom: max(12px, env(safe-area-inset-bottom))`.
- No cursor-following mascot or hover-only actions on touch.

---

## 10. URL and anchor reference

| URL | Purpose |
|---|---|
| `/` | Landing (`#how-it-works`, `#features`, `#for-clients`, `#for-freelancers`, `#demo`) |
| `/accounts/signup/?goal=client|freelancer` | Signup (goal hint for Onboarding) |
| `/accounts/login/?next=<internal-path>` | Login with return path |
| `/onboarding/` | Goal / role step (Step 2 of 2) |
| `/dashboard/` | Dashboard |
| `/projects/` | My Projects (`?q=`, `?status=` P1; `?view=briefs` for My Briefs; `?filter=` P1) |
| `/projects/new/?sample=ecommerce|portfolio|booking` | New Analysis (optional sample prefill) |
| `/projects/<id>/` | Project Details (hub) |
| `/projects/<id>/edit-request/` | Edit Request (new version) |
| `/projects/<id>/analysis/<analysis_id>/loading/` | Analysis Loading screen |
| `/projects/<id>/analysis/<analysis_id>/` | Analysis Results (anchors: `#requirement-<id>`, `#contradictions`) |
| `/projects/<id>/analysis/latest/` | Redirect to latest results (Phase 1) |
| `/projects/<id>/questions/` | Clarification Questions (anchors: `#question-<id>`, `#low-priority`) |
| `/projects/<id>/brief/` | Project Brief Editor (anchors: `#overview`, `#objectives`, `#confirmed`, `#deliverables`, `#timeline`, `#constraints`, `#responsibilities`, `#budget`, `#to-be-confirmed`, `#client-answers`) |
| `/projects/<id>/checklist/` | Deliverables Checklist |
| `/help/` | Help Centre (`#getting-started`, `#analyse`, `#statuses`, `#brief`, `#faq`, `#about-clarus`, `#contact`, `#privacy`, `#terms`, `#glossary`, `#password-help`) |
| `/profile/` | Profile tab |
| `/settings/` | Settings tab |
| `/analyses/<id>/status/` | Status endpoint for loading stage polling (Phase 1; optional for Mode A) |

Query parameters and extra anchors are design targets; backend routes are implemented in later phases per the Phase 1 API plan.

---

## 11. Navigation QA checklist

- [ ] Every page has one clear primary action (filled indigo) and at most one.
- [ ] Every app page shows the sidebar, top bar and breadcrumb (Dashboard has no breadcrumb; "Overview" label instead).
- [ ] Project pages show the stepper with the correct current step and locked tooltips.
- [ ] Button labels match the destination page titles.
- [ ] Back paths exist on every flow: breadcrumb, stepper, "Back to …" links, browser Back.
- [ ] Mobile drawer traps focus, closes on Esc/backdrop/link click, and returns focus.
- [ ] No dead-end page; 404/500/error panels give a recovery action.
- [ ] No marketplace links or pages (no bids, payments, orders, contracts, commissions).
- [ ] Role labels switch correctly for client vs freelancer/team/agency.
- [ ] Deep links work for project pages; ownership failures return the 404 page.
- [ ] No hidden essential action: Edit, Copy, Export, Save, Next are visible buttons.
- [ ] Sticky bars never cover focused controls or page content.

Next: **File 10 — Component and Interaction Inventory**.
