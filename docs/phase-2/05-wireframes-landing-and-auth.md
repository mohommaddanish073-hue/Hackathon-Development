# CLARUS — Phase 2: Wireframes and High-Fidelity Specs — Landing and Auth

**Deliverables:** 5. Landing page wireframe · 7. Page wireframes · 8. High-fidelity UI direction · 9–11. Desktop, tablet and mobile layouts
**Pages in this file:** 1. Landing · 2. Login · 3. Signup · 4. Onboarding
**Status:** Draft. Design specification only. No application code.

### How to read the wireframes

- Each frame is a **layout map**, not a pixel-perfect drawing. Exact sizes, colours and tokens are in the tables below each frame.
- `[ Button ]` = primary button · `( Button )` = secondary button · `< Button >` = ghost/text button · `[====]` = input · `(( ))` = mascot · `▼` = dropdown · `☰` = menu button · `⊘` = icon button.
- Desktop frames assume 1440 px viewport with the 1240 px landing container. App pages assume 1440 px with the 248 px sidebar.
- Mobile frames assume 390 × 844 px. Tablet rules are in the responsive table for each page.
- All icons are Bootstrap Icons (written as `bi-*` names in specs). No emoji icons.

**Role labels:** the UI has two journeys (client and freelancer). Small team and agency use the freelancer labels. Labels are listed in each page spec.

---

## 1. Landing page — `/`

### 1.1 Purpose and "three questions"

| Question | Answer on this page |
|---|---|
| Where am I? | The public home of CLARUS, an AI requirement analysis platform. |
| What can I do here? | Understand the product in a few seconds, explore a read-only sample, or start an account. |
| What should I do next? | Click **Analyse a Project** (primary) to sign up, or **See How It Works** to learn more. |

**Access:** public. If the user is already logged in: replace "Log in" with "Dashboard" and "Get Started"/"Analyse a Project" links go to `/projects/new/` (label stays **New Analysis**).

**Page goals:** explain CLARUS within five seconds; show the three-status model; show both journeys; give a zero-risk demo; convert to signup.

### 1.2 Desktop wireframe (1440 px, container 1240 px)

