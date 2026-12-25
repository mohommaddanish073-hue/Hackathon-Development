# CLARUS — SRS Core: Features, Functional and Non-Functional Requirements

**Deliverables:** 9. Feature Priority Matrix, 10. Functional Requirements, 11. Non-Functional Requirements (SRS core)
**Phase 1 Tasks:** 05, 06, 07

---

## 1. Software Requirement Specification — overview

| Item | Detail |
|---|---|
| Product | CLARUS — AI-powered project requirement analysis and clarification platform |
| Version | 1.0 (MVP), Phase 1 baseline |
| Purpose | Define what the system must do (functional) and how well it must do it (non-functional) |
| Actors | Guest visitor, Registered User (Freelancer / Team / Agency / Client), Admin (Django admin, limited use), Gemini API (external service), spaCy (internal library) |
| Environment | Web browser (desktop/tablet/mobile), Django server (Python), SQLite (dev), PostgreSQL (prod) |
| Reference documents | Files 01–10 in this folder |
| Priority scale | **P0 = MVP (must have)** · **P1 = Important (after MVP)** · **P2 = Future (not built now)** |
| Complexity scale | Low / Medium / High (for a student team) |

**SRS scope note:** This SRS describes the MVP and flags later features. Any feature marked "Not in MVP" is excluded from the hackathon delivery unless the team approves a change.

---

## 2. Feature priority matrix (Task 05)

| ID | Feature | Description | User benefit | Priority | Complexity | Depends on | Plan phase |
|---|---|---|---|---|---|---|---|
| F-01 | User authentication | Signup, login, logout with email + password. Role selected at signup. | Private saved projects per user | P0 | Low | Phase 3 setup | 5 |
| F-02 | Role-based dashboard | Summary counts, recent projects, quick-start card. Client sees simpler labels. | Clear starting point | P0 | Low | F-01, F-15 | 6 |
| F-03 | Client request input | Text area for the request, character counter, validation, guided client form, sample button | Fast, simple input | P0 | Low | F-01 | 7 |
| F-04 | Sample requests | 3 ready-made requests (e-commerce, portfolio, booking app) that fill the text box | Try with no typing | P0 | Low | F-03 | 7 |
| F-05 | AI requirement extraction | Gemini extracts project type, features, deliverables, constraints, dates, responsibilities, budget (only if stated) as structured JSON | Structured list from messy text | P0 | High | Phase 8 | 9 |
| F-06 | Ambiguity detection | Python dictionary rules + Gemini context detection for vague words | Finds hidden vagueness | P0 | Medium | F-05 | 10 |
| F-07 | Three-status classification | Every item becomes Confirmed, Unclear or Missing by fixed rules | Easy to understand at a glance | P0 | Medium | F-05, F-06 | 11 |
| F-08 | Evidence verification | Each Confirmed/Unclear item links to exact phrase in the original request; checked by Python | Trust and proof | P0 | Medium | F-05 | 12 |
| F-09 | Missing information detection | Gap checklist per project type finds items the client did not mention | Catches blind spots | P0 | Medium | F-05, F-07 | 11 |
| F-10 | Contradiction detection | Finds conflicting statements (e.g., 5 pages vs 8 pages) and flags both | No silent guessing | P0 | Medium | F-05 | 11 |
| F-11 | Analysis results dashboard | Shows original request + grouped results, counts, quotes highlighted | Understand everything on one page | P0 | Medium | F-05 to F-10 | 13 |
| F-12 | Clarification questions | Generates prioritised (High/Medium/Low), de-duplicated questions, copyable | Know exactly what to ask | P0 | Medium | F-07 to F-10 | 14 |
| F-13 | Editable project brief | Auto-generated brief from Confirmed items; TBC section; editable, saved | A document to agree on | P0 | Medium | F-07, F-12 | 15 |
| F-14 | Deliverables checklist | Checklist from confirmed deliverables + pending TBC items; tick off with progress | Track work and open items | P0 | Low | F-13 | 16 |
| F-15 | Project saving and history | Projects list, project details, previous analyses, status badges | Come back any time | P0 | Medium | F-01, database | 17 |
| F-16 | PDF export and copy | Copy brief text; download PDF via ReportLab | Share with client | P0 | Medium | F-13 | 18 |
| F-17 | Help centre and onboarding | Help page, Getting Started card, tooltips, helpful empty states | No confusion for new users | P0 | Low | UI | 6, 21 |
| F-18 | Client guided workflow | Client role labels, plain-language form and results wording | Clients feel included and understand | P0 | Low | F-02, F-03, F-11 | 6, 13 |
| F-19 | Record client answers | User records the client's answer to a question; answer saved and shown | One place for the full conversation | P1 | Medium | F-12 | Post-MVP |
| F-20 | Re-analysis with answers | Re-run the pipeline with the request + answers; new version of results | Closes the loop | P1 | High | F-19 | Post-MVP |
| F-21 | Brief versions and approval | Mark brief "Approved"; keep version number and change history | Formal agreed record | P1 | Medium | F-13 | Post-MVP |
| F-22 | Custom checklist items | Add, edit, reorder and delete checklist items | Fit the real work | P1 | Low | F-14 | 16 (small) |
| F-23 | Project search and filter | Filter projects by status and search by title | Find old work fast | P1 | Low | F-15 | 17 |
| F-24 | Profile and settings | View/edit name, role, change password, delete account | Control account | P1 | Low | F-01 | 5/17 |
| F-25 | Read-only share link | Share a brief with a secret link, no login for the viewer | Show brief to client | P1 | Medium | F-13 | Post-MVP |
| F-26 | Professional discovery (opt-in directory) | Professionals opt in to a public profile (headline, skills, portfolio link, contact email). Clients browse and contact directly. No bidding, payments, orders or fees. | Optional connection | P2 | Medium | F-24, privacy review | Post-MVP, only if approved |
| F-27 | File upload input | Upload PDF/DOCX/TXT and extract text | Use real client files | P2 | High | F-03 | Post-MVP |
| F-28 | Multi-language input | Support other languages (e.g., Urdu) | Wider users | P2 | High | spaCy language models | Post-MVP |
| F-29 | Team workspaces | Share projects inside a team | Agencies | P2 | High | F-15 | Post-MVP |
| F-30 | Screenshot / voice input | Read screenshots or voice notes | Real WhatsApp workflow | P2 | High | F-27 | Post-MVP |
| F-31 | External integrations | Export to Notion, Slack, Trello, email | Fit existing workflows | P2 | Medium | F-16 | Post-MVP |

