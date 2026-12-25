# CLARUS — Project Overview and Problem Definition

**Deliverable:** 1. Project Overview Document, 3. Problem Definition
**Phase 1 Task:** 01

---

## 1. Project overview

| Item | Detail |
|---|---|
| Project name | CLARUS |
| Tagline | Clarity. |
| Product type | AI-powered Project Requirement Analysis and Clarification Platform (web app) |
| Main users | Freelancers, independent developers, small development teams, agencies, and clients |
| Core promise | Turn a vague client request into a clear, evidence-backed project brief before work starts |
| Platform | Web (responsive on desktop, tablet and mobile) |
| Tech stack | HTML5, CSS3, Bootstrap 5, JavaScript, Python, Django, spaCy, Gemini API, Pydantic, SQLite (dev) / PostgreSQL (production), ReportLab, Render |
| Project type | Student hackathon project (4 team members) |
| Scope shape | Simple monolithic Django app, modular internal services |

**One-sentence pitch:** Paste a client's message. CLARUS shows what is confirmed, what is unclear and what is missing, quotes the client's own words as proof, and turns it into an editable project brief.

---

## 2. Problem definition

### 2.1 Problem statement

Freelancers and small software teams often receive project requests as informal messages through WhatsApp, email, social media or calls. These messages are written for speed, not for precision. They contain incomplete features, vague words like "modern" and "ASAP", missing deliverables, unclear deadlines and unclear responsibilities. Developers then fill the gaps with assumptions. Those assumptions become the plan, and the plan later fails or changes.

**The problem:** There is no simple, low-cost step between "client sends an unstructured message" and "team starts work". So the team builds on guesses, not on confirmed facts.

### 2.2 Background

- Small projects usually skip a formal requirements phase. Tools for requirements management (Jama Connect, IBM DOORS) target large, regulated engineering programs and need training and setup.
- Clients often do not know what information a developer needs. They describe the result ("a modern website with payment") but not scope, content, deadline, budget or responsibilities.
- Marketplaces like Fiverr and Upwork help clients find and hire freelancers, but they do not check that the request itself is clear. Upwork's own help pages place responsibility for "negotiating scope [and] communicating needs" on the client.
- AI tools can draft documents, but an AI draft can invent facts. If a vague input becomes a confident-looking brief, the problem gets worse, not better. Notion's own AI help page warns that AI output can be incorrect.

### 2.3 Causes of client-developer misunderstandings

| Cause | What it looks like in a real message | Who loses |
|---|---|---|
| Vague adjectives | "modern", "simple", "professional", "attractive" | Developer builds the wrong style |
| No measurable deadline | "ASAP", "soon", "by next month" | Late delivery, stress |
| Hidden missing scope | No mention of hosting, content, admin panel, testing | Unpriced work, rework |
| Unclear deliverables | "I need an e-commerce website" (no pages, products, payment methods) | Dispute over what is included |
| Contradictions | "5 pages" then later "8 pages" | Scope confusion |
| Unclear responsibilities | No one knows who writes content, buys domain or tests | Delays |
| Different mental pictures | Client imagines a marketplace; developer imagines a simple catalog | Big rework |
| Channel noise | Many short messages spread across apps | Lost details |

### 2.4 Effects of incomplete requirements

| Effect | Explanation |
|---|---|
| Rework | Work is rebuilt when the client's real need appears later |
| Wasted time | Hours go into features that were never agreed |
| Higher cost | Each change adds unpaid or disputed work |
| Client dissatisfaction | The client says "this is not what I wanted" |
| Delays | Changes push back the schedule and other projects |
| Disagreements | No written proof of what the client said |
| Demotivation | Freelancers lose confidence in pricing and planning |

**Research evidence (real sources, see File 02 for links):**

