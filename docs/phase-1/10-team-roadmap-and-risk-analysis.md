# CLARUS — Team Responsibilities, 23-Phase Roadmap and Risk Analysis

**Deliverables:** 20. Team Responsibility Matrix, 21. Risk Analysis, 22. Complete Development Roadmap
**Phase 1 Tasks:** 15, 16, 17

---

## 1. Team responsibilities (Task 15)

Four members, as set in the brief.

| Code | Role | Main ownership |
|---|---|---|
| M1 | Frontend and UI/UX | Figma design, HTML/Bootstrap templates, CSS design system, small JS interactions, accessibility, responsive checks |
| M2 | Django backend and database | Django project setup, models, migrations, auth, views, forms, URLs, privacy settings, Django admin, PostgreSQL config |
| M3 | AI and NLP | spaCy preprocessing, Gemini prompt + client wrapper, Pydantic schemas, ambiguity rules, classification, evidence verification, gaps, contradictions, question/brief/checklist generators |
| M4 | Integration, testing and deployment | Wire frontend and backend, integration tests, test data, error-path checks, deployment on Render, env vars, README, demo video, PPT |

### 1.1 Detailed responsibilities

| Area | M1 Frontend/UI-UX | M2 Backend/DB | M3 AI/NLP | M4 Integration/Testing/Deploy |
|---|---|---|---|---|
| Phase 1 | Design system review, page wireframes prep | Data model review | Pipeline design review | Risk/roadmap tracking, test plan draft |
| Phase 2 | **Owner:** Figma screens + components + prototype | Review forms/pages against schema | Review results/question/brief screens with sample data | Review flows for testability |
| Phase 3 | Choose static folder structure | **Owner:** Django project, apps, env, Git repo setup | Service folder skeleton, dependencies list | GitHub org, branch rules, CI-light checklist, Render account |
| Phase 4 | **Owner:** Landing page | Base template hooks | — | Review responsiveness + links |
| Phase 5 | Login/signup/role UI | **Owner:** auth backend, forms, access control | — | Auth tests (signup, login, logout, ownership 404) |
| Phase 6 | **Owner:** Dashboard UI + states | Counts queries, recent projects | — | Link tests, empty-state test |
| Phase 7 | **Owner:** New Analysis UI, counter, samples, loading screen | View + project/request creation | Sample requests + validation rules | End-to-end input tests (short, long, sample) |
| Phase 8 | — | Store preprocess output | **Owner:** spaCy preprocessing module + unit tests | Test sentence split/offset map with samples |
| Phase 9 | Loading/error UI for AI | Analysis model updates, settings for model/key | **Owner:** Gemini prompt, JSON schema, client with retry | Mock tests: valid, invalid, timeout, 429 |
| Phase 10 | Display vague terms UI | Save ambiguity fields | **Owner:** dictionary + context rules + AI acceptance | Rule unit tests + required 6 words |
| Phase 11 | Classification badges UI | — | **Owner:** classification rules, gap templates, contradictions | Status test matrix on golden samples |
| Phase 12 | Evidence quote UI + highlight | Evidence fields constraint checks | **Owner:** evidence verifier + offsets + flags | Tests: exact match, paraphrase, invented quote, Missing null evidence |
| Phase 13 | **Owner:** Results page layout + tabs + highlight | Results data views/queries | Counts/flag data supplied | Full results page test on 3 samples + failed state |
| Phase 14 | **Owner:** Questions page UI + copy + edit | Save status/answer endpoints | **Owner:** question templates, priority, dedupe rules | Copy test, edit test, dedupe test |
| Phase 15 | **Owner:** Brief editor UI + autosave UX | Brief models, save endpoint, versions | **Owner:** brief builder rules (confirmed only, TBC) | Save failure test, regenerate warning test, TBC check |
| Phase 16 | **Owner:** Checklist UI + progress | Toggle endpoint + progress counts | Checklist generator | Toggle race/error tests, pending lock test |
| Phase 17 | Project pages UI | **Owner:** history, project list, delete cascade, saved briefs | Re-analysis versions (P1) | Ownership + cascade tests |
| Phase 18 | Copy UX + PDF toast | Endpoint + file response | PDF content model helper | **Owner (with M2):** ReportLab PDF layout, filename, copy test |
| Phase 19 | — | **Owner:** PostgreSQL switch, indexes, migrations, data integrity | Pipeline persistence checks | Prod-like DB test, cascade test |
| Phase 20 | Responsive/a11y fixes from test results | Security fixes | Accuracy tests on golden set, prompt tuning | **Owner:** test plan execution, bug board, regression check |
| Phase 21 | **Owner:** UI polish: animations, loading, toasts, tooltips, empty states | Small server feedback fixes | Latency/cost tuning | Cross-browser + mobile check |
| Phase 22 | Static collect check | **Owner:** Render deploy, env vars, Postgres, HTTPS settings | Key rotation check | **Owner:** deploy smoke tests, backups, health check |
| Phase 23 | Screenshots for docs/demo | Architecture and API docs support | AI pipeline explanation for docs | **Owner:** README, demo video, PPT, final submission |