### 2.1 Explicitly NOT in the MVP (and excluded from the product)

| Excluded item | Reason |
|---|---|
| Bidding / proposals with price offers | CLARUS is not a marketplace |
| Payment gateway, escrow, commission | Not needed for clarity; legal and financial risk |
| Order or contract management | Out of product purpose |
| In-app chat / messaging between users | Out of scope; users contact professionals directly by email when the optional directory exists |
| Ratings and reviews | Marketplace feature; excluded |
| Email sending to clients | Keeps human control; user copies/export questions |
| Mobile native app | Responsive web app is enough |
| Real-time co-editing | Not needed; editing is single-user per project |
| Admin analytics dashboards | Django admin is enough |
| Professional directory inside the main workflow | Deferred (D-07) |

---

## 3. Functional requirements (Task 06)

Format: ID · Requirement · Expected behaviour · Priority · Phase.

### 3.1 Authentication and accounts

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-01 | User signup | User submits name, email, password, role (Freelancer / Client / Team / Agency). System checks unique email, valid email format, password rules (min 8 characters, not only letters, not all numbers). On success, creates User + UserProfile, logs the user in, and redirects to the role dashboard with a welcome toast. | P0 | 5 |
| FR-02 | User login | User submits email + password. System logs in and redirects to dashboard. Wrong credentials show one message ("Email or password is incorrect") without saying which field is wrong. | P0 | 5 |
| FR-03 | User logout | User clicks Logout. Session ends; user goes to landing page with a "You have been logged out" message. Logout is a POST request (CSRF protected). | P0 | 5 |
| FR-04 | Protected pages | Any dashboard, project, analysis, brief, checklist or export page requires login. Guests are redirected to login with a "next" parameter and return to the requested page after login. | P0 | 5 |
| FR-05 | Access control (ownership) | A user can view or change only their own projects, requests, analyses, briefs and checklist items. Another user's URL returns 404 (not 403, to avoid revealing existence). | P0 | 5 |
| FR-06 | Session safety | Sessions expire after 2 weeks of inactivity or on logout. Session cookie is HttpOnly; Secure in production. | P0 | 5/22 |
| FR-07 | Profile and role editing | User can edit name and role in Settings. Role change changes labels only, not data. User can delete own account after a confirmation prompt that lists what will be removed. | P1 | 5/17 |