- PMI (2014): 37% of respondents named inaccurate requirements gathering as a primary cause of project failure. The same report links poor requirements management to about 5.1% of project spending wasted.
- PMI (2018): 52% of projects in the prior 12 months experienced scope creep or uncontrolled scope changes.
- One peer-reviewed case study (2012) recorded 282 requirements changes in a 16-month software project; changes cost more than 50% of the final project effort. This is one case, not an average.

### 2.5 Existing manual approaches and limitations

| Current approach | How it works | Limitation |
|---|---|---|
| Chat questions | Developer asks a few questions in WhatsApp | Inconsistent, no checklist, easy to skip topics |
| A written quote or proposal | Developer lists scope in the proposal | Written after guessing. Assumptions are not marked. |
| A template (Word/Notion form) | Client fills a long form | Clients abandon long forms. No check for vague words. |
| A meeting or call | Discovery call with notes | Time-consuming, notes are unstructured, no evidence trail |
| Large requirements tools (Jama, DOORS) | Formal requirement authoring | Too heavy and expensive for a small freelance project |
| Asking an AI chatbot | Paste request, get text | Output may invent facts, no status labels, no proof from source |

**Limitation shared by all:** none of these gives a fast, structured result that separates what the client actually said from what is still unknown, with the client's own words as proof.

### 2.6 Proposed solution

CLARUS adds one simple step: **the clarity step**. The user pastes the client request. CLARUS runs an intelligence pipeline and returns:

1. **Confirmed requirements** — clearly stated by the client, with the exact supporting quote.
2. **Unclear requirements** — mentioned, but vague or incomplete, with the quote.
3. **Missing information** — important items that a project of this type usually needs, with no evidence claim.
4. **Vague terminology** — words like "modern", "simple" or "ASAP", shown in context.
5. **Contradictions** — conflicts in the message, both sides kept, none hidden.
6. **Prioritised clarification questions** — High / Medium / Low, ready to send to the client.
7. **Editable project brief** — confirmed facts only, with "To be confirmed" for open items.
8. **Deliverables checklist** — a task list with progress tracking and pending items.

**Hard rule:** CLARUS never shows an assumption as a confirmed requirement.

### 2.7 People and their main job in CLARUS

| User | Main job | Result they get |
|---|---|---|
| Freelancer / developer | Paste a client message and understand it before replying | Questions to ask the client + a clear brief to agree on |
| Small team / agency | Turn an incoming request into an aligned scope | Shared brief, checklist, saved history |
| Client with an idea | Describe the project and see what is still missing | A clearer brief to share with any developer |

---

## 3. Project objectives

### 3.1 SMART objectives (for the hackathon period)

| # | Objective | Measure of success |
|---|---|---|
| O-01 | Extract requirements from a client message with evidence | 100% of Confirmed and Unclear items carry a quote that exists word-for-word in the source |
| O-02 | Classify information into Confirmed, Unclear, Missing | Every extracted item has exactly one status; manual review of 10 test requests matches team judgment on at least 80% of items |
| O-03 | Detect vague terms | The 6 required terms (modern, simple, attractive, professional, user-friendly, ASAP) plus the extended list are detected in test requests |
| O-04 | Flag contradictions | Test message with "5 pages … 8 pages" shows both statements as a contradiction and does not pick one |
| O-05 | Generate useful questions | At least 3 prioritised, non-duplicate questions for every test request |
| O-06 | Generate an editable brief with TBC fields | Brief shows only Confirmed items as agreed; all unresolved items say "To be confirmed" |
| O-07 | Provide a complete workflow | One tester can go from signup to PDF download without help in under 10 minutes |
| O-08 | Deliver a responsive dark UI | Works at 360px, 768px and 1280px widths; keyboard navigable; visible focus |
| O-09 | Deploy a working demo | Live on Render with PostgreSQL; a sample project is available |

### 3.2 Learning objectives

- Apply a complete SDLC (planning → design → build → test → deploy → document).
- Use Django templates, forms, authentication and ORM with PostgreSQL.
- Build a safe AI pipeline: prompt design, structured JSON, validation, evidence checking.
- Use spaCy for sentence and token processing.
- Use Git and GitHub as a team.