```
┌─ NAV · 72 px sticky · logo left · links centre · actions right ───────────────────────────┐
│ [◈ CLARUS]    Home   How It Works   Features   For Clients   For Freelancers      Log in  [Get Started] │
└────────────────────────────────────────────────────────────────────────────────────────────┘

┌─ 1 · HERO · 2 columns 54 / 46 · 96 px top and bottom · static spotlight at top ───────────┐
│  CLARITY BEFORE CREATIVITY                         ┌────────────────────────────────────┐  │
│  Turn Unclear Project Requests                     │ EXAMPLE · E-commerce request       │  │
│  Into Clear Development Plans.                     │                                    │  │
│  ════════════════════════════════                  │  ┌──────────────────────────────┐  │  │
│  CLARUS helps clients and developers identify      │  │ Client message               │  │  │
│  missing requirements, clarify expectations and    │  │ "I need a modern e-commerce  │  │  │
│  build better project briefs before development    │  │  website ... ASAP."          │  │  │
│  begins.                                           │  └──────────────────────────────┘  │  │
│                                                    │            ~ scan beam ~           │  │
│  [ Analyse a Project → ]   ( See How It Works ↓ )  │  [✓ Confirmed 2] [ ! Unclear 2 ]   │  │
│  Try the read-only sample below. No account         │  [✕ Missing 6]      ╭──────────╮    │  │
│  needed to look.                                   │                     │   Clu    │    │  │
│                                                    │                     ╰──────────╯    │  │
│                                                    │  ┌──────────────────────────────┐  │  │
│                                                    │  │ Project brief         [TBC]  │  │  │
│                                                    │  │ Overview · Confirmed · TBC   │  │  │
│                                                    │  └──────────────────────────────┘  │  │
│                                                    │  <↻ Replay>                         │  │
│                                                    └────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────────────────────────────────────┘

┌─ 2 · PROBLEM / SOLUTION · two equal cards · 64 px gap ─────────────────────────────────────┐
│  THE PROBLEM                                          THE CLARUS WAY                         │
│  Guessing costs more than asking.                     Same request. Clear next steps.          │
│  ┌───────────────────────────────┐                   ┌───────────────────────────────┐      │
│  │ Before CLARUS                 │                   │ After CLARUS                  │      │
│  │ ✕ Unclear client messages     │                   │ ✓ Structured requirements     │      │
│  │ ✕ Missing details             │                   │ ✓ Clear questions             │      │
│  │ ✕ Hidden assumptions          │                   │ ✓ Better project briefs       │      │
│  │ ✕ Costly misunderstandings    │                   │ ✓ Defined deliverables        │      │
│  └───────────────────────────────┘                   └───────────────────────────────┘      │
└────────────────────────────────────────────────────────────────────────────────────────────┘

┌─ 3 · HOW IT WORKS · #how-it-works · 4-step horizontal timeline ────────────────────────────┐
│  HOW IT WORKS                                                                               │
│  From messy message to clear plan in four steps.                                            │
│   ① Paste your request ─── ② AI analyses ─── ③ Review unclear & missing ─── ④ Generate brief │
│   Paste the message or        Finds requirements,     See evidence, vague       Edit, save,  │
│   describe your idea.         vague words, gaps.      words and questions.       copy, PDF.  │
└────────────────────────────────────────────────────────────────────────────────────────────┘

┌─ 4 · FEATURES · #features · 3 × 2 cards (24 px gap) ───────────────────────────────────────┐
│  FEATURES                                                                                   │
│  Everything you need before development begins.                                             │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐                           │
│  │ [icon]           │  │ [icon]           │  │ [icon]           │                           │
│  │ AI Requirement   │  │ Ambiguity        │  │ Missing Info     │                           │
│  │ Analysis         │  │ Detection        │  │ Detection        │                           │
│  │ 2 lines ...      │  │ 2 lines ...      │  │ 2 lines ...      │                           │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘                           │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐                           │
│  │ Clarification    │  │ Project Brief    │  │ Deliverables     │                           │
│  │ Questions        │  │ Generator        │  │ Checklist        │                           │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘                           │
└────────────────────────────────────────────────────────────────────────────────────────────┘

┌─ 5 · TWO USER PATHS · #for-clients · #for-freelancers · two cards ─────────────────────────┐
│  FOR BOTH SIDES OF THE PROJECT                                                              │
│  ┌─────────────────────────────────────┐  ┌─────────────────────────────────────┐           │
│  │ [icon] FOR CLIENTS                  │  │ [icon] FOR FREELANCERS              │           │
│  │ Have a project idea?                │  │ Received an unclear client request? │           │
│  │ Turn it into clear requirements.    │  │ Understand it before development.   │           │
│  │ · prompt  · prompt  · prompt        │  │ · prompt  · prompt  · prompt        │           │
│  │ ( Start as a Client → )             │  │ ( Start as a Freelancer → )         │           │
│  └─────────────────────────────────────┘  └─────────────────────────────────────┘           │
└────────────────────────────────────────────────────────────────────────────────────────────┘

┌─ 6 · INTERACTIVE DEMO · #demo · read-only sample, no account needed ───────────────────────┐
│  TRY IT                                                                                     │
│  See an unclear request become clear.                              [ Read-only sample ]     │
│  [ E-commerce ] ( Portfolio ) ( Booking app )                                               │
│  ┌────────────────────────────────┐  ┌──────────────────────────────────────────────────┐  │
│  │ CLIENT MESSAGE                 │  │ [All 10] [✓ Confirmed 2] [! Unclear 2] [✕ Missing 6] │
│  │ "I need a modern e-commerce    │  │ ┌──────────────────────────────────────────────┐ │  │
│  │  website for my clothing       │  │ │ ✓ Confirmed · E-commerce website            │ │  │
│  │  business. Add payment options │  │ │ Client said: "e-commerce website"  [View]   │ │  │
│  │  and complete it ASAP."        │  │ └──────────────────────────────────────────────┘ │  │
│  │ (selected quote highlighted)   │  │ ┌──────────────────────────────────────────────┐ │  │
│  │                                │  │ │ ! Unclear · Payment options                 │ │  │
│  │ Not in the message?            │  │ │ Client said: "Add payment options" [View]   │ │  │
│  │ Missing items are listed on    │  │ └──────────────────────────────────────────────┘ │  │
│  │ the right with no quote.       │  │ (scroll for more cards)                          │  │
│  └────────────────────────────────┘  └──────────────────────────────────────────────────┘  │
│  Want to analyse your own request?   [ Analyse a Project → ]                                │
└────────────────────────────────────────────────────────────────────────────────────────────┘

┌─ 7 · FINAL CTA · centred panel, radius 24, static spotlight ───────────────────────────────┐
│                         Start Your Project With Clarity.                                    │
│              Turn your next request into a shared, clear plan — before work begins.          │
│                          [ Get Started → ]   ( Try the sample )                             │
└────────────────────────────────────────────────────────────────────────────────────────────┘

┌─ 8 · FOOTER · 3 columns + bottom line ─────────────────────────────────────────────────────┐
│ [◈ CLARUS] Clarity Before Creativity.  │ Platform: About · Features · How It Works · Help │ Support & Legal: Contact · Privacy · Terms │
│ CLARUS helps you clarify requirements. It does not give legal advice.    © 2026 CLARUS      │
└────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 1.3 Mobile wireframe (390 px)

```
┌──────────────────────────────┐
│ [◈] CLARUS             [☰]   │ 64 px sticky nav
├──────────────────────────────┤
│ CLARITY BEFORE CREATIVITY    │
│ Turn Unclear Project         │
│ Requests Into Clear          │
│ Development Plans.           │  H1 40 px
│ Supporting text, 3 lines     │
│ [ Analyse a Project → ]      │ full width 48 px
│ ( See How It Works )         │ full width 44 px
│ Try the read-only sample.    │
│ ┌──────────────────────────┐ │
│ │ EXAMPLE · E-commerce     │ │
│ │ [client message card]    │ │
│ │ [✓2] [!2] [✕6]           │ │ simplified 3-state fade
│ │ [project brief  [TBC]]   │ │
│ │               (( Clu ))  │ │ static 120 px
│ └──────────────────────────┘ │
├──────────────────────────────┤
│ Before CLARUS (4 rows)       │
│ After CLARUS (4 rows)        │ stacked
├──────────────────────────────┤
│ ① Paste your request         │ vertical timeline
│ ② AI analyses                │
│ ③ Review unclear & missing   │
│ ④ Generate brief             │
├──────────────────────────────┤
│ Feature cards (1 column)     │
├──────────────────────────────┤
│ For Clients card             │
│ ( Start as a Client )        │
│ For Freelancers card         │
│ ( Start as a Freelancer )    │
├──────────────────────────────┤
│ Demo: horizontal sample tabs │
│ [E-commerce][Portfolio][Book]│ scrollable
│ request card                 │
│ filter tabs (scrollable)     │
│ result cards                 │
│ [ Analyse a Project → ]      │
├──────────────────────────────┤
│ Start Your Project With      │
│ Clarity.                     │
│ [ Get Started → ]            │
│ ( Try the sample )           │
├──────────────────────────────┤
│ Footer links (2 columns)     │
│ © 2026 CLARUS                │
└──────────────────────────────┘
```

### 1.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Background | `surface/base` `#080B14`. One static hero spotlight at the top of the page, plus a second one inside the final CTA panel. No others. |
| Container | 1240 px max; 24 px side gutters desktop; 16 px mobile. |
| Grid | Hero 54/46; problem/solution 50/50; how-it-works 4 equal columns; features 3 columns; paths 2 columns; demo 40/60; footer 1.2fr / 1fr / 1fr. |
| Section rhythm | 96 px top/bottom desktop; 64 px tablet; 48 px mobile. Section headings left-aligned (not centred) except the final CTA. |
| Headings | Eyebrow `type/overline` in `brand/300` `#A5B4FC`; H2 `type/h2` 32 px desktop; one-line intro `body-lg` `text/secondary`, max 620 px. |
| Accent budget | Indigo on primary buttons, links, step rings and check icons. Violet only in the logo and one AI tag. Cyan only in logo dot, hero bead and info chips. Status colours only on the three status cards and the demo badges. |
| Cards | `surface/card` `#121A2A`, 1 px `border/subtle`, radius 16, `shadow/card`, padding 24. Feature cards are static information cards (no hover lift, pointer default). Role/path cards are interactive and lift 2 px on hover. |
| Hero panel | Per File 04, Section 2. |
| Spacing | 24 px between feature cards; 64 px between the two path cards; 32 px between section header and content. |
| Density | Airy on marketing sections; compact inside the demo (cards 12 px padding, 14–15 px text). |
| Visual hierarchy (first five seconds) | 1) H1 → 2) primary CTA → 3) hero example panel → 4) role cards → 5) demo. |

### 1.5 Section specifications

**Section 1 — Navigation bar**