### 3.2 Dashboard and navigation

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-08 | Dashboard summary | Dashboard shows counts: total projects, analyses completed, briefs ready, checklist items done (or open). Client role shows friendlier names ("My projects", "My briefs"). | P0 | 6 |
| FR-09 | Recent projects list | Shows the 5 most recent projects with title, status badge and updated date; each row opens Project Details. | P0 | 6 |
| FR-10 | Empty dashboard guidance | A new user with no projects sees a welcome card explaining the 3-step process and two buttons: **Start New Analysis** (primary) and **Try a Sample** (secondary). | P0 | 6 |
| FR-11 | Getting Started checklist card | A dismissible onboarding card on the dashboard lists 3 steps (Paste request → Review results → Export brief) and ticks off when done. | P0 | 6/21 |

### 3.3 Project and request input

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-12 | Create project | From New Analysis, user pastes a request and (optionally) enters a title and picks a project type (Web app / E-commerce / Mobile / Other). If no title is given, system creates one from the first 6–8 words of the request. A Project and a ClientRequest (version 1, status Draft) are saved at submit. | P0 | 7/17 |
| FR-13 | Request validation | Text area accepts 30 to 5,000 characters (after trimming). Live counter shows remaining characters. Empty, whitespace-only, too short or too long values show an inline error near the field; the Analyse button is disabled until valid. | P0 | 7 |
| FR-14 | Sample requests | Three sample requests are available (via "Try a sample" buttons): e-commerce clothing store, personal portfolio, salon booking app. Clicking a sample fills the text area and shows a small note that it is sample text. Samples are also visible to guests in a read-only demo on the landing page. | P0 | 7 |
| FR-15 | Guided client form | Client role sees simple prompts: "What do you want to build?" (required), "Must-have features" (optional), "Deadline" (optional), "Budget" (optional, text). All optional fields can be left empty. Labels use plain words and examples. | P0 | 7/13 |
| FR-16 | Request versions | If the user edits/resubmits a request after an analysis, a new ClientRequest version is saved and a new Analysis is created. Old analyses and briefs stay accessible in history. | P0 | 17 |
| FR-17 | Retry on failure | If analysis failed, the saved request opens with a "Try Again" button; retry starts a new Analysis from the same ClientRequest without re-typing. | P0 | 9/13 |

