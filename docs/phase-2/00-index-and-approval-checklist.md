# CLARUS — Phase 2: UI/UX Design, Visual Identity & Interactive Experience — Index and Approval Checklist

**Project:** CLARUS
**Tagline:** Clarity Before Creativity.
**Phase:** 2 — Complete UI/UX Design, Visual Identity & Interactive Experience
**Status:** Draft for team review. Design only. No application code, no Django models, no APIs, no packages installed, no database changes. Phase 3 has not started.
**Date:** 25 December 2026.

---

## 1. How to read this folder

| # | File | What it covers | Deliverables (Section 14 of the brief) |
|---|---|---|---|
| 00 | `00-index-and-approval-checklist.md` | Index, Phase 1 → Phase 2 conflicts, decisions, assumptions, final review, approval checklist | Index + review |
| 01 | `01-visual-identity-and-logo.md` | Brand core, logo, voice, iconography, applications | 1. Complete visual identity |
| 02 | `02-design-tokens-and-foundations.md` | Colour palette (verified contrast), typography, spacing, tokens | 2. Colour palette · 3. Typography system · 4. Design tokens |
| 03 | `03-mascot-design-and-animation.md` | Original mascot "Clu": anatomy, expressions, eye tracking, blink, reactions, accessibility | 15. Mascot design · 16. Mascot animation specification |
| 04 | `04-hero-and-motion-design.md` | Hero storyboard, scroll reveal, loading, results reveal, success, complete motion table | 17. Hero animation specification · 18. Complete motion design document |
| 05 | `05-wireframes-landing-and-auth.md` | Landing, Login, Signup, Onboarding: wireframes + high-fidelity + responsive + states | 5. Landing wireframe · 7. Page wireframes · 8–11. Hi-fi, desktop, tablet, mobile |
| 06 | `06-wireframes-dashboard-and-analysis.md` | App shell, Dashboard, New Analysis, Analysis Loading, Analysis Results | 6. Dashboard wireframe · 7. Page wireframes · 8–11 |
| 07 | `07-wireframes-clarification-and-deliverables.md` | Clarification Questions, Project Brief Editor, Deliverables Checklist | 7. Page wireframes · 8–11 |
| 08 | `08-wireframes-projects-help-settings.md` | My Projects, My Briefs, Project Details, Help Centre, Profile & Settings, error/offline pages | 7. Page wireframes · 8–11 |
| 09 | `09-navigation-and-interaction-flows.md` | Site map, flows A–E, stepper rules, button label dictionary, keyboard map, URL map | 12. Complete navigation flow · 14. Interaction specifications |
| 10 | `10-component-library.md` | 35+ components with purpose, appearance, states, interactions, animation, responsive, Bootstrap mapping; Figma component sets | 13. Component library · 14. Interaction specifications |
| 11 | `11-responsive-and-accessibility-guidelines.md` | Page layout matrix, touch rules, reduced motion, WCAG 2.1 AA checklist, ARIA table, performance budgets, browser support | 19. Responsive design guidelines |
| 12 | `12-figma-organisation-and-handoff.md` | Figma pages, frame inventory, variables, text styles, prototype plan, build sessions, handoff checklist | 20. Figma organisation and page structure |
| — | `assets/clarus-mark.svg` | Original CLARUS mark (Clarity Frame) | Visual identity asset |
| — | `assets/clarus-logo.svg` | Mark + CLARUS wordmark | Visual identity asset |
| — | `assets/clu-mascot.svg` | Original mascot "Clu" front view with animatable IDs | Mascot asset |
| — | `assets/clu-expressions.svg` | Neutral, curious, thinking, happy expression sheet | Mascot asset |
| — | `assets/design-tokens.json` | Machine-readable design tokens (design handoff, not app code) | Design tokens asset |

**Scope notes:**