### 1.2 Shared responsibilities (all members)

- Follow the design system and the plain-English rule.
- Review each other's pull requests within the same day.
- Keep the test samples and acceptance criteria up to date.
- Never commit secrets; never paste real client private data into test files.
- Update the phase docs if a decision changes.
- Demo rehearsal participation.

### 1.3 Dependency matrix (who needs what from whom)

| Producer → | M1 (Frontend) | M2 (Backend) | M3 (AI) | M4 (Integration) |
|---|---|---|---|---|
| **M1 Frontend** | — | Templates with correct field names, CSRF, `id`/`name` attributes, states (empty/error/loading) | Results/question/brief UI slots for data | Working pages + forms for end-to-end tests |
| **M2 Backend** | Base templates, URLs, form error structure, auth context (user role), model data objects | — | ClientRequest text + saving pipeline outputs; settings for model | Stable URLs, fixtures, seeded demo data |
| **M3 AI** | Sample pipeline output JSON (fixtures) for each UI state: normal, failed, 0 items, contradictions | Pydantic-validated dicts matching model fields | — | Unit-testable functions, golden samples, error codes |
| **M4 Integration** | Bug reports with steps + screenshots | Security/deploy checklists | Accuracy report on golden set | — |

### 1.4 Integration workflow

```mermaid
flowchart LR
    A[Phase contract agreed<br/>data shape + URL + states] --> B[M2/M3 build backend + services<br/>with fixture data]
    B --> C[M1 builds UI against fixture JSON/HTML]
    C --> D[M4 wires + runs integration tests]
    D --> E{Pass?}
    E -- No --> F[Bug on board<br/>owner fixes + retest]
    F --> D
    E -- Yes --> G[Update demo sample data<br/>+ phase completion check]
```

**Rules of integration:**

1. **Contract first.** Before starting a phase, agree on the data shape (fields and example JSON), URLs, and UI states. Write it in the phase note.
2. **Mock first for UI.** M1 works with fixture data while M3/M2 finish real logic.
3. **Small merges.** Merge to `main` at least every 1–2 days from a feature branch.
4. **No phase is done until M4 runs the integration check** for that phase on the latest `main`.

### 1.5 GitHub collaboration strategy

| Item | Rule |
|---|---|
| Repo | One repo `clarus` (organisation or team owner). Public if allowed; never commit secrets either way. |
| Branches | `main` (always working), `develop` optional, feature branches: `feature/phase-04-landing`, `feature/phase-09-gemini`, `fix/evidence-highlight`, `docs/phase-1` |
| Commit messages | Short imperative: `Add signup form validation`, `Fix evidence offset for curly quotes` |
| Pull requests | Required for `main`. Small (aim < 400 lines). Fill template: what, why, how to test, screenshots for UI. |
| Reviews | 1 approval from another member (M4 for integration changes). Self-merge allowed only for docs. |
| Protected `main` | No direct pushes after Phase 3 (enable branch protection if plan allows) |
| Issues / board | GitHub Projects or Issues with labels: `phase-4`, `bug`, `frontend`, `backend`, `ai`, `deploy`, `blocked` |
| Releases/tags | Tag milestones: `phase-3-setup`, `mvp-v0.1`, `demo-v1.0` |
| `.gitignore` | `.env`, `db.sqlite3` (or keep local), `__pycache__`, `.venv`, `staticfiles/`, `*.log`, OS files, temp PDFs |
| `.env.example` | Names only: `SECRET_KEY`, `DEBUG`, `GEMINI_API_KEY`, `GEMINI_MODEL`, `DATABASE_URL`, `ALLOWED_HOSTS` |
| Requirements | `requirements.txt` with pinned versions; update via PR |
| README | Setup steps, env vars, runserver, test command, deploy notes |
| Daily sync | 10-minute standup: done, next, blocked |
| Definition of Done | 1) Acceptance criteria met, 2) self-review + peer review, 3) works on Chrome and mobile width, 4) error/empty states checked, 5) no secrets, 6) demo sample still works |