- Left: full logo (`clarus-logo.svg`) at 32 px mark height; links: Home (`/`), How It Works (`#how-it-works`), Features (`#features`), For Clients (`#for-clients`), For Freelancers (`#for-freelancers`); right: **Log in** (ghost) and **Get Started** (primary).
- Desktop links show at ≥992 px. Below 992 px: logo + 44 px hamburger button (`bi-list`, `aria-label="Open menu"`, `aria-expanded`).
- Nav is sticky, height 72 px, background `rgba(8, 11, 20, 0.78)` with 12 px backdrop blur (the only blurred surface besides the app top bar). At scroll > 8 px: background becomes `rgba(8, 11, 20, 0.94)` and a 1 px `border/subtle` bottom border fades in. Height never changes.
- Active link: determined by scroll-spy for sections; `text/primary` + 2 px underline in `brand/500` + `aria-current="location"` where applicable.
- Mobile menu: right-side drawer, width `min(320px, 86vw)`, background `surface/sidebar`, links 48 px tall, then **Log in** (secondary, full width) and **Get Started** (primary, full width). Close button 44 px; Esc closes; backdrop click closes; focus trap; focus returns to the hamburger.
- Skip link (first focusable element): "Skip to main content".

**Section 2 — Hero**

- Eyebrow: "CLARITY BEFORE CREATIVITY" with a 24 px indigo line before it.
- H1: **"Turn Unclear Project Requests Into Clear Development Plans."** The words "Clear Development Plans" get the 3 px gradient underline draw (File 04). Max width 640 px.
- Supporting text: "CLARUS helps clients and developers identify missing requirements, clarify expectations and build better project briefs before development begins." 18 px, `text/secondary`, max 560 px.
- Primary CTA: **Analyse a Project** → `/accounts/signup/` (logged in → `/projects/new/`). Arrow-right icon. 48 px tall, padding 0 24px.
- Secondary CTA: **See How It Works** → scrolls to `#how-it-works`. Arrow-down icon. 48 px tall.
- Small line under CTAs: "Try the read-only sample below. No account needed to look." 13 px muted.
- Right: hero example panel (File 04, Section 2). The panel is labelled **EXAMPLE** in the chip and in the screen-reader description.
- Below the fold hint: none (no scroll arrow).

**Section 3 — Problem and solution**

- Eyebrow "THE PROBLEM" / H2 "Guessing costs more than asking."
- Left card "Before CLARUS" (`surface/card`, border subtle, heading icon `bi-exclamation-circle` in muted slate): rows with `bi-x` in `text/muted`: "Unclear client messages", "Missing details", "Hidden assumptions", "Costly misunderstandings". Text 16 px, `text/secondary`.
- Right card "After CLARUS" (`surface/card`, 1 px border, a 2 px top accent line in indigo to show the "after" side; heading icon `bi-check2-circle` in `brand/300`): rows with `bi-check2` in `brand/300`: "Structured requirements", "Clear questions", "Better project briefs", "Defined deliverables". Text 16 px, `text/primary`.
- Both cards have a small caption under the heading: left "What most projects start with." / right "What you get with CLARUS."
- Do not colour the left card red or the right card green. These are not statuses.

**Section 4 — How it works (`#how-it-works`)**

- Eyebrow "HOW IT WORKS"; H2 "From messy message to clear plan in four steps."; intro "No setup. Paste a request and follow the steps."
- Four steps in a horizontal timeline. Each step: 40 px number circle (`brand/soft` background, 1 px `brand-soft-border`, `brand/300` number), 24 px icon above or beside the title, H3 20 px, one-line description, small detail line 13 px muted.
- Step connector: 2 px line `border/strong` between circles; it draws left → right when the section enters (File 04). No moving dots.
- Steps:
  1. **Paste your project request** — "Paste the client message or describe your idea." Detail: "30–5,000 characters."
  2. **AI analyses the requirements** — "CLARUS finds requirements, vague words and missing details." Detail: "Only verified quotes become Confirmed."
  3. **Review missing and unclear information** — "See the evidence, contradictions and questions to ask." Detail: "Every finding has an icon and a status."
  4. **Generate a clear project brief** — "Edit, save, copy or export the brief as a PDF." Detail: "Open items stay marked To be confirmed."
- Under the timeline: ghost link "See the sample analysis ↓" → `#demo`.
- Tablet: 2 × 2 grid with the connector hidden. Mobile: vertical timeline with a left line between circles.

**Section 5 — Features (`#features`)**

- Eyebrow "FEATURES"; H2 "Everything you need before development begins."; intro "Six focused tools. No marketplace, no bidding, no payments."
- Six static cards, 3 × 2 desktop, 2 × 3 tablet, 1 column mobile. Each: 44 px icon tile (`brand/soft`, radius 12, `brand/300` icon), H3 20 px, 2 lines of 15 px `text/secondary`.
- Cards:
  1. `bi-stars` **AI Requirement Analysis** — "Pulls out features, deadlines, deliverables and limits from the message."
  2. `bi-search` **Ambiguity Detection** — "Finds vague words like 'modern' and 'ASAP' and explains why they need detail."
  3. `bi-ui-checks-grid` **Missing Information Detection** — "Checks the request against common needs for that project type."
  4. `bi-chat-left-text` **Clarification Questions** — "Turns unclear and missing items into short, prioritised questions you can copy."
  5. `bi-file-earmark-text` **Project Brief Generator** — "Builds a structured brief from confirmed facts, with open items marked TBC."
  6. `bi-list-check` **Deliverables Checklist** — "Splits the brief into work items and pending items that wait for answers."

**Section 6 — Separate user paths (`#for-clients`, `#for-freelancers`)**

- Eyebrow "FOR BOTH SIDES OF THE PROJECT"; H2 "Built for both sides of the project."
- Two large interactive cards (`surface/card`, radius 24, padding 32, subtle indigo radial tint at the top-left corner at ≤8% opacity). Each has an icon tile, overline, H3 (24 px), one line, 3 bullets with `bi-check2` in `brand/300`, and an outline CTA. Only one filled primary exists on the page section? No — both CTAs are **outline** buttons; the page's filled primary lives in the nav, hero and final CTA.
- **For Clients** (`id="for-clients"`): icon `bi-lightbulb`; overline "FOR CLIENTS"; H3 "Have a project idea? Turn it into clear requirements."; bullets: "Answer a few simple prompts", "See what is missing before you hire", "Share a clear brief with your developer"; CTA **Start as a Client** → `/accounts/signup/?goal=client` (the onboarding goal card is pre-selected after signup).
- **For Freelancers** (`id="for-freelancers"`): icon `bi-code-slash`; overline "FOR FREELANCERS"; H3 "Received an unclear client request? Understand it before development."; bullets: "Paste the message exactly as you got it", "Get questions that protect your scope", "Send a brief that both sides understand"; CTA **Start as a Freelancer** → `/accounts/signup/?goal=freelancer`.
- Hover: border → `border/strong` + 40% brand tint; card lifts 2 px; arrow moves 3 px right. Keyboard focus ring on the CTA.