### 3.4 AI analysis pipeline

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-18 | Run analysis | Clicking **Analyse Request** saves the request, shows a loading screen with 4 friendly progress captions, and starts the pipeline (preprocess → extract → ambiguity → classify → verify evidence → missing check → contradictions → questions → brief draft). On success, redirect to Analysis Results. | P0 | 9–12 |
| FR-19 | Input preprocessing | System cleans a working copy of the text, splits it into sentences, tokenises with spaCy, and finds dates/entities and custom time words. The original raw text is stored unchanged and never edited. | P0 | 8 |
| FR-20 | Requirement extraction | Gemini returns structured JSON with project type, features, deliverables, constraints, dates, responsibilities, budget (null when not stated). Each item has text, category, quote and a short reason. Output must pass schema validation. | P0 | 9 |
| FR-21 | Ambiguity detection | Rule dictionary detects vague terms (modern, simple, attractive, professional, user-friendly, ASAP, and extended list). Gemini adds context-based ambiguous phrases. Each detection stores term, quote, offset, reason and a suggested concrete question. | P0 | 10 |
| FR-22 | Classification | Every item is assigned exactly one status: Confirmed, Unclear or Missing, using the fixed rules in File 05 Section D. Classification is deterministic in Python after AI extraction. | P0 | 11 |
| FR-23 | Missing information detection | System checks a gap template for the project type (e.g., e-commerce: payment methods, product count, shipping, admin, content owner, deadline). Items absent from the request become Missing with no evidence quote and are labelled "Not mentioned by client". | P0 | 11 |
| FR-24 | Contradiction detection | System finds conflicting pairs (numbers for the same attribute, conflicting dates, opposite statements). Both items are kept, flagged with a shared contradiction group, and shown side by side. System never picks one. | P0 | 11 |
| FR-25 | Evidence verification | For every Confirmed and Unclear item, Python verifies the quote exists in the raw request (whitespace-normalised, case-insensitive). The stored evidence is the exact substring from the original text with start/end offsets. Missing items have `evidence_quote = null`. | P0 | 12 |
| FR-26 | Unverified claim protection | If a quote cannot be verified, the item cannot be Confirmed. It becomes Unclear with a "Needs review — quote not found" flag and the original AI wording is kept in a separate suggestion field. No fabricated evidence is shown. | P0 | 12 |
| FR-27 | Pipeline failure handling | On Gemini error/timeout/rate limit/invalid JSON, the system retries according to File 05 Section I, then saves the Analysis as Failed with a plain message and a Retry button. The request is never lost. | P0 | 9/12 |
| FR-28 | Duplicate removal | The pipeline removes duplicate items and duplicate questions (normalised text match) before saving. Merged items keep all related quotes. | P0 | 12 |

### 3.5 Analysis results

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-29 | Results summary | Top of the results page shows the original request, analysis date and 4 count cards: Confirmed, Unclear, Missing, Questions. A short plain-language sentence explains what the counts mean. | P0 | 13 |
| FR-30 | Grouped results | Requirements appear in tabs/sections: All, Confirmed, Unclear, Missing. Each item shows category icon, text, status badge (icon + label, not colour only) and the quote. | P0 | 13 |
| FR-31 | Evidence display | Clicking "View in request" or hovering/focusing an item highlights the matching phrase in the original request panel and scrolls to it. Missing items show "Not mentioned by client" instead of a quote. | P0 | 13 |
| FR-32 | Vague terms panel | A section lists detected vague words with the phrase, why it is vague, and a suggested question. Terms in the original request are visibly marked. | P0 | 13 |
| FR-33 | Contradictions panel | Conflicting pairs are shown side by side with quotes and a note: "The client said two different things. Ask which one is correct." | P0 | 13 |
| FR-34 | Next step bar | Bottom of the page has one primary button: **View Clarification Questions**. Secondary: **Edit Request** and **Back to Projects**. | P0 | 13 |
| FR-35 | Re-analyse action | On Project Details, user can start a new analysis from the same request (creates new Analysis version). | P1 | 17 |

### 3.6 Clarification questions

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-36 | Generate questions | System creates questions from Unclear items, vague terms, Missing items and Contradictions. Each question references its source item(s) and includes a short "Why this matters" line. | P0 | 14 |
| FR-37 | Prioritisation | Each question gets High, Medium or Low by the rules in File 05 Section G. The list is sorted High → Medium → Low. | P0 | 14 |
| FR-38 | No duplicates, limited count | Duplicate questions are merged. Default view shows all High and Medium, with Low in a collapsed "Nice to ask" group. Copy includes chosen questions. | P0 | 14 |
| FR-39 | Edit and select questions | User can edit question text and tick/untick questions before copying. Edits are saved to the question record and marked as edited by user. | P0 | 14 |
| FR-40 | Copy questions | **Copy Questions** button copies the selected questions as numbered plain text to the clipboard, with a success toast. Fallback if clipboard is blocked: select-all text box. | P0 | 14/18 |
| FR-41 | Question status (MVP-lite) | User can mark a question as "Asked" or "Dismissed". Optional: paste the client's answer (stored as plain text on the question). Answers do not change requirements automatically in the MVP; they are shown in the brief's "Client answers" appendix and as a note under the linked item. | P0 (lite) | 14/15 |
| FR-42 | Re-analysis with answers | User can trigger an update that adds answers as new source text and re-runs the pipeline, creating a new analysis version. | P1 | Post-MVP |
| FR-43 | Next step | Primary button: **Generate Project Brief**. Secondary: **Back to Results**. | P0 | 14 |