---

## 2. Complete development roadmap (Task 16)

Timeline hint (flexible, for a hackathon): Phases 1–3 in days 1–2, Phases 4–9 in days 3–6, Phases 10–14 in days 7–10, Phases 15–19 in days 11–14, Phases 20–23 in days 15–17. Do not advance a phase until its completion criteria are met.

| Phase | Name | Objective | Main tasks | Expected output | Depends on | Completion criteria |
|---|---|---|---|---|---|---|
| 1 | Planning & Requirement Analysis | Agree on problem, scope, stack and design before building | Complete all 17 Phase 1 tasks and 22 deliverables (this folder) | Approved Phase 1 blueprint + signed checklist | None | All items in File 00 approval checklist ticked; open questions answered |
| 2 | UI/UX Design | Design every key screen in Figma with the dark design system | Build design tokens, components, desktop+mobile frames for landing, signup/login, dashboard, new analysis, results, questions, brief editor, checklist, projects, help; connect prototype; test contrast | Figma file with components, screens and prototype (link shared with team) | Phase 1 approval | All MVP screens exist in desktop + mobile; design QA checklist in File 08 passed; prototype clickable |
| 3 | Project Setup | Create a clean, runnable Django base | Create repo, `.gitignore`, `.env.example`, Django project + app, templates/base, static folders, settings split, requirements.txt, SQLite, GitHub branches/PR template; smoke test page | Running skeleton project on every member's machine | Phase 2 (design structure), Phase 1 | Fresh clone runs `runserver` and shows base page; PR template + branch rules active; no secrets committed |
| 4 | Landing Page Development | Build landing page from Figma | Write Bootstrap templates: top nav, hero, how it works, roles, sample preview, final CTA, footer; responsive; dark tokens CSS; `ui-ux-pro-max` checks | Working landing page with Get Started → signup and Log in links | Phase 2, Phase 3 | Page matches design at 360/768/1280 px; keyboard usable; one primary CTA; links work |
| 5 | Authentication System | Secure signup, login, logout, roles | User + UserProfile models/migrations, signup form + role cards, login/logout, auth protection, ownership helper, base dashboard placeholder, tests | Working account system with role labels | Phase 3, Phase 4 | Signup/login/logout/role change work; protected URL redirects to login; User B gets 404 on User A's URL (placeholder project) |
| 6 | User Dashboard | Give users a clear home page | Dashboard summary queries/cards, recent projects, onboarding card, empty state, sidebar + top bar + breadcrumb base; Help Centre page | Role-aware dashboard + app shell + Help page | Phase 5 | Dashboard shows correct counts/empty state; sidebar/topbar work on mobile drawer; One primary CTA |
| 7 | Client Request Input | Collect the client request safely | New Analysis page, project + ClientRequest models/version, text area + counter, validation 30–5000, sample requests, guided client form labels, loading screen shell, project save on submit | Working input flow saving project + request | Phase 6 | Valid request saves and opens loading/analysis placeholder; invalid input shows inline errors and keeps text; 3 samples fill the box |
| 8 | Text Processing Engine | Structure the input deterministically | Install spaCy model; preprocessing module: clean copy, sentence split, tokens, entities, custom patterns, offsets; unit tests | Preprocessing service with tests on samples | Phase 7 | Sentences, tokens, entities and offsets returned for 3 samples; raw text unchanged; tests pass; fallback split works |
| 9 | AI Requirement Extraction | Get structured facts from Gemini safely | Gemini client wrapper (timeout, retries, error mapping), prompt v1 + JSON schema, Pydantic `ExtractionResult`, call in analysis flow, save Analysis pending/completed/failed, failure UI + Retry, settings for key/model | Working extraction from a pasted request into validated JSON | Phase 8 | 3 samples return schema-valid JSON with quotes; invalid JSON/timeout/429 show friendly failure + Retry; request never lost; key not in client |
| 10 | Ambiguity Detection | Find vague terms reliably | Dictionary (required 6 + extended groups), context rules, accept AI terms only with verified quote, store ambiguity fields, attach to items | Ambiguity detection module + saved terms | Phase 9 | All 6 required terms detected; "fast" vs "under 2 seconds" context test passes; each term has reason + suggested question |
| 11 | Requirement Classification | Assign Confirmed / Unclear / Missing accurately | Classification decision rules in Python; gap templates by project type; numeric/opposite contradiction detection; save Requirement statuses + Contradiction; unit tests | Classified requirements + gaps + contradictions for every analysis | Phase 10 | Sample shows 2 Confirmed, 2 Unclear, 6 Missing; 5-vs-8-pages contradiction test keeps both as Unclear with a group; no Missing row has evidence |
| 12 | Evidence Verification | Guarantee every Confirmed/Unclear claim has real proof | Exact match + normalisation, offset mapping, original substring storage, sentence/quote fallback, unverified → Unclear + flag, Missing null evidence, validations in pipeline + tests | Verified evidence fields for all client-derived items | Phase 11 | 100% of Confirmed/Unclear have verified or flagged evidence; invented quote test cannot become Confirmed; offsets slice exactly the quote; tests pass |
| 13 | Analysis Results Dashboard | Show the analysis clearly | Results page: original request, highlight quotes, count cards, tabs, requirement cards, vague terms, contradictions, next-step bar, failed and 0-item states, role labels | Working Analysis Results page | Phase 12 (and 6 UI) | All 3 samples display correctly; clicking a quote highlights source; tabs filter; failed analysis shows retry; responsive |
| 14 | Clarification Question Generator | Give users the right questions to ask | Question templates from unclear/missing/contradictions, priority rules, de-dupe + limits, save with links, Questions page: priority groups, edit, select, status, answer note, copy to clipboard, empty state | Working Questions page with prioritised copyable questions | Phase 13 | Each sample has ≥3 prioritised non-duplicate questions; copy works; edit/status saved; client labels correct; Low group collapsed |
| 15 | Project Brief Generator | Turn confirmed facts into an editable brief | Brief builder rules (confirmed only, TBC list, sections, client answers appendix), ProjectBrief model/version, generate endpoint, Brief Editor page, autosave + save, edited flag, overwrite warning, AI/user labels | Working Brief Editor with saved briefs | Phase 14 | Brief of sample has only Confirmed in confirmed sections and all unresolved under TBC; edits save and reload; save failure keeps text; no assumption appears as confirmed |
| 16 | Deliverables Checklist | Make the brief actionable | Checklist generator (work vs pending), ChecklistItem model, Checklist page, progress bar, toggle endpoint, pending lock, error revert; (small P1: add/delete custom item) | Working checklist with saved progress | Phase 15 | Sample checklist shows work + pending groups; toggles persist; pending items cannot be ticked; progress % correct; error state reverts |
| 17 | Project Management | Let users return, review and manage work | My Projects page, Project Details with history timeline, delete with confirm + cascade, create ProjectBrief auto, Saved Briefs list, edit request → new version, re-analyse, status badges, custom 404; P1: archive, search/filter | Full project history and management pages | Phase 16 | Projects list/details/history work; delete removes all children; new request version keeps old analysis; 404 for other user's project; Saved Briefs lists briefs |
| 18 | PDF Export & Copy | Let users share the brief | ReportLab PDF builder with fonts/layout/branding/TBC badges/checklist appendix, filename, endpoint, PDF error handling; Copy Brief (clipboard) + fallback; toasts | Downloadable PDF and working copy on all brief pages | Phase 17 | PDF text is correct, readable, no missing glyphs, includes TBC list; filename correct; copy works on desktop + mobile fallback; PDF requires ownership |
| 19 | Database Integration | Move from SQLite dev to production-ready data layer | Switch settings via `DATABASE_URL` (PostgreSQL), run migrations on Postgres, verify JSONField/unique constraints/indexes, cascades, check demo seed script, simple backup | Same app running on PostgreSQL | Phase 18 | All features pass smoke test on PostgreSQL; no SQLite-only behaviour; seed/demo data loads; backup and restore checked |
| 20 | Testing & Debugging | Prove the system is correct and safe | Execute test plan: golden set of 10+ requests for accuracy (evidence, classification, contradictions, questions), error paths, auth/ownership/security checks, NFR checks, accessibility + responsive pass, bug fixes | Test report + bug board closed for blockers | Phase 19 | Golden set meets targets (100% verified evidence for Confirmed, ≥80% status agreement, contradiction case works, no unsupported Confirmed); no critical bugs; NFR checklist reviewed |
| 21 | UI Improvement | Polish the experience | Add/finish tooltips, onboarding card, toast polish, skeleton loaders, short restrained animations with reduced-motion, empty/error states review, contrast and 44px checks, plain-language pass, cross-browser fixes; `ui-ux-pro-max` checklist run | Polished responsive UI plus updated design if needed | Phase 20 | Design QA checklist (File 08) passed on key pages; no text overlap/clipping at 360 px; reduced-motion works; errors are plain English |
| 22 | Deployment | Publish the working site | Render web service, build/start commands, `collectstatic`/WhiteNoise, PostgreSQL add-on, env vars (SECRET_KEY, GEMINI_API_KEY, model, DEBUG=False, ALLOWED_HOSTS, DATABASE_URL), migrations, HTTPS/secure cookies, health check, demo account + sample data, smoke tests | Live CLARUS URL | Phase 21 | Live URL works end to end (signup → analysis → brief → PDF); no secrets in repo; `runserver` not used in prod; health check OK; demo data ready |
| 23 | Documentation & Presentation | Document and present the project | README (setup, architecture summary, env vars, tests), final architecture diagram, API table, phase docs final check, demo script + video, PPT (problem, research, solution, architecture, demo, testing, team), screenshots, submission checks | Final repo + demo video + PPT + documentation pack | Phase 22 | README works from a fresh clone; docs match the deployed app; demo video shows the full flow without edits hiding errors; PPT done; all submission items handed in |