**Section 7 — Interactive demo (`#demo`)**

- Eyebrow "TRY IT"; H2 "See an unclear request become clear."; intro "This is a read-only example. No account is needed to explore it."
- Demo frame: `surface/card`, radius 24, border, padding 24, `shadow/raised`. Top row: segmented sample tabs on the left (`E-commerce` selected, `Portfolio`, `Booking app`) + chip "Read-only sample" on the right.
- Left column (~40%): "CLIENT MESSAGE" label + request text in 15 px/1.65 on `surface/subtle`, radius 12, padding 16. Selected quote gets a `<mark>` highlight (background `#1E3A8A`, white text, 1 px underline). A small note under the message: "Missing items are not in this message. They are listed as gaps."
- Right column (~60%): filter tabs All (10) · Confirmed (2) · Unclear (2) · Missing (6), then a scrollable list (max-height ~360 px desktop, no visible scrollbar styling needed) of result cards. Each card: badge (icon + word), title, quote block (for Confirmed/Unclear), explanation/why line, and a ghost "View in request" button for items with a quote. Missing cards show "Not mentioned by client" with `bi-dash-circle` and no highlight action.
- Clicking a card or "View in request": highlights the quote in the sample message; if the item has no quote, the message panel shows a small inline note "This detail is not in the message." and no highlight. Filter tabs filter instantly (File 04). Missing filter shows 6 cards; the sample list scrolls within the frame. No pagination.
- Below the frame: line "Want to analyse your own request? Create an account to save results and generate a brief." + primary **Analyse a Project** → signup. (This is the only filled primary in this section.)
- **Demo sample data (static, from Q-04).** No API call; data is fixed in the page.

| Sample | Request (short) | Confirmed | Unclear | Missing |
|---|---|---|---|---|
| E-commerce (default) | "I need a modern e-commerce website for my clothing business. Add payment options and complete it ASAP." | 2 | 2 | 6 |
| Portfolio | "Build me a simple portfolio website for my photography. Make it modern and finish soon." | 2 | 2 | 5 |
| Booking app | "I need an app for booking tables at my restaurant. Customers can reserve and pay a small deposit. Launch in 6 weeks." | 3 | 2 | 6 |

**E-commerce sample items (shown in the demo):**

| Status | Item | Quote / evidence | Explanation |
|---|---|---|---|
| Confirmed | E-commerce website | "e-commerce website" | Clear project type. |
| Confirmed | Clothing business domain | "for my clothing business" | Clear business domain. |
| Unclear | Payment options | "Add payment options" | Client asks for payment options but names no methods. |
| Unclear | Complete ASAP | "complete it ASAP" | "ASAP" has no date, so the delivery time is unknown. |
| Missing | Product count | — | The number of products changes the catalog and admin work. |
| Missing | Shipping and delivery rules | — | The checkout flow needs to know how orders are delivered. |
| Missing | Admin panel | — | The client needs a way to manage products and orders. |
| Missing | Content ownership | — | Someone must add product photos and descriptions. |
| Missing | Customer accounts | — | Guest checkout and accounts need different work. |
| Missing | Exact delivery date | — | "ASAP" is not a measurable deadline. |

- Portfolio and Booking app tab content is written in the phase content matrix (see Section 1.7). Each tab shows a matching list built from the same 3-status shape; items are written by the team and do not need AI.
- **Error/fallback state:** if JavaScript fails, the E-commerce sample is shown as plain static HTML cards (no tabs). No error message needed.
- **Empty state:** not applicable (always at least the E-commerce sample).

**Section 8 — Final CTA**

- Panel: max width 1240, radius 24, `surface/card`, 1 px border, static spotlight, padding 64 desktop / 32 mobile, centered content.
- H2 `type/display` (36–56 px): "Start Your Project With Clarity."
- Subline 18 px secondary: "Turn your next request into a shared, clear plan — before work begins."
- Primary **Get Started** → `/accounts/signup/`; ghost/secondary **Try the sample** → `#demo`.
- Small line 13 px muted: "English text, 30–5,000 characters. Your request is only used to create your analysis."

**Section 9 — Footer**

- Background `surface/subtle` `#0D1220`; top border `border/subtle`; padding 56 px top, 32 px bottom.
- Column 1: full logo, "Clarity Before Creativity." (15 px, `text/primary`), one line "Requirement clarity for clients and developers." (14 px secondary).
- Column 2 "Platform": About CLARUS (`/help/#about-clarus`), Features (`/#features`), How It Works (`/#how-it-works`), Help Centre (`/help/`).
- Column 3 "Support & Legal": Contact (`/help/#contact`), Privacy Policy (`/help/#privacy`), Terms (`/help/#terms`).
- Bottom line after a divider: "© 2026 CLARUS. Clarity Before Creativity." on the left; on the right: "CLARUS helps you clarify requirements. It does not give legal advice. CLARUS is not a marketplace and does not handle payments or contracts." 13 px muted.
- Mobile: brand block then links in two columns; bottom line stacked.

### 1.6 Buttons and links (landing)

| Label | Style | Destination / action |
|---|---|---|
| Get Started | Primary (nav, final CTA) | `/accounts/signup/` (logged in: `/projects/new/`) |
| Analyse a Project | Primary (hero, demo CTA) | `/accounts/signup/` (logged in: `/projects/new/`) |
| See How It Works | Secondary (hero) | `#how-it-works` |
| Start as a Client | Secondary outline (role card) | `/accounts/signup/?goal=client` |
| Start as a Freelancer | Secondary outline (role card) | `/accounts/signup/?goal=freelancer` |
| Try the sample | Ghost/secondary (final CTA) | `#demo` |
| Log in | Ghost (nav) | `/accounts/login/` |
| Log in / Dashboard | Ghost (nav) | Login, or `/dashboard/` when logged in |
| Replay | Ghost icon+text (hero panel) | Replays hero story once |
| Section links | Nav links | `#how-it-works`, `#features`, `#for-clients`, `#for-freelancers` |
| Footer links | Text links | Help Centre anchors or landing anchors |

### 1.7 States and content matrix