### 3.7 Project brief

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-44 | Generate brief | **Generate Project Brief** builds a brief from Confirmed items only, under sections: Project Overview, Goals, Confirmed Requirements, Deliverables, Timeline, Constraints, Responsibilities, Budget (only if stated), and "To be confirmed" list (all Unclear, Missing, contradictions, unanswered questions). If budget was not mentioned, the section says "Not mentioned — to be confirmed" and is never filled with a guess. | P0 | 15 |
| FR-45 | Brief editor | Editable sections with visible labels, character guidance, autosave (debounce 1.5s) and a manual **Save Brief** button. Saving shows "Saved at HH:MM". A warning appears on leaving with unsaved changes. If the save fails, text stays in the editor and an error banner appears. | P0 | 15 |
| FR-46 | TBC marking | Every unresolved item in the brief is shown in the "To be confirmed" section with a TBC badge. Confirmed items cannot be generated from Unclear or Missing items. | P0 | 15 |
| FR-47 | AI vs user content | User edits are marked `edited_by_user` and the brief header shows "Edited by you" vs "AI draft — review before sharing". | P0 | 15 |
| FR-48 | Regenerate warning | If the user regenerates a brief that has edits, a confirmation warns that manual edits will be kept only in the previous version (P1: versions). In MVP the system asks before overwriting. | P0 | 15 |
| FR-49 | Approve brief | User can tick "I have reviewed this brief" and mark it Approved; status badge changes to Approved. Un-ticking is allowed. | P1 | 15/17 |
| FR-50 | Next step | Primary: **Generate Checklist**. Secondary: **Download PDF**. | P0 | 15 |

### 3.8 Deliverables checklist

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-51 | Generate checklist | System creates checklist items from confirmed deliverables and confirmed features (e.g., "Product catalog page"), plus pending items from TBC list labelled "Pending — to confirm". TBC items cannot be ticked as done; they show "Waiting for client". | P0 | 16 |
| FR-52 | Toggle progress | Ticking an item saves at once (JSON request) and updates the progress bar and counts ("4 of 9 done"). On network error, the tick reverts and a toast says "Could not save. Try again." | P0 | 16 |
| FR-53 | Custom items (P1) | User can add, edit, delete and reorder own checklist items. New items have source "user". | P1 | 16 |
| FR-54 | Pending vs done separation | Checklist shows two clear groups: "Work items" and "Pending — waiting for confirmation". Progress counts only work items. | P0 | 16 |

### 3.9 Projects and history

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-55 | My Projects | Lists user's projects newest first with title, client request preview (1 line), status badge (Draft / Analysed / Brief ready / Approved / Archived), updated date. Empty state explains how to start. | P0 | 17 |
| FR-56 | Project Details | One page per project: request text, analysis history (versions with date and counts), links to Results / Questions / Brief / Checklist, and actions: New Analysis, Edit Request, Export PDF, Delete Project. | P0 | 17 |
| FR-57 | Delete project | Delete needs a confirmation dialog that says what will be deleted (analysis, brief, checklist). On confirm, the project and all child records are removed (cascade). | P0 | 17 |
| FR-58 | Saved briefs view | Dashboard/section "Saved Briefs" lists projects that have a brief, with status and export link. | P0 | 17 |
| FR-59 | Search and filter | Filter by status; search by title (case-insensitive). | P1 | 17 |
| FR-60 | Archive project | User can archive/unarchive a project; archived projects are hidden from recent list but kept in My Projects. | P1 | 17 |

### 3.10 Export

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-61 | Copy brief | **Copy Brief** copies the formatted brief text (plain text) to the clipboard and shows a success toast. Works on desktop and mobile browsers; fallback text box if blocked. | P0 | 18 |
| FR-62 | Download PDF | **Download PDF** generates a clean, branded PDF with ReportLab: CLARUS header, project title, date, brief sections, status labels and TBC list. The filename is `clarus-<project-slug>-brief.pdf`. | P0 | 18 |
| FR-63 | PDF failure | If PDF generation fails, show a plain error and suggest Copy Brief as fallback; log details on the server. | P0 | 18 |
| FR-64 | Export checklist | PDF includes an appendix with the checklist (done/not done marks) and generated date. | P1 | 18 |