---

## 4. Vision and mission

**Vision:** A world where no software project starts on a guess. Every small project begins with clarity, shared facts and honest open questions.

**Mission:** Give freelancers, small teams and clients an easy, affordable tool that turns messy project messages into evidence-backed briefs, while keeping humans in control of every decision.

**Values (from the 7 product principles):**

| Principle | How CLARUS shows it |
|---|---|
| No assumptions | Only quoted, verified facts can be Confirmed. Unknowns are labelled Missing or TBC. |
| Evidence-based analysis | Every Confirmed/Unclear item links to its original phrase. |
| Human control | Brief is editable; user reviews and approves; nothing is sent to the client automatically. |
| Zero-confusion UX | One primary action per page, stepper, samples, help centre, plain words. |
| Simplicity | One workflow, small sidebar, no crowded menus. |
| Transparency | Client facts and AI suggestions look different (labels, "AI" tag, TBC). |
| Beginner-friendly | Plain-English labels, tooltips, examples, no technical jargon. |

---

## 5. Expected project outcomes

| Outcome | Who benefits | How we see it |
|---|---|---|
| A live web app (MVP) | All users | Deployed URL on Render with demo login |
| Clearer project starts | Freelancers, teams | Brief agreed before work begins |
| Fewer blind spots | Freelancers, clients | Missing items found early through questions |
| Faster estimating | Freelancers, agencies | Confirmed scope list ready to price |
| Audit trail of client words | Both sides | Every requirement shows its source sentence |
| A reusable learning project | Team | Clean repo, README, architecture diagram, demo video, PPT |
| A foundation for future growth | Product | Optional opt-in professional directory later, if approved |

---

## 6. Scope boundaries

### In scope (MVP, confirmed + recommended)
- User accounts (signup, login, logout, role selection).
- Dashboard, project creation, client request input.
- AI analysis pipeline with evidence verification and contradiction flags.
- Analysis results page, clarification questions, editable brief, checklist.
- Project history, saved briefs, PDF export, copy.
- Help centre, sample project, getting-started guidance.
- Dark responsive UI.

### Out of scope (explicitly excluded)
- Bidding, proposals with prices, commission, payments, escrow.
- Order management, contracts or dispute handling.
- Chat or messaging between clients and professionals.
- Marketplace-style ratings and reviews.
- Mobile apps.
- Real-time multi-user editing.
- Automatic sending of messages or emails to clients.
- Languages other than English (MVP).
- Advanced admin analytics or billing.

### Deferred (optional, post-MVP, only if approved)
- **Professional discovery / connection (D-07):** a simple opt-in directory. A professional can turn on a public profile with headline, skills, portfolio link and contact email. Users can browse and contact them directly. CLARUS takes no fee, has no bidding, no payments and no order management. It is kept separate from the analysis workflow: a single "Find a professional" link, visible only when the feature is switched on, and never in the main 5-step workflow. **Why deferred:** it adds new profiles, privacy and moderation work that does not strengthen the core requirement-analysis value in a hackathon timeline. Recommended as Phase 2 (post-MVP) work.

---

## 7. Assumptions and constraints

| Type | Item |
|---|---|
| Constraint | 4 team members, hackathon timeline, limited time for API cost and testing |
| Constraint | Must use Django templates + Bootstrap 5 (no React/Next.js) |
| Constraint | Must follow the 23-phase roadmap |
| Assumption | Users can paste the client message as text; screenshots, voice notes and PDFs are future features |
| Assumption | Gemini API is available on the chosen plan during development and demo |
| Assumption | Requests are in English and no longer than about 5,000 characters in the MVP |
| Assumption | The tool gives decision support, not legal advice or a contract |
| Dependency | Gemini API key, GitHub organisation, Render account, PostgreSQL instance, Figma account |