| State | Behaviour |
|---|---|
| Default (guest) | All sections as specified; nav shows Log in + Get Started. |
| Logged in | Nav shows Dashboard + New Analysis; hero primary and demo CTA go to `/projects/new/`; final CTA "Get Started" → `/projects/new/`. |
| Demo sample switch | 200 ms crossfade; scroll position of the demo list resets to top; highlight clears. |
| Hero prefers-reduced-motion | Final hero frame immediately; no replay button. |
| JavaScript disabled | Hero shows final frame; demo shows E-commerce static cards; mobile menu falls back to visible links or a simple anchor list; content is readable. |
| Font fails to load | System fallback stack; layout stays stable. |
| Error state | Not applicable (static page). If a required asset fails, the page still works without it. |

**Portfolio sample content (for the demo tab):** request: "Build me a simple portfolio website for my photography. Make it modern and finish soon."
- Confirmed (2): Portfolio website ("portfolio website"); Photography domain ("for my photography").
- Unclear (2): "simple" ("simple" — layout and page count unknown); "finish soon" ("finish soon" — no date).
- Missing (5): Number of pages/galleries; Image content owner; Contact form details; Domain & hosting; Exact launch date.

**Booking app sample content (for the demo tab):** request: "I need an app for booking tables at my restaurant. Customers can reserve and pay a small deposit. Launch in 6 weeks."
- Confirmed (3): Restaurant table booking app ("app for booking tables at my restaurant"); Customer deposit payment ("pay a small deposit"); Launch in 6 weeks ("Launch in 6 weeks").
- Unclear (2): "small deposit" ("a small deposit" — amount unknown); Payment method ("pay" — provider and flow unknown).
- Missing (6): Number of tables and booking rules; Cancellation and refund policy; Opening hours/time slots; Admin view for bookings; Customer notifications; Hosting and app store owner.

### 1.8 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Nav | Full links + Log in + Get Started | Full links at ≥992; hamburger below 992 | Logo + hamburger; right drawer |
| Hero | 2 columns 54/46; H1 64 px; full animation | 2 columns from 992; 768–991: text on top, panel below at 480 px tall; H1 48–52 px; simplified animation | 1 column; H1 40 px; CTAs full width; panel 360 px tall; 3-state fade; static Clu |
| Problem/solution | 2 columns | 2 columns | Stacked; cards padding 20 |
| How it works | 4 columns + connector | 2 × 2 grid, no connector | Vertical timeline |
| Features | 3 columns | 2 columns | 1 column |
| User paths | 2 columns | 2 columns (tighter padding) | Stacked; buttons full width |
| Demo | 40/60 columns; tabs top row | 40/60 from 992; 768–991 stacked | Stacked; sample tabs and filter tabs scroll horizontally (no page scroll); result list max-height removed |
| Final CTA | Padding 64; H2 56 px | Padding 48; H2 44 px | Padding 28; H2 36 px; buttons full width |
| Footer | 3 columns | 3 columns | Brand + 2 link columns (stacked bottom line) |

No horizontal overflow at 320–1440 px. Long demo quotes wrap; no truncated quote text.

### 1.9 Accessibility

- One `<h1>` (hero). Section headings are `<h2>`; card titles `<h3>`.
- Nav: `<nav aria-label="Main">`; mobile drawer traps focus, closes on Esc, returns focus to the hamburger; hamburger has `aria-expanded` and `aria-controls`.
- Decorative icons `aria-hidden="true"`; icon-only buttons have `aria-label` + tooltip.
- Hero example panel has a text description for screen readers; the animation is decorative; the final state is readable without motion.
- Demo tabs use real buttons with `aria-selected` / `aria-pressed` and keyboard arrow support; filter result count announced in a polite live region. Highlighted quote uses `<mark>`.
- Status colours always paired with icon + word. Focus ring visible on every link, button, tab, card CTA. Touch targets ≥ 44 × 44 px. Smooth scroll is disabled under reduced motion.
- Heading order: h1 → h2 → h3; no skipped levels. Landmarks: header, nav, main, section (`aria-labelledby`), footer.

---

## 2. Login — `/accounts/login/`

### 2.1 Purpose

Returning users sign in quickly and safely.

| Question | Answer |
|---|---|
| Where am I? | The CLARUS login page. |
| What can I do here? | Enter email and password to open my workspace. |
| What should I do next? | **Log In** (or **Create an account** if new). |

**Access:** public. Logged-in users are redirected to `/dashboard/`. Supports a safe `next` parameter (internal paths only) so a user who tried to open a protected page returns there after login (FR-04).

### 2.2 Desktop wireframe

```
┌─ minimal page bar ──────────────────────────────────────────────────────────────────┐
│ [◈ CLARUS]                                                             < Back to home > │
│                                                                                      │
│  (static hero spotlight at top centre; no photos, no mascot)                         │
│                                                                                      │
│                          ┌──────────────────────────────────┐                        │
│                          │ Welcome back                     │                        │
│                          │ Log in to continue with your     │                        │
│                          │ projects.                        │                        │
│                          │                                  │                        │
│                          │ Email                            │                        │
│                          │ [ you@example.com              ] │                        │
│                          │                                  │                        │
│                          │ Password                  [👁]   │                        │
│                          │ [ ••••••••••••••••             ] │                        │
│                          │                                  │                        │
│                          │ [✓] Remember me      Forgot password? │                   │
│                          │                                  │                        │
│                          │ [            Log In            ] │                        │
│                          │                                  │                        │
│                          │ ────────── New to CLARUS? ────── │                        │
│                          │ (      Create an account       ) │                        │
│                          └──────────────────────────────────┘                        │
│                                                                                      │
│                          By logging in you agree to the Terms and Privacy summary.   │
└──────────────────────────────────────────────────────────────────────────────────────┘
```

### 2.3 Mobile wireframe (390 px)

```
┌──────────────────────────────┐
│ [◈ CLARUS]     < Back to home > │
│                              │
│ ┌──────────────────────────┐ │
│ │ Welcome back             │ │
│ │ Log in to continue...    │ │
│ │ Email                    │ │
│ │ [ you@example.com      ] │ │ 48 px
│ │ Password           [👁]  │ │
│ │ [ ••••••••••••••••     ] │ │ 48 px
│ │ [✓] Remember me          │ │
│ │ Forgot password?         │ │
│ │ [        Log In        ] │ │ full width 48 px
│ │ ── New to CLARUS? ──     │ │
│ │ (   Create an account  ) │ │ full width 44 px
│ └──────────────────────────┘ │
│ Terms and Privacy summary    │
└──────────────────────────────┘
```