### 3.11 Help, onboarding and settings

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-65 | Help Centre | Static help page with sections: Getting Started, How analysis works (plain words), What Confirmed / Unclear / Missing mean, FAQ (8–10 questions), Glossary of simple terms, Contact/feedback note. | P0 | 6/21 |
| FR-66 | Tooltips and contextual help | Each status badge, priority label and technical term has a tooltip or "?" popover with one-sentence explanation. | P0 | 21 |
| FR-67 | Settings | Settings page: profile (name, role), password change (P1), delete account (P1), and a note on data use. | P1 | 17 |

### 3.12 Optional professional connection (post-MVP, only if approved)

| ID | Requirement | Expected behaviour | Priority | Phase |
|---|---|---|---|---|
| FR-68 | Opt-in professional profile | A user with a professional role can turn on a public profile: display name, headline, skills (max 10), portfolio URL, contact email, location (optional), "available" toggle. Off by default. | P2, not in MVP | Post-MVP |
| FR-69 | Professional directory | A separate page lists visible opt-in profiles with search by skill. It is linked only from the brief page and footer, outside the 5-step workflow. Empty state explains the list is growing. | P2, not in MVP | Post-MVP |
| FR-70 | Direct contact | Viewer sees a "Contact" button that opens a mail draft to the professional's public email. CLARUS sends nothing itself. No fees, bids, payments or orders. | P2, not in MVP | Post-MVP |

**Functional requirement count:** 70 total: 52 MVP (P0), 12 Important (P1), 6 Future/Deferred (P2, includes FR-68 to FR-70).

---

## 4. Non-functional requirements (Task 07)

Achievable for a student hackathon. Each has a simple check.