---

## 3. Risk analysis (Task 17)

| ID | Risk | Likelihood | Impact | Mitigation | Owner | Early warning sign |
|---|---|---|---|---|---|---|
| R-01 | AI hallucination (invents features, dates, budget) | High | High | Prompt forbids addition; Python sets final status; evidence exact-match; no confirmed without quote; Missing never gets evidence; golden tests include invention probes | M3 | An item appears with no matching quote or adds detail not in text |
| R-02 | Incorrect classification (Unclear shown as Confirmed) | Medium | High | Fixed decision order; conservative tie-break (when in doubt → Unclear); test matrix; user can edit request/brief; "AI suggestion" labels | M3 | Golden set agreement below 80% |
| R-03 | Unsupported evidence (paraphrase or wrong quote) | Medium | High | Exact substring after normalisation; store original slice; fallback marks candidate + Unclear; automated tests | M3 | `quote_not_found` flags appearing often |
| R-04 | Contradictory requirements silently resolved | Medium | High | Never auto-choose; both kept as Unclear with group; numeric rule + AI candidates; UI side-by-side; High-priority question | M3 | Only one of two conflicting statements visible |
| R-05 | Gemini API failure or timeout | Medium | Medium | Timeout 30 s; retries with backoff; request saved before call; Failed state + Retry; service layer separated | M3/M4 | Analysis duration near timeout; failure messages |
| R-06 | API rate limits / quota exhausted (demo day) | High | High | Low call count (1 main call); input capped 5,000 chars; cache sample demo; keep backup key; run demo with prepared saved project; retry message; check quota before demo | M4 | 429 errors in logs |
| R-07 | API key leak | Low | High | `.env` ignored; key only server-side; Render env vars; rotate immediately if exposed; never in screenshots/video | M4/M2 | Key string appears in repo/search |
| R-08 | Bad or invalid AI JSON crashes pipeline | Medium | Medium | Pydantic schema validation; one repair attempt; Failed + Retry; no partial "Completed" saves | M3 | Validation retry logs; 500 errors |
| R-09 | Prompt injection from client text | Low | Medium | Untrusted text delimiters + system instruction; schema validation; evidence check blocks unverified confirmed items | M3 | Output containing instructions instead of JSON → rejected |
| R-10 | Data privacy issue (private client text stored/sent) | Medium | High | Send only request text to Gemini; UI warning not to paste secrets; no full text in logs; delete account/project cascades; privacy note in Help/Settings | M2/M4 | Logs containing full requests; sample data with real names |
| R-11 | Wrong user sees another user's project/data | Low | High | All queries scoped by `user=request.user`; 404 for non-owner; tests with two accounts on every URL | M2/M4 | Any view using `.all()` without user filter |
| R-12 | Database problems (SQLite/Postgres difference, data loss, cascade errors) | Medium | Medium | Use ORM + JSONField supported by both; test on PostgreSQL in Phase 19; backup before demo; migration discipline; cascade tests | M2 | Constraint errors on Postgres; orphan rows |
| R-13 | User confusion (does not understand results or next step) | Medium | High | Zero-confusion UX: one primary CTA, stepper, plain labels, tooltips, help page, sample, onboarding; 3–5 user tests with time-to-complete | M1/M4 | Testers ask "what now?" or skip stepper |
| R-14 | Poor navigation / hidden features | Medium | Medium | Fixed sidebar, breadcrumbs, labelled buttons, locked steps explain why; no deep menus; mobile drawer tested; help always one click | M1 | Testers use browser back to find pages |
| R-15 | Development delays / missed phases | High | High | Phase completion criteria; mock-first integration; daily standup; cut P1/P2 features first, never P0; buffer day; keep MVP narrow | M4/all | Two phases blocked in a row; PRs waiting > 1 day |
| R-16 | Overengineering (marketplace, chat, payments, queues, microservices) | Medium | High | Strict non-MVP list in File 04; D-07 deferred; any new idea goes to "Future" list; architecture stays monolith; review PRs against scope | All | Discussion of bidding/payment features; adding new tech |
| R-17 | Scope creep from adding extra features | Medium | Medium | Feature matrix is the contract; changes need team agreement + impact note; P0 first; timebox | All | New unplanned features in PRs |
| R-18 | Design drift from dark SaaS system | Medium | Medium | Shared CSS tokens from File 08; Figma components; design QA checklist; no raw hex in page CSS; peer review screenshots | M1 | New colours/fonts appear; multiple filled buttons per page |
| R-19 | Accessibility problems (contrast, keyboard, colour-only status) | Medium | Medium | Tokens tested for contrast; icon + text badges; focus ring; keyboard pass; axe DevTools check in Phase 20/21 | M1 | Low contrast flags; mouse-only controls |
| R-20 | PDF export issues (missing fonts, broken layout, special characters) | Medium | Medium | Use ReportLab standard fonts or register a TTF; test quotes, dashes, currency symbols; fallback Copy Brief; keep layout simple | M4 | Garbled characters or empty PDF in tests |
| R-21 | Clipboard copy blocked on some browsers | Low | Low | Try Clipboard API, catch failure → selectable fallback modal; toast confirms copy | M1/M4 | Copy button has no effect on mobile |
| R-22 | Team merge conflicts / broken main | Medium | Medium | Small frequent merges; feature branches; pull before work; contract-first; CI-light checklist; M4 verifies integration | All | Long-lived branches; `main` broken |
| R-23 | Timeline risk from academic workload | Medium | Medium | Realistic phase plan; core MVP flow first; defer P1; buffer before demo; prepare demo data early | All | Missed standups; stalled board |
| R-24 | Legal/accuracy overclaim in presentation | Low | Medium | State CLARUS is decision support, not a contract or legal advice; never claim "first"; cite research; videos show real behavior | All | Slides claim percentages not from sources |

### 3.1 Top 5 risks to watch (summary)

1. **R-06 API rate/quota on demo day** — prepare a demo with saved project data and check quota.
2. **R-01/R-03 hallucination and unsupported evidence** — the evidence layer is the product's core; test it hard.
3. **R-15 delays** — protect the P0 scope, cut P1 first.
4. **R-16/R-17 overengineering and scope creep** — no marketplace features; use the feature matrix as the contract.
5. **R-13 user confusion** — one clean path, one primary CTA, real user tests.

---

## 4. Phase change-control rule

Any change to Phase 1 decisions after approval:

1. Raise it in the team sync.
2. Record in File 00 decision register: ID, old decision, new decision, reason, impact on phases/time.
3. M4 checks impact on roadmap and tests.
4. Update affected docs (FR/NFR, database, API, design system) in the same PR as the change.

**No code feature enters the MVP unless it is a P0 feature in File 04 or approved through this rule.**
