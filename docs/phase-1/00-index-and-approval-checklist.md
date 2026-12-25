# CLARUS — Phase 1 Blueprint: Index and Approval Checklist

**Project:** CLARUS
**Tagline:** Clarity.
**Phase:** 1 — Planning, Requirement Analysis and System Architecture.
**Status:** Draft for team review. No application code exists or was written.
**Date:** 25 December 2026.

---

## 1. How to read this blueprint

This folder holds all 22 Phase 1 deliverables. Read the files in order:

| # | File | Deliverables inside | Phase 1 Tasks |
|---|---|---|---|
| 00 | `00-index-and-approval-checklist.md` | Index, decision register, final review, approval checklist | Final review |
| 01 | `01-project-overview-and-problem-definition.md` | Project Overview, Problem Definition, SRS overview | Task 01 |
| 02 | `02-market-and-competitor-research.md` | Competitor Research, Research Gap, References | Task 02 |
| 03 | `03-personas-and-user-journeys.md` | User Personas, Client Journey, Freelancer Journey, Workflow Diagrams | Task 03, Task 04 |
| 04 | `04-features-and-requirements.md` | Feature Priority Matrix, Functional Requirements, Non-Functional Requirements (SRS core) | Task 05, Task 06, Task 07 |
| 05 | `05-ai-brain-architecture.md` | AI Brain Architecture, Classification Logic, Evidence Verification, Validation Layer | Task 08 |
| 06 | `06-database-design.md` | Database Schema, Data Rules, ER Diagram | Task 09 |
| 07 | `07-website-pages-and-navigation.md` | Website Page Structure, Navigation Architecture, Zero-Confusion UX | Task 10, Task 11 |
| 08 | `08-ui-design-system.md` | Dark UI Design System, Accessibility, Figma guide | Task 12 |
| 09 | `09-system-architecture-and-api-plan.md` | System Architecture Diagram, Request-Response Flow, API Endpoint Plan | Task 13, Task 14 |
| 10 | `10-team-roadmap-and-risk-analysis.md` | Team Responsibility Matrix, 23-Phase Roadmap, Risk Analysis | Task 15, Task 16, Task 17 |

**Rules this blueprint follows:** no application code, no Django models, no package installs, no changes to project files. Only these documents were created.

---

## 2. Decision register

Each item is marked as one of three types:

- **CONFIRMED** — the team owner stated it in the Phase 1 brief.
- **RECOMMENDATION** — the architect proposes it. The team must approve it.
- **ASSUMPTION** — taken as true for planning. The team must check it.

| ID | Decision | Type | Detail |
|---|---|---|---|
| D-01 | Purpose: requirement analysis and clarification platform | CONFIRMED | Section 1 of the brief |
| D-02 | Stack: HTML5, CSS3, Bootstrap 5, JS, Python, Django templates, SQLite → PostgreSQL | CONFIRMED | No React or Next.js |
| D-03 | AI/NLP: Gemini API, spaCy, Pydantic, Python rule engine | CONFIRMED | ReportLab for PDF, Render for deploy |
| D-04 | Theme: modern dark SaaS; green/amber/red status colours | CONFIRMED | Mandatory design requirement |
| D-05 | No assumptions shown as confirmed requirements | CONFIRMED | Core product principle |
| D-06 | Evidence must come from the original client message | CONFIRMED | For Confirmed and Unclear items |
| D-07 | Professional discovery is **not in the MVP** | RECOMMENDATION | The MVP stops at requirement analysis, clarification and brief export. Professional discovery is a later, optional opt-in directory. No bids, payments, orders or commissions. |
| D-08 | One shared analysis engine serves both roles | RECOMMENDATION | Role (Freelancer / Client) only changes labels, guidance and dashboard wording. This keeps the MVP small and the client journey simple. |
| D-09 | Role is chosen at signup and can be changed in Settings | RECOMMENDATION | Lightweight role selection, no separate account types |
| D-10 | Client can also try the analysis before signup, from the landing page | RECOMMENDATION | A "Try a sample" demo runs on a read-only sample. Saving results needs an account. |
| D-11 | MVP input is English text only, up to 5,000 characters | RECOMMENDATION | Mixing languages adds cost and testing time |
| D-12 | Project has multiple request versions; each analysis uses one version | RECOMMENDATION | Allows re-analysis when the client replies |
| D-13 | Analysis runs synchronously with a loading screen; no task queue in MVP | RECOMMENDATION | Simpler for a student team. Re-check if Gemini latency is too high (see Risk R-05). |
| D-14 | Django built-in User + UserProfile for roles | RECOMMENDATION | Avoids custom auth complexity |
| D-15 | Gemini model name and API details are checked at Phase 9 | ASSUMPTION | Models change. Pin the model name in settings, not in code. |
| D-16 | Free-tier API limits may affect the demo | ASSUMPTION | Plan retries and a demo-friendly fallback message |
| D-17 | Four team members, as listed in the brief | CONFIRMED | Task 15 |
| D-18 | ProfessionalProfile model is designed but not built until D-07 is approved | RECOMMENDATION | Task 09 asks for it only if approved |
| D-19 | Primary language of the UI is English, 12th-grade reading level | RECOMMENDATION | Matches "beginner-friendly" principle |
| D-20 | The product is **not** a marketplace | CONFIRMED | Strict rule 13 |