| ID | Category | Requirement | Target / Measure | How to check | Phase |
|---|---|---|---|---|---|
| NFR-01 | Performance | Normal pages load fast | Landing and Dashboard: visible content in under 2 seconds on local/demo network (desktop). No page over 3s. | Browser DevTools Network tab on Render demo | 20/21 |
| NFR-02 | Performance | Analysis finishes in a reasonable time | 95% of analyses complete in under 30 seconds; hard timeout at 60 seconds with retry message | Time 10 test requests; log duration | 20 |
| NFR-03 | Concurrency | Handles demo traffic | 20 users at the same time for public demo without errors or data mix-up | 20 parallel requests test (demo day) | 20 |
| NFR-04 | Security | Authentication safety | Passwords hashed with Django's default hasher; no plain-text passwords; login rate-limited (simple attempt counter or Django throttle) | Code review + manual test | 20 |
| NFR-05 | Security | Request forgery and injection | All POST forms have CSRF token; ORM used (no raw SQL); templates escape user text; uploaded content (future) validated | Checklist + manual test | 20 |
| NFR-06 | Security | Secrets and keys | Gemini API key and SECRET_KEY come from environment variables; never in GitHub; no API key in browser code | `git grep` for keys; check `.env.example` only | 3/22 |
| NFR-07 | Security | Object-level access | User A gets 404 for every URL belonging to User B (projects, analyses, briefs, checklist, PDF) | Manual URL test with 2 accounts | 20 |
| NFR-08 | Reliability | AI service failures do not lose work | Request is saved before analysis; max 2 retries on transient error; clear error + Retry; no partial "Completed" analysis | Simulate API failure / wrong key | 20 |
| NFR-09 | Reliability | Intentional failure output | Invalid AI JSON never reaches the database; analysis marked Failed with plain message | Test with mock invalid output | 20 |
| NFR-10 | Usability | First-time user completes the flow | A new tester goes from signup to PDF download without help in under 10 minutes | 3 user tests, note time and stuck points | 20 |
| NFR-11 | Usability | Plain language | UI text is clear to a 12th-grade reader; technical terms have tooltips or are replaced | Read-aloud review of every page | 21 |
| NFR-12 | Accessibility | WCAG 2.1 AA basics | Text contrast ≥ 4.5:1; visible focus ring; full keyboard navigation; form labels and inline errors; status uses icon + text, not colour alone; `prefers-reduced-motion` respected; images have alt text | Manual keyboard walk + contrast checker + axe DevTools | 20/21 |
| NFR-13 | Accessibility | Touch targets | Every interactive control is at least 44×44 px on mobile, with at least 8 px spacing | Mobile DevTools check | 21 |
| NFR-14 | Responsiveness | Works on all sizes | No horizontal scroll from 360 px to 1440 px; layouts at 360, 768, 992, 1280 px tested; tables/cards stack on mobile | Manual resize test on every page | 20/21 |
| NFR-15 | Responsiveness | Bootstrap breakpoints | Use Bootstrap 5 breakpoints (576, 768, 992, 1200, 1400) and a consistent grid | Design/code review | 4+ |
| NFR-16 | Maintainability | Simple modular structure | Separate folders for views, forms, services (pipeline), templates, static. Pipeline functions are pure where possible and unit-testable. No business logic in templates. | Code review | 3–19 |
| NFR-17 | Maintainability | Documentation | README with setup steps, `.env.example`, requirements.txt pinned, phase docs kept updated | Fresh clone test by another member | 23 |
| NFR-18 | Scalability | Ready to grow | Stateless Django app; SQLite in dev and PostgreSQL in prod with the same models; pipeline isolated so a background job can replace sync calls later | Review + deploy test with Postgres | 19/22 |
| NFR-19 | Data privacy | Minimal data to third party | Only the request text (and optional non-identifying project type) is sent to Gemini. No user email/name sent. UI warns: "Do not paste private information such as passwords or bank details." Logs do not contain full request text by default. | Code review + log check | 9/20 |
| NFR-20 | Data privacy | User control of data | Delete account/project removes all related rows; a privacy note explains where data is stored and that Google Gemini processes the request text. | Manual delete test | 20 |
| NFR-21 | Error handling | Human-readable errors | No stack traces, technical codes or raw API errors shown to users. Every error explains what happened and gives a next action. Server logs hold technical details. Custom 404 and 500 pages. | Review error paths with wrong inputs | 20 |
| NFR-22 | Error handling | Forms keep input | On any validation error, user input stays in the field (text area, brief editor) and friendly messages appear near the field | Manual tests | 7/20 |
| NFR-23 | Compatibility | Browsers and devices | Latest 2 versions of Chrome, Edge, Firefox, Safari; Android Chrome and iOS Safari | Quick test matrix | 20 |
| NFR-24 | Availability | Demo availability | App and database available during demo window; Render health check URL responds OK; simple manual backup before demo | Pre-demo checklist | 22 |
| NFR-25 | Observability | Useful logs | Log analysis start/end, duration, token usage estimate, errors with request id. No secrets in logs. | Log review on Render | 20 |
| NFR-26 | Portability | Easy local setup | After clone: create venv, install requirements, copy `.env.example`, migrate, runserver (documented in README) | Fresh setup test | 23 |

---

## 5. Requirement traceability (summary)

| Product area | Features | Requirements |
|---|---|---|
| Accounts | F-01, F-24 | FR-01 to FR-07, FR-67 |
| Dashboard & onboarding | F-02, F-17 | FR-08 to FR-11, FR-65, FR-66 |
| Request input | F-03, F-04, F-18 | FR-12 to FR-17 |
| AI pipeline | F-05 to F-10 | FR-18 to FR-28 |
| Results | F-11 | FR-29 to FR-35 |
| Questions | F-12 | FR-36 to FR-43 |
| Brief | F-13, F-20, F-21 | FR-44 to FR-50 |
| Checklist | F-14, F-22 | FR-51 to FR-54 |
| Projects/history | F-15, F-23 | FR-55 to FR-60 |
| Export | F-16 | FR-61 to FR-64 |
| Professional (deferred) | F-26 | FR-68 to FR-70 |
| Cross-cutting | — | NFR-01 to NFR-26 |