### 2.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Background | `surface/base` + static hero spotlight at top centre; no dot grid (calm focus). |
| Page bar | 72 px high, transparent; logo left; "Back to home" ghost link right (44 px). No full nav. |
| Card | max 440 px; centered; `surface/card`; 1 px `border/subtle`; radius 24; padding 32; `shadow/pop`? Use `shadow/raised` to stay calm. |
| Card title | H1 "Welcome back" (`type/h1` 30 px desktop, 28 px mobile); subline 15 px `text/secondary`. |
| Fields | Email: label "Email", `type="email"`, `autocomplete="email"`, `inputmode="email"`, placeholder "you@example.com". Password: label "Password", `autocomplete="current-password"`, show/hide icon button 44 px with `bi-eye` / `bi-eye-slash`, `aria-label="Show password"` / "Hide password", `aria-pressed`. Inputs 48 px tall, 16 px text on mobile (prevents iOS zoom), radius 12, `surface/subtle`, border `border/input` `#64748B`. |
| Remember me | Native checkbox + label; 44 px tall click row; helper tooltip/label not needed. |
| Forgot password | Link `brand/400` 14 px, 44 px target. MVP: links to `/help/#password-help` (see assumption A-03 in File 00). |
| Primary | **Log In**, full width, 48 px, `brand/600` fill. Loading: spinner + "Logging in…", width fixed. |
| Divider | "New to CLARUS?" with 1 px lines. |
| Secondary | **Create an account**, full width, 44 px, outline. |
| Footer line | 13 px muted, links to `/help/#terms` and `/help/#privacy` (open in new tab so the form is not lost). |

### 2.5 States

| State | Display |
|---|---|
| Default | Empty fields; placeholders visible; no errors. |
| Focus | Input border `brand/500` + focus ring. |
| Inline validation (on blur / submit) | Empty email: "Enter your email." under the field, red icon + `#FCA5A5` text, `aria-invalid="true"`, `aria-describedby`. Bad email format: "Enter a valid email address, like name@example.com." Empty password: "Enter your password." |
| Wrong credentials | Form-level inline alert above the fields: `bi-exclamation-circle` + "Email or password is incorrect. Check both and try again." Do not say which field is wrong. Email value is kept; password field stays (browser-controlled). Focus moves to the email field. |
| Throttled (429) | Inline alert: "Too many attempts. Please wait a minute and try again." |
| Loading | Button spinner + "Logging in…"; fields disabled; width steady. |
| Success | Redirect to `next` (safe, internal only) or `/dashboard/`. |
| Server error | Inline alert: "We could not log you in right now. Try again in a moment." No technical text. |
| Offline | Top banner "You are offline. Check your internet connection." + button disabled until online. |

### 2.6 Interactions and motion

- Validate on blur and on submit; never on every keystroke (except clearing an existing error when the user edits).
- Show/hide password toggles input type; focus stays on the toggle; label swaps.
- Enter submits the form.
- Error alerts fade in 150 ms; no shake.
- Caps Lock hint: if Caps Lock is on while the password field is focused, show a small inline note "Caps Lock is on." (optional, good usability).
- After login, the dashboard loads fresh; no transition animation.

### 2.7 Responsive behaviour

| Element | Desktop ≥992 | Tablet 768–991 | Mobile <768 |
|---|---|---|---|
| Card | Centered 440 px | Centered 440 px | Full width minus 32 px; padding 24; radius 20 |
| Page bar | Logo left, link right | Same | Same; link text "Home" to save space |
| Heading | 30 px | 30 px | 28 px |
| Buttons | 48 px / 44 px auto width? Keep full width in card | Same | Full width |
| Errors | Inline under fields; alert above fields | Same | Same |

### 2.8 Accessibility

- Form has a real `<form>`; each input has a visible `<label>`; errors linked by `aria-describedby`; invalid fields `aria-invalid="true"`.
- Error summary alert has `role="alert"`; focus moves to the first invalid field (or alert for wrong credentials).
- Show/hide button is `type="button"`, 44 × 44 px, with accessible name change.
- Password managers are supported by correct `autocomplete` values.
- Autofocus on the email field on desktop only? Avoid on mobile (it opens the keyboard and hides content). Set autofocus only on `min-width: 992px`, or none. Rule: no autofocus on mobile.

---

## 3. Signup — `/accounts/signup/`

### 3.1 Purpose

Create an account in a short, friendly form. This is **Step 1 of 2**; Step 2 is Onboarding (goal/role selection). This keeps D-09 ("role chosen at signup") true while following the Phase 2 onboarding design.

| Question | Answer |
|---|---|
| Where am I? | Step 1 of the signup flow. |
| What can I do here? | Create my CLARUS account. |
| What should I do next? | **Create Account**, then choose a goal in Step 2. |

**Access:** public. Logged-in users are redirected to Dashboard.

### 3.2 Desktop wireframe

```
┌─ minimal page bar ──────────────────────────────────────────────────────────────────┐
│ [◈ CLARUS]                                                             < Back to home > │
│                                                                                      │
│                       ┌──────────────────────────────────────┐                       │
│                       │ ●━━━━━━○   Step 1 of 2 · Account      │                       │
│                       │ Create your account                   │                       │
│                       │ Start turning unclear requests into   │                       │
│                       │ clear plans.                          │                       │
│                       │                                       │                       │
│                       │ Full name                             │                       │
│                       │ [ Your name                         ] │                       │
│                       │ Email                                 │                       │
│                       │ [ you@example.com                   ] │                       │
│                       │ Password                              │                       │
│                       │ [ ••••••••••••••••           [👁]   ] │                       │
│                       │ At least 8 characters, with a letter  │                       │
│                       │ and a number.                         │                       │
│                       │ [▓▓▓▓░░░░]  Good — add a symbol       │                       │
│                       │ Confirm password                      │                       │
│                       │ [ ••••••••••••••••           [👁]   ] │                       │
│                       │ [ ] I agree to the Terms of Use       │                       │
│                       │     and Privacy Policy.               │                       │
│                       │ [          Create Account           ] │                       │
│                       │ Already have an account? Log in       │                       │
│                       └──────────────────────────────────────┘                       │
└──────────────────────────────────────────────────────────────────────────────────────┘
```

### 3.3 Mobile wireframe (390 px)

```
┌──────────────────────────────┐
│ [◈ CLARUS]        < Home >   │
│ ┌──────────────────────────┐ │
│ │ ●━━━○  Step 1 of 2       │ │
│ │ Create your account      │ │
│ │ Full name                │ │
│ │ [                      ] │ │
│ │ Email                    │ │
│ │ [                      ] │ │
│ │ Password          [👁]   │ │
│ │ [                      ] │ │
│ │ helper + strength bar    │ │
│ │ Confirm password  [👁]   │ │
│ │ [                      ] │ │
│ │ [ ] I agree to Terms     │ │
│ │ [   Create Account     ] │ │ full width
│ │ Already have an account? │ │
│ │ Log in                   │ │
│ └──────────────────────────┘ │
└──────────────────────────────┘
```