---

## 3. Skill usage note

| Skill | Used in Phase 1? | Where and why |
|---|---|---|
| `ui-ux-pro-max` | Yes | Task 12 (design system): contrast checks, 44px touch targets, visible focus, motion rules, form error rules, empty/loading/error states. Also Task 11 (zero-confusion navigation). |
| `21st-mcp` | No | This skill is for React/shadcn components and themes. CLARUS uses Django templates and Bootstrap 5. Using React components would break the confirmed stack. |

For later phases: `ui-ux-pro-max` fits Phase 2 (design), 4 (landing page), 6–21 (UI checks), and 21 (UI improvements). `21st-mcp` is not a fit unless the team changes the stack (not recommended).

---

## 4. Final review (Section 9 of the brief)

| Check question | Answer | Evidence |
|---|---|---|
| Is the problem clearly defined? | Yes | File 01, Section 2 |
| Is the target audience identified? | Yes | File 03: 4 personas, primary and secondary audiences |
| Is the MVP scope realistic? | Yes | File 04: 25 MVP features, 15 important, 10 future/excluded. One engine, one workflow. |
| Are client and freelancer journeys clear? | Yes | File 03: Journey A and Journey B with step tables and diagrams |
| Is the AI architecture technically achievable? | Yes | File 05: spaCy + Gemini + Python rules + Pydantic. One pipeline, 6 stages, all fail-safe. |
| Is evidence verification properly planned? | Yes | File 05, Section E: exact-match check against source text, offsets stored, unverified claims cannot be Confirmed |
| Is the database structure sufficient? | Yes | File 06: 8 MVP models + 1 deferred model, full field lists and ER diagram |
| Is every website page planned? | Yes | File 07: 15 MVP pages + 1 deferred page, each with purpose, layout, states and primary CTA |
| Can a first-time user navigate without confusion? | Yes, by design | File 07: sidebar + stepper + one primary CTA per page, dashboard, Help Centre, sample project |
| Is the dark theme design system defined? | Yes | File 08: colour tokens with HEX and contrast, type scale, spacing, components, accessibility |
| Are team responsibilities clear? | Yes | File 10: 4 roles, shared duties, dependencies, GitHub workflow |
| Are development phases measurable? | Yes | File 10: 23 phases, each with completion criteria |

---

## 5. Phase 1 approval checklist

Tick each item in the team review. Phase 2 starts only after all items are ticked.

**Documents**
- [ ] Project overview and problem definition reviewed (File 01)
- [ ] Competitor research and research gap accepted (File 02), with sources
- [ ] Personas and both user journeys accepted (File 03)
- [ ] Feature priority matrix accepted (File 04)
- [ ] Functional requirements (FR-01 to FR-48) accepted (File 04)
- [ ] Non-functional requirements (NFR-01 to NFR-14) accepted (File 04)
- [ ] AI Brain Architecture accepted, including evidence verification (File 05)
- [ ] Database schema and ER diagram accepted (File 06)
- [ ] Page structure and navigation accepted (File 07)
- [ ] Dark UI design system accepted (File 08)
- [ ] System architecture and API plan accepted (File 09)
- [ ] Team matrix, roadmap and risk analysis accepted (File 10)

**Decisions to approve or change**
- [ ] D-07: Professional discovery is deferred (not in MVP)
- [ ] D-08 and D-09: One engine for both roles; role selected at signup
- [ ] D-10: Try-before-signup sample demo on the landing page
- [ ] D-11: English only, 5,000 character limit
- [ ] D-12: Multiple request versions per project
- [ ] D-13: Synchronous analysis with a loading screen (no task queue)
- [ ] D-14: Built-in Django User + UserProfile
- [ ] D-15 and D-16: Gemini model and free-tier limits checked at Phase 9

**Final gate**
- [ ] Team agrees that Phase 1 is complete
- [ ] All open questions below are answered or assigned to an owner

### Open questions for the team

| # | Question | Default if unanswered | Owner |
|---|---|---|---|
| Q-01 | Do we accept the deferred professional discovery decision (D-07)? | Yes, defer | Product lead |
| Q-02 | Should guests get one free analysis without signup? | No. Guests see a fixed sample only (D-10). | Product lead |
| Q-03 | Which Gemini model and plan will the demo use? | Decide at Phase 9 | AI lead |
| Q-04 | What is the demo dataset of sample requests? | 3 samples: e-commerce, portfolio, booking app | AI lead |
| Q-05 | Project name in the UI is "CLARUS" with tagline "Clarity."? | Yes | All |

**Approval:** Once all boxes above are ticked, the team may start Phase 2 (UI/UX Design in Figma).

Next phase preview: Phase 2 will use the tokens and page list in File 07 and File 08 to build Figma screens for the landing page, dashboard, analysis page and brief editor. `ui-ux-pro-max` will be used again in Phase 2.