- No application code, no CSS/JS files, no Django models, no templates, no API work.
- SVG and JSON files are **design assets** for handoff.
- No Figma file exists yet (no Figma tool was connected to this session). File 12 is the ready-to-build Figma plan; Files 05–08 contain layout wireframes and exact high-fidelity specifications.
- AI image generation was busy, so no raster concept art was produced. The original SVG artwork in `assets/` is the design source of truth.

---

## 2. Phase 1 → Phase 2 conflict register and decisions

Rule 14 of the Phase 2 brief: "Identify any conflicts between the Phase 1 plan and proposed designs before changing the scope." Each row below is a decision for the team to approve. Defaults apply if nobody objects.

| ID | Topic | Phase 1 plan | Phase 2 brief / design need | Resolution (proposed) | Type |
|---|---|---|---|---|---|
| **P2-D01** | Tagline | "Clarity." (Q-05) | "Clarity Before Creativity." | Use **Clarity Before Creativity.** as the primary tagline. Keep "Clarity." as a small micro-tagline under the logo and in footers. | RECOMMENDATION |
| **P2-D02** | Colour tokens | Base `#0B1120`, primary `#2563EB` | Base `#080B14` family, indigo `#6366F1`, violet `#8B5CF6`, cyan `#38BDF8` | Adopt the Phase 2 palette. Primary button fill is **`#4F46E5`** because white on `#6366F1` is 4.47:1 (fails 4.5:1). `#6366F1` is for accents/icons/borders only. Status base colours `#22C55E` / `#F59E0B` / `#EF4444` are kept; badge text uses lighter tints for contrast. | RECOMMENDATION |
| **P2-D03** | Onboarding and role | Role chosen at signup (D-09); 4 role cards | Separate onboarding page asks: understand a client's request / define my own project requirements | Onboarding is **Step 2 of the signup flow** (after account creation). It asks the goal in two cards: "Understand a client's request" → role `freelancer`; "Define my own project requirements" → role `client`. Team and Agency roles stay in the data model and can be chosen in Profile → Role. D-09 stays true (role chosen during signup). | RECOMMENDATION |
| **P2-D04** | Page set | 15 MVP pages incl. Project Details, Saved Briefs, separate Profile and Settings | 14 page list; no Project Details or Saved Briefs; one Profile and Settings page | Keep **Project Details** as the project hub. **My Briefs** is a saved view of My Projects (`/projects/?view=briefs`) — no new page. **Profile & Settings** is one template with two tabs; `/profile/` and `/settings/` both render it with the matching tab active; the sidebar keeps both items. | RECOMMENDATION |
| **P2-D05** | Landing navigation and copy | Nav: How it works, Sample, Help, Log in, Get Started; hero headline "Stop guessing what your client means." | Nav: Home, How It Works, Features, For Clients, For Freelancers, Login, Get Started; Phase 2 hero and section copy; interactive demo | Follow the Phase 2 brief: nav links as listed; Help Centre is in the footer (and mobile menu); "Sample" is replaced by the on-page `#demo` section. Use the Phase 2 hero headline and supporting text. The demo is **static, read-only sample data** (D-10 / Q-02) — no API call and no guest analysis. | RECOMMENDATION |
| **P2-D06** | Footer links | Footer: How it works, Help, Log in | Footer: About, Features, How It Works, Help Centre, Contact, Privacy Policy, Terms | Footer keeps all requested labels. About, Contact, Privacy Policy and Terms point to sections inside the Help Centre (`#about-clarus`, `#contact`, `#privacy`, `#terms`) — no extra pages. Formal legal pages are flagged as required before a public launch. | RECOMMENDATION |
| **P2-D07** | Motion conflict | Phase 1: "no looping decorative background animation", "no page transitions" | Phase 2: floating cards, hero animation, page transitions | Allow a **one-pass** hero story (6.4 s, replayable, labelled Example) and very gentle floating on the three hero tabs + mascot, paused off-screen, off on touch/reduced motion. No other decorative loops. Navigation is instant; an optional 120 ms content fade-in after paint is allowed, never a delay. | RECOMMENDATION |
| **P2-D08** | Loading stages | D-13: analysis runs synchronously with a loading screen; optional status endpoint in File 09 | Show the actual analysis stages; no fake percentages or early completion | Design supports two honest modes. **Mode A (preferred):** backend writes a real `stage` as it passes pipeline stages; the loading page polls `/analyses/<id>/status/` (~800 ms) and ticks stages only when confirmed; still one synchronous request, no task queue. **Mode B (fallback):** one indeterminate bar + static "What CLARUS is checking" list + "Analysing your request…"; no stage ticks. Pick before Phase 13 (see Q-08). | ASSUMPTION + recommendation |
| **P2-D09** | Mascot | Not planned in detail | Original interactive mascot with cursor-following eyes | Create **Clu**, an original floating robot head (not based on GitHub's mascot). Decorative only (`aria-hidden`), never blocks content, not shown on Login, Signup, Results cards or the Brief editor, no tracking on touch, static under reduced motion. | RECOMMENDATION |
| **P2-D10** | Icons, fonts, theme | Bootstrap Icons; Inter + Manrope; dark only | Same direction plus theme preferences only if a light theme is approved later | Bootstrap Icons only (no emoji as icons). Inter + Manrope via Google Fonts with system fallback. Dark theme only; light theme is shown in Settings as "Not available yet" (disabled). | RECOMMENDATION |
| **P2-D11** | My Projects search and filter | F-23 is P1 | Page 12 must provide search and filtering | Design the search and status filters fully. They can be implemented **client-side in the MVP** (filter already-rendered rows; no backend change). Server-side query params (`?q=&status=`) remain P1. | RECOMMENDATION |
| **P2-D12** | Checklist description and priority | `ChecklistItem` has title, group, source, is_done (no description/priority) | Page 11 must show task, description, status, priority, checkbox | Keep the Phase 1 schema. **Description** is derived from the source (e.g., "Confirmed in your request: '…'"). **Priority** is a derived presentation label: High for confirmed date items, Medium for confirmed deliverables/features, "—" for pending items. No DB change in the MVP. | RECOMMENDATION |
| **P2-D13** | Question "Mark as resolved" | Statuses: open / asked / dismissed / answered | Page 9 must include "Mark as resolved" | UI label **Mark resolved** maps to `asked` when there is no answer text and `answered` when answer text exists. **Dismiss** maps to `dismissed`; **Reopen** maps to `open`. No schema change. | RECOMMENDATION |
| **P2-D14** | Dashboard stat cards | Phase 1: "clicking a summary card scrolls/filters" | Dashboard counts must be shown | Stat cards are display-only in the MVP (no links to filtered views that do not exist). Recent project rows, Quick actions and the page primary handle navigation. Filtered stat destinations can be added in P1. | RECOMMENDATION |
| **P2-D15** | "Try a Sample" for logged-in users | D-10: guest sample demo; saving needs an account; Q-02 default: no free guest analysis | Dashboard / My Projects empty states include "Try a Sample" | Logged-in "Try a Sample" opens `/projects/new/?sample=ecommerce` with the sample text pre-filled and editable; the user still clicks **Analyse Request**. The landing demo remains static read-only data. Guests cannot run their own analysis. | RECOMMENDATION |
| **P2-D16** | Settings that do not exist yet | UserProfile has role + display_name only; password is P1; no notifications | Page 14 includes notification preferences, theme preferences, password management | Only one preference is saved in the MVP: "Show the Getting Started card on my dashboard" (stored in `localStorage`, no DB change). Notification switches and the light theme are visibly disabled ("Not available yet"); the Change Password design is ready for P1 but disabled in the MVP. No fake enabled toggles. | RECOMMENDATION |
| **P2-D17** | Help Centre legal and contact content | Not planned | Footer needs About, Contact, Privacy, Terms | Add plain-language sections in the Help Centre: About CLARUS, Contact (`support@clarus.app` placeholder), Privacy & data, Terms of use (both marked "summary, not legal advice"), and Password help. A real support email and formal legal pages are required before public launch. | ASSUMPTION |
| **P2-D18** | Demo sample dataset | Q-04: 3 samples (e-commerce, portfolio, booking app) | Interactive demo on the landing page | Use 3 static samples. The e-commerce sample is fully specified in File 05 (2 confirmed, 2 unclear, 6 missing). Portfolio (2/2/5) and Booking app (3/2/6) items are listed in File 05 and need the AI lead's sign-off. | ASSUMPTION |

---

## 3. Assumptions

Where Phase 1 is silent, the design assumes the following. None adds a product feature outside the Phase 1 scope.

| ID | Assumption | Impact if wrong |
|---|---|---|
| A-01 | Stage progress can be exposed with a stage value + the optional status endpoint (Mode A), or skipped (Mode B). | Loading screen switches to Mode B (no stage ticks); no other page changes. |
| A-02 | The 3 demo samples follow Q-04 and the content in File 05. | Demo card content changes; layout stays. |
| A-03 | "Forgot password?" links to Help Centre `#password-help` in the MVP because reset is P1. | If reset is built, the link goes to the reset form. |
| A-04 | `support@clarus.app` is a **placeholder** contact address. | Replace with the real team email before deployment; update Help Centre and footer. |
| A-05 | Google Fonts loads Inter and Manrope; fallback system fonts keep the layout stable. | If offline, the system font stack is used; design still works. |
| A-06 | Getting Started dismissal and the Settings preference are stored in `localStorage` (no DB field). | If the team prefers server storage, add a field in Phase 19 (small scope change). |
| A-07 | Role changes happen in Profile → Role; Settings shows a summary and a link. | If both pages need the control, duplicate the select (no design impact). |
| A-08 | Search and status filters on My Projects are client-side in the MVP (P2-D11). | If not built, the page still works without the toolbar; server filters come later. |
| A-09 | No light theme, no notifications, no email sending, no file uploads in the MVP. | Settings shows those items as unavailable; no layout change. |
| A-10 | No Figma design tool is connected in this session; no `.fig` file is created. | Follow File 12 to build the Figma file in 3–4 sessions; the docs contain all values and wireframes. |
| A-11 | The interface supports English only (D-11); RTL is not required. | RTL would need a separate mirroring pass. |
| A-12 | "Post-MVP" Professional Discovery (D-07) is not designed for implementation; only a one-line note remains in the page map. | It would need a separate design phase. |

---

## 4. Skill usage note

| Tool / skill | Used? | Details |
|---|---|---|
| **`ui-ux-pro-max`** | **Yes, throughout** | Applied its rules: contrast ≥ 4.5:1 (verified with WCAG calculations), 44 × 44 px targets, visible focus, mobile-first and no horizontal scroll, reduced-motion support, form labels + inline errors + values kept, loading/empty/error/success states, no colour-only status, no emoji as icons, SVG icons, motion with meaning, no unverified claims. The skill here is a condensed rule set (no live database of palettes/fonts); recommendations come from those general rules, not a database lookup. |
| **`21st-mcp`** | **Tried, not available** | Ran `npx -y @21st-dev/cli@latest usage` and `find …`; both returned **"Not signed in. Run `21st login` or set TWENTYFIRST_TOKEN."** The read-only MCP endpoint (`https://21st.dev/api/mcp/readonly`) returned **"Not authenticated — your API key is missing."** So no 21st.dev references or components were pulled. Also, 21st.dev is React/shadcn-focused and CLARUS uses Django + Bootstrap 5, so its components would need heavy adaptation. **To enable it:** run `npx -y @21st-dev/cli@latest login` in a terminal (or set `API_KEY_21ST`), then ask again for a 21st reference pass (mood/reference only, no React code). |
| **Image generation** | **Tried, busy** | Two attempts to create original concept art (mascot sheet, hero visual) returned "Image generation is very busy, so no image was made." No raster concept art exists in the folder. The original SVG assets (`clarus-mark.svg`, `clarus-logo.svg`, `clu-mascot.svg`, `clu-expressions.svg`) are the design source. You can ask again in about 10 minutes for raster concept art. |
| **Figma** | **Not available** | No design tool connected. Delivered: ASCII wireframes for every page, exact high-fidelity specifications (tokens, sizes, states), original SVG assets, and a complete Figma build plan (File 12). |

---

## 5. Design quality review (Section 13 of the brief)

| Requirement | Met? | Where / how |
|---|---|---|
| Premium SaaS appearance | Yes, by design | Deep navy surfaces, one indigo accent, restrained gradients, Manrope/Inter hierarchy, radius/shadows system (Files 01, 02) |
| Consistent dark theme | Yes | One dark token set; light theme explicitly "not available"; no light-mode drift |
| Excellent typography | Yes | 16 px base, fluid display scale, 60–75ch measure, tabular numbers, two-font pairing (File 02 §3) |
| Clear information hierarchy | Yes | One H1, section overlines, card levels, primary → secondary → ghost hierarchy; 1 primary per page |
| Beginner-friendly navigation | Yes | Sidebar 7 items, breadcrumbs, labelled stepper, plain labels, Help Centre one click away, button label dictionary (File 09) |
| Visually attractive landing page | Yes, by design | Nine sections, animated hero story, interactive demo, role cards, final CTA (File 05 §1); not yet viewed in a browser |
| Professional dashboard | Yes | Greeting, counts, recent projects, quick actions, Getting Started, empty state (File 06 §1) |
| Clear analysis results | Yes | Summary, filters, color+icon+word badges, quotes with highlight, why lines, missing "Not mentioned", vague words panel, next-step bar (File 06 §4) |
| Useful interactive animations | Yes, specified | Mascot, hero story, scroll reveal, loading, results reveal, success, overlays; all with reduced-motion alternatives (Files 03, 04) |
| Responsive layouts | Yes | Desktop/tablet/mobile wireframes + per-page responsive tables + layout matrix (Files 05–08, 11) |
| Accessible controls | Yes, specified | Contrast table, 44 px targets, focus, labels, errors, ARIA patterns, keyboard map, reduced motion (Files 02, 11) |
| Reusable components | Yes | 35+ component inventory, component sets, states, Bootstrap mapping (File 10) |
| Consistent spacing and alignment | Yes | 4 px spacing scale, 8 px grid, shared card/row/field patterns (File 02) |
| Usability not sacrificed for effects | Yes | Mascot decorative, no fake progress, no heavy animation, one primary action, data pages calm |

---

## 6. Final review (Section 16 of the brief)

| Check question | Answer | Evidence |
|---|---|---|
| Does the landing page explain CLARUS within a few seconds? | Yes, by design. H1 + supporting text + primary CTA + a labelled **EXAMPLE** hero story that turns the sample client message into three status cards and a brief; final frame readable without motion; interactive sample demo below. | File 05 §1.2–1.5; File 04 §2 |
| Can clients and freelancers understand their respective journeys? | Yes. Landing "For Clients" / "For Freelancers" cards pre-select the onboarding goal; Onboarding asks one question; role labels change across the app; Flow A and Flow B documented. | File 05 §1.5, §4; File 09 §5.1–5.2 |
| Is the dashboard easy to navigate? | Yes. Fixed 248 px sidebar with 7 items, no breadcrumb on Dashboard ("Overview" label), one primary action, recent projects, quick actions, Getting Started card, empty state. | File 06 §0–1; File 09 §3–4 |
| Are Confirmed, Unclear and Missing visually distinguishable? | Yes. Colour + icon + word on every badge; distinct badge tints (all ≥ 8.7:1 text contrast); dedicated sections with headers; Confirmed/Unclear have quotes, Missing says "Not mentioned by client"; filters + plain explanations. | File 02 §2.5; File 06 §4.4–4.5 |
| Is the AI analysis process understandable? | Yes. Loading screen lists the real pipeline stages (Mode A) or a clearly static "What CLARUS is checking" list (Mode B); no fake percentages; plain error reasons with Try Again; results explain why each item has its status. | File 04 §8; File 06 §3; File 05 §1.5 statuses |
| Does the mascot work naturally? | Specified: original "Clu", clamped smooth eye tracking, blink, ±4° head tilt, context reactions, pauses off-screen, static on touch/reduced motion, decorative only. **Not yet tested in a browser** because no code exists in Phase 2. | File 03; File 04 §10 rows 1–3 |
| Are animations smooth and useful? | Specified: 30-row motion table with trigger/behaviour/duration/easing/repeat/mobile/reduced motion; transform/opacity only; short interaction feedback; one-pass hero story; no animation library. **Not yet tested.** | File 04 §10–12 |
| Does the interface work on mobile? | Yes, by design. Mobile wireframes for every page, single-column layouts, drawers, sticky bottom primary actions, horizontal-scroll tabs/stepper only (no page scroll), 44 px targets, simplified hero, static mascot; fully documented header and text styles. | Files 05–08 mobile wireframes; File 11 §2–5 |
| Are all important components reusable? | Yes. Component inventory with purpose, appearance, states, interactions, animation, responsive and Bootstrap mapping; Figma component set list with properties. | File 10 |
| Is the design realistic to implement with HTML, CSS, Bootstrap, JavaScript and Django templates? | Yes. Bootstrap 5 for modal/dropdown/offcanvas/toast/forms, one custom stylesheet with tokens, inline SVG mascot with a small vanilla JS loop, CSS-only hero transitions, server-rendered pages, no React/Next.js, no animation library, small JS budgets. | Files 10 §1, 11 §10; File 04 §11 |
| Are Phase 1 conflicts identified? | Yes. 18 decisions + 12 assumptions in Sections 2–3. | This file |

---

## 7. Phase 2 approval checklist

Tick each item in the team review. **Phase 3 (Project Setup) starts only after all items are ticked.** Do not start coding before approval.

### 7.1 Documents and deliverables

- [ ] Visual identity, logo and voice reviewed (File 01 + `assets/clarus-logo.svg`, `clarus-mark.svg`)
- [ ] Tagline "Clarity Before Creativity." accepted (with "Clarity." as micro-tagline)
- [ ] Colour palette and contrast table accepted (File 02 §2)
- [ ] Typography system accepted (File 02 §3)
- [ ] Design tokens and JSON export accepted (File 02 §4–8 + `assets/design-tokens.json`)
- [ ] Mascot "Clu" design, expressions and SVG assets accepted (File 03 + `assets/clu-mascot.svg`, `clu-expressions.svg`)
- [ ] Mascot animation and accessibility rules accepted (File 03)
- [ ] Hero storyboard, loading modes and complete motion table accepted (File 04)
- [ ] Landing page wireframe, hi-fi direction and responsive layouts accepted (File 05 §1)
- [ ] Login, Signup and Onboarding specs accepted (File 05 §2–4)
- [ ] App shell, Dashboard, New Analysis and Analysis Loading specs accepted (File 06 §0–3)
- [ ] Analysis Results spec accepted (File 06 §4)
- [ ] Clarification Questions, Brief Editor and Checklist specs accepted (File 07)
- [ ] My Projects, My Briefs, Project Details, Help Centre, Profile & Settings and error pages accepted (File 08)
- [ ] Navigation flows, stepper rules, button labels and keyboard map accepted (File 09)
- [ ] Component library and Bootstrap mapping accepted (File 10)
- [ ] Responsive and accessibility guidelines accepted (File 11)
- [ ] Figma organisation and build plan accepted (File 12)

### 7.2 Decisions to approve or change

- [ ] **P2-D01 / D02:** new tagline; new colour family with `#4F46E5` primary button fill
- [ ] **P2-D03:** Onboarding is Step 2 of signup; goal-first role selection (freelancer/client); team/agency in Profile
- [ ] **P2-D04:** keep Project Details; My Briefs as My Projects view; combined Profile & Settings template with two tabs
- [ ] **P2-D05:** Phase 2 landing nav and copy; static read-only demo (no guest analysis)
- [ ] **P2-D06 / D17:** footer About/Contact/Privacy/Terms → Help Centre sections; placeholder support email; legal summaries are not legal advice
- [ ] **P2-D07:** one-pass hero story + gentle hero float as the only looping-ish motion exception; instant navigation
- [ ] **P2-D08 / Q-08:** loading Mode A (real stages) or Mode B (indeterminate fallback)
- [ ] **P2-D09:** mascot "Clu" name, design, placements and behaviour
- [ ] **P2-D10 / D16:** dark-only, Bootstrap Icons, Inter + Manrope; disabled "not available yet" settings (notifications, light theme, password P1)
- [ ] **P2-D11:** My Projects search + status filters included in MVP as client-side filters
- [ ] **P2-D12:** checklist description + priority as derived labels; no schema change
- [ ] **P2-D13:** "Mark resolved" maps to asked/answered; Dismiss to dismissed; Reopen to open
- [ ] **P2-D14:** dashboard stat cards display-only in MVP
- [ ] **P2-D15:** logged-in "Try a Sample" pre-fills New Analysis; no guest analysis
- [ ] **P2-D18 / Q-07:** three static demo samples and their content
- [ ] **A-01 to A-12:** assumptions accepted or corrected

### 7.3 Final gate

- [ ] Team agrees that Phase 2 is complete
- [ ] All open questions below are answered or assigned to an owner
- [ ] A Figma file is either built from File 12 or the team agrees to build directly from these specs
- [ ] Team confirms Phase 3 (Project Setup) may start

---

## 8. Open questions for the team

| # | Question | Default if unanswered | Owner |
|---|---|---|---|
| Q-06 | Is the mascot name **Clu** approved? (Alternatives: Lumi, Clue, Orbi) | Clu | Product lead |
| Q-07 | Are the 3 demo samples and their counts approved (E-commerce 2/2/6, Portfolio 2/2/5, Booking app 3/2/6)? | Yes, as written in File 05 | AI lead |
| Q-08 | Loading screen: build Mode A (real stage updates via the optional status endpoint) or Mode B (indeterminate fallback) for the MVP? | Mode B if time is short; Mode A preferred | M2 + M3 |
| Q-09 | What is the real support email? And who writes the formal Privacy Policy and Terms pages before public launch? | Placeholder `support@clarus.app` + summary sections only | All |
| Q-10 | Is keeping Project Details and My Briefs-as-a-view accepted? | Yes | Product lead |
| Q-11 | Is the My Projects client-side search/filter approved for the MVP? | Yes | M1 + M2 |
| Q-12 | Do you want to connect a design tool (Figma) or sign in to 21st.dev for a reference pass? | Optional; proceed with the current docs and SVG assets | User |
| Q-13 | Is the one-pass hero animation + gentle float acceptable under the Phase 1 "no looping animation" rule? | Yes, as scoped in P2-D07 | Product lead |

---

## 9. What happens next

1. **Review:** read Files 01–04 first (foundations, mascot, motion), then Files 05–08 (pages), then Files 09–12 (navigation, components, responsive, Figma).
2. **Approve or request changes:** edit the relevant file, update the decision register here, and fix affected sections.
3. **Optional tool steps before Phase 3:**
   - For Figma: follow File 12 (build plan) — no file exists yet.
   - For 21st.dev: run `npx -y @21st-dev/cli@latest login`, then ask for a reference pass.
   - For concept art: ask again for the mascot/hero image generation when the tool is not busy.
4. **Phase 3 (Project Setup) starts only after you approve Phase 2.** No application code has been written.

**Phase 2 gate:** ☐ Approved by the team on ____ / ____ / 2026.

---

*CLARUS — Clarity Before Creativity.*