### 3.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Card | max 480 px, centered; `surface/card`; radius 24; border; padding 32 desktop / 24 mobile; `shadow/raised`. |
| Step indicator | Two segments, 32 px wide, 4 px tall, radius pill: segment 1 indigo (active), segment 2 `#33455F` (upcoming). Label "Step 1 of 2 · Account" 13 px secondary. Placed at the top of the card. |
| Heading | H1 "Create your account" (30 px); subline "Start turning unclear requests into clear plans." |
| Fields | Full name (label "Full name", `autocomplete="name"`, placeholder "Your name"); Email (`autocomplete="email"`, `inputmode="email"`); Password (helper text above/below: "At least 8 characters, with a letter and a number."; show/hide 44 px button); Confirm password (same show/hide pattern). 48 px tall, 16 px text on mobile. |
| Password strength | 4 segments (8 px tall, radius pill) + **text label** so it is not colour-only: 1 "Weak" (#F87171), 2 "Fair" (#FBBF24), 3 "Good" (#818CF8), 4 "Strong" (#4ADE80). Shown only while typing; hidden when empty. Hint: "Use 12+ characters and a symbol for a stronger password." Strength is guidance; the rule is still ≥8 chars with a letter and a number. |
| Terms checkbox | Native checkbox + label 14 px: "I agree to the Terms of Use and Privacy Policy." Links open `/help/#terms` and `/help/#privacy` in a new tab (`target="_blank" rel="noopener"`), underlined, brand/400. Required. Row min-height 44 px. |
| Primary | **Create Account**, full width, 48 px. Loading: spinner + "Creating account…". |
| Secondary link | "Already have an account? Log in" → `/accounts/login/` (centered, 15 px, brand/400 link). |
| Role selection | Not on this screen. It is Step 2 (Onboarding) right after account creation. The `?goal=client|freelancer` query from the landing page pre-selects the matching card in Step 2. |

### 3.5 States

| State | Display |
|---|---|
| Default | Empty fields; helper text visible; strength hidden; Create Account enabled (validation on submit/blur). |
| Field errors | Name empty: "Enter your name." Email empty/invalid: same messages as Login. Email exists: "Email is already registered. Try logging in." (with link). Password weak: "Password needs at least 8 characters, including a letter and a number." Confirm mismatch: "Passwords do not match." Terms unchecked: "Tick the box to agree to the Terms and Privacy Policy." |
| Error placement | Directly under the field, 13–14 px `#FCA5A5` with `bi-exclamation-circle`; `aria-invalid`; icon + text. Alert summary at the top of the card for submit errors ("Check the highlighted fields."). |
| Values kept | Name and email stay after any error. Passwords stay in the fields (never echoed into the page source). Do not clear the form. |
| Loading | Button spinner + "Creating account…"; fields disabled. |
| Success | Account created → redirect to `/onboarding/` (Step 2). |
| Server error | Inline alert at top: "We could not create your account right now. Try again in a moment." No technical text. |

### 3.6 Interactions and motion

- Validate on blur; re-validate the field as the user edits after an error.
- Strength meter updates on each password keystroke (segments fill 150 ms; text label swaps).
- Show/hide toggles apply to each password field separately.
- Enter submits from any field (except when focus is in the terms link).
- Terms links open in a new tab so the form keeps its values.
- No mascot, no illustration, no confetti here. Focus on the form.

### 3.7 Responsive behaviour

| Element | Desktop ≥992 | Tablet 768–991 | Mobile <768 |
|---|---|---|---|
| Card | Centered 480 px | Centered 480 px | Full width minus 32 px; padding 24; radius 20 |
| Fields | Full width, 48 px | Same | Same; 16 px text |
| Strength | Inline under password | Same | Same |
| Page bar | Logo + Back to home | Same | Logo + Home |

### 3.8 Accessibility

- Labels visible above every field; never placeholder-only.
- Helper text and errors linked with `aria-describedby`; `aria-invalid` on error; error alert `role="alert"`.
- Strength meter has `role="meter"`? Simpler: text label in a polite live region ("Password strength: Good") and visual segments `aria-hidden="true"`; the text carries the meaning.
- Terms checkbox has a clear label; links inside the label are reachable by keyboard (consider separate sentence below the checkbox: checkbox "I agree to the Terms of Use and Privacy Policy." with links inside a `<label>` is keyboard-accessible; test the Tab order).
- Autofocus: none on mobile; optional on full name for desktop.
- Error summary at top of the card is focusable (`tabindex="-1"`).

---

## 4. Onboarding — `/onboarding/`

### 4.1 Purpose

Step 2 of signup. Ask one simple question: what do you want to do first? This sets the role and the labels in the workspace (D-08, D-09). It also explains what happens next.

| Question | Answer |
|---|---|
| Where am I? | The last step of signup, before my workspace opens. |
| What can I do here? | Choose my goal: understand a client's request, or define my own project requirements. |
| What should I do next? | **Continue** → Dashboard. |

**Access:** logged in; normally reached right after signup (session flag `onboarding_pending`). If a logged-in user opens `/onboarding/` directly, they can still pick a goal; it updates their role (same effect as changing the role in Profile). No new database field is needed.

**Role mapping:** "Understand a client's request" → `role = freelancer` (freelancer-style labels). "Define my own project requirements" → `role = client` (client-style labels). Small team and agency roles stay available in Profile → Role.

### 4.2 Desktop wireframe

```
┌─ minimal page bar ──────────────────────────────────────────────────────────────────┐
│ [◈ CLARUS]                                                   < Log out >              │
│                                                                                      │
│                 ┌─────────────────────────────────────────────────────────┐          │
│                 │ ●━━●   Step 2 of 2 · Your goal                          │          │
│                 │                                              ╭────────╮ │          │
│                 │ What do you want to do first?                │  Clu   │ │          │
│                 │ Choose one. CLARUS sets up your workspace    ╰────────╯ │          │
│                 │ to match. You can change it later in Settings.            │          │
│                 │                                                         │          │
│                 │ ┌───────────────────────┐  ┌───────────────────────┐   │          │
│                 │ │ [icon]           (✓)  │  │ [icon]                │   │          │
│                 │ │ Understand a client's │  │ Define my own project │   │          │
│                 │ │ request               │  │ requirements          │   │          │
│                 │ │ I received a message  │  │ I have an idea and    │   │          │
│                 │ │ and need to know ...  │  │ want to turn it ...   │   │          │
│                 │ │ Best for freelancers  │  │ Best for clients      │   │          │
│                 │ └───────────────────────┘  └───────────────────────┘   │          │
│                 │                                                         │          │
│                 │ What happens next                                       │          │
│                 │ ① Your dashboard opens with your role labels.           │          │
│                 │ ② Paste a request or describe your idea.                │          │
│                 │ ③ Review results, ask questions and build your brief.   │          │
│                 │                                                         │          │
│                 │ [ Continue → ]        Choose one option to continue.    │          │
│                 └─────────────────────────────────────────────────────────┘          │
└──────────────────────────────────────────────────────────────────────────────────────┘
```

### 4.3 Mobile wireframe (390 px)

```
┌──────────────────────────────┐
│ [◈ CLARUS]         < Log out > │
│ ┌──────────────────────────┐ │
│ │ ●━━●  Step 2 of 2 · Goal │ │
│ │            (( Clu ))     │ │ 96 px, static on touch
│ │ What do you want to do   │ │
│ │ first?                   │ │
│ │ Choose one. CLARUS sets  │ │
│ │ up your workspace...     │ │
│ │ ┌──────────────────────┐ │ │
│ │ │ [icon]        (✓)    │ │ │ card A
│ │ │ Understand a client's│ │ │
│ │ │ request              │ │ │
│ │ │ description ...      │ │ │
│ │ │ Best for freelancers │ │ │
│ │ └──────────────────────┘ │ │
│ │ ┌──────────────────────┐ │ │
│ │ │ [icon]               │ │ │ card B
│ │ │ Define my own project│ │ │
│ │ │ requirements         │ │ │
│ │ │ description ...      │ │ │
│ │ │ Best for clients     │ │ │
│ │ └──────────────────────┘ │ │
│ │ What happens next        │ │
│ │ ① ... ② ... ③ ...       │ │
│ │ [     Continue →     ]   │ │ full width 48 px
│ │ Choose one option...     │ │
│ └──────────────────────────┘ │
└──────────────────────────────┘
```

### 4.4 High-fidelity direction

| Aspect | Specification |
|---|---|
| Layout | Page background `surface/base` + static hero spotlight. Centered container max 760 px; card-less layout on desktop (content sits on the page, not in a heavy card) with 48 px top padding; on mobile it uses 16 px gutters. |
| Top bar | 72 px, transparent: logo left, Log out ghost link right. |
| Progress | Two segments (both indigo to show Step 2 of 2), 4 px tall, label "Step 2 of 2 · Your goal". |
| Header row | Left: H1 "What do you want to do first?" (30–36 px). Right: Clu 140 px (desktop), 96 px (mobile), neutral. Subline below H1: "Choose one. CLARUS sets up your workspace to match. You can change it later in Settings." 16 px secondary, max 520 px. |
| Goal cards | Two equal cards, side by side ≥768 px, stacked below. `surface/card`, radius 16, padding 24, 1 px border. Whole card is a `<label>` with a visually hidden radio input. Card A icon `bi-inboxes` in a 44 px `brand/soft` tile; Card B icon `bi-lightbulb`. Title H3 20 px (Manrope 600). Description 15 px secondary, 2 lines. Footer line 13 px muted: "Best for freelancers, teams and agencies." / "Best for clients with a project idea." |
| Selected card | Border `brand/500` (use inset 1 px ring so size does not jump), background `brand/soft` at 45% opacity, a 22 px indigo circle with white check in the top-right, title stays `text/primary`. `aria-checked` on the radio. |
| Unselected hover | Border `border/strong`; background `surface/elevated`; no lift. |
| What happens next | A plain block below the cards with a 1 px top divider: label "WHAT HAPPENS NEXT" (overline), 3 rows with 24 px numbered circles and 15 px text: "Your dashboard opens with your role labels.", "Paste a request or describe your idea.", "Review results, ask questions and build your brief." |
| Actions | **Continue** primary (48 px, auto width desktop, full width mobile) + helper text to its right (desktop) / below (mobile): "Choose one option to continue." while disabled. Disabled button: opacity 0.5, arrow icon muted. No Skip link. |
| Clu reaction | Happy for 500 ms when a card is selected, then neutral. No celebration on Continue (the dashboard is the reward). |

### 4.5 States

| State | Display |
|---|---|
| Default | No card selected; Continue disabled with helper text; Clu neutral, looks at the pointer. |
| Hover / focus card | Border highlight; focus ring on the card (since the radio is visually hidden, style `:focus-visible` on the card container). |
| Selected | Blue border + tint + check; Continue enabled (primary); Clu happy (500 ms). Changing selection moves the check with a 150 ms fade; no layout shift. |
| Saving | Continue spinner + "Setting up your workspace…"; cards disabled. |
| Save error | Inline alert above the actions: "We could not save your choice. Try again." Selection is kept; Continue re-enabled. |
| Session missing / not logged in | Redirect to Login with `next=/onboarding/`. |
| Reduced motion | Card state changes instantly; Clu static happy icon frame (no 500 ms reaction); no page reveal. |

### 4.6 Interactions and motion

- Arrow keys move between the two cards (native radio group); Space/Enter selects; clicking anywhere on a card selects it.
- On selection: border/tint 150 ms; check pops in 150 ms (scale 0.8 → 1); Clu happy 500 ms.
- On Continue: button loading state; POST role; success → `/dashboard/?welcome=1` (dashboard shows the dismissible Getting Started card). No transition screen.
- No page load animation except a 120 ms content fade (optional).

### 4.7 Responsive behaviour

| Element | Desktop ≥1200 | Tablet 768–1199 | Mobile <768 |
|---|---|---|---|
| Container | 760 px centered, 48 px top padding | 720 px, 32 px padding | Full width − 32 px, 24 px top padding |
| Header | H1 left, Clu right | Same, Clu 120 px | Stacked: Clu centered 96 px above H1 |
| Cards | 2 columns, 16 px gap | 2 columns | 1 column; cards padding 20 |
| Next steps | 3 rows inline on desktop? Stacked 3 rows | Stacked 3 rows | Stacked |
| Actions | Continue auto width, helper beside it | Same | Continue full width; helper below |

### 4.8 Accessibility

- Radio group: `<fieldset>` + `<legend>` = the question "What do you want to do first?" (visually styled heading). Each card is a `<label>` wrapping a real radio input (visually hidden but focusable). Arrow keys work natively.
- The check icon is decorative; selection is announced by the radio's checked state.
- Continue is a real submit button; disabled state uses `disabled` + helper text (not a tooltip only).
- Clu is `aria-hidden="true"`.
- Text contrast: description `text/secondary` on card = 6.79:1; helper 13 px muted on base = 5.64:1.
- Error alert `role="alert"`.

Next: **File 06 — Wireframes: Dashboard, New Analysis, Loading and Results**.
