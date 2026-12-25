# CLARUS — User Personas and User Journeys

**Deliverables:** 5. User Personas, 6. Client User Journey, 7. Freelancer User Journey, 8. Complete User Workflow Diagram
**Phase 1 Tasks:** 03, 04

---

## 1. Target audience

| Audience | Who | Why they matter |
|---|---|---|
| **Primary** | Freelance web developers, independent developers, small dev teams (2–10 people), small agencies | They feel the cost of unclear requirements directly. They control the project and can use CLARUS every week. |
| **Secondary** | Clients with a project idea who have never written a software brief | They need help knowing what a developer needs. They use the tool less often, so the journey must be very simple. |
| **Tertiary (later)** | Students and mentors, hackathon judges | Not paying users; useful for feedback and demo. |

---

## 2. User personas

### Persona 1 — Hamza, Freelance Web Developer

| Field | Detail |
|---|---|
| Name / Age | Hamza, 23 |
| Role | Solo freelance web developer (3 months experience) |
| Background | Final-year CS student in Lahore. Takes small business projects from WhatsApp, Instagram and referrals. Builds with WordPress, HTML/Bootstrap and a bit of Django. Works evenings. |
| Goals | Take more projects, price them correctly, finish on time, avoid unpaid rework, look professional to clients. |
| Problems | Client messages are one line: "Need a modern online store, add payments, urgent." Hamza writes a question list from memory and forgets things. Later the client says "you didn't include a product search". He works extra hours for free. |
| Expectations | Fast tool. No long setup. Plain English. A question list he can paste into WhatsApp. A clear brief he can send to the client. |
| Technical knowledge | Good with web basics. Will read a results page, but not a requirements manual. |
| How CLARUS helps | Paste the message; get Confirmed / Unclear / Missing results; send 5–8 prioritised questions; turn confirmed items into a brief and checklist; save it for the project. |

> "I don't need a big management system. I just want to know what to ask before I give a price."

### Persona 2 — Sana and Bilal, Small Software Development Team

| Field | Detail |
|---|---|
| Name / Age | Sana, 26 (project lead) and Bilal, 24 (backend dev) |
| Role | Small team of 4 developers, mostly remote |
| Background | Two years of client work for local startups. Team uses Trello and Google Docs. They often receive requirements in different formats from different people. |
| Goals | Agree scope with the client quickly, avoid team confusion, produce consistent proposals, keep a written record. |
| Problems | Two team members interpret the same message differently. Scope changes appear later with no trace of what was agreed. Writing a brief for each project takes hours. |
| Expectations | A shared, editable brief. Clear labels that separate client facts from AI suggestions. Export to PDF to attach to a proposal. History of past projects. |
| Technical knowledge | High for development tools. Unlikely to use a heavy requirements tool like DOORS. |
| How CLARUS helps | The brief can be reviewed and edited by the team and approved. The checklist gives pending items. History keeps each client's analysis. |

> "The client said 'admin panel' at the start. Now they mean three different admin roles. We need to catch that on day one."

### Persona 3 — Ayesha, Software Development Agency

| Field | Detail |
|---|---|
| Name / Age | Ayesha, 34 |
| Role | Operations manager at a 12-person agency |
| Background | Manages 6–10 projects at the same time. Account managers handle clients. She reviews proposals and risk. |
| Goals | Standardise intake across account managers, reduce mid-project disputes, improve estimates, protect profit. |
| Problems | Every account manager collects requirements differently. Some projects start with one call and no notes. Rework and disputes cost margin. |
| Expectations | A repeatable process, clear status badges, PDF briefs, a record of open decisions. Not another marketplace or payment platform. |
| Technical knowledge | Moderate. Uses web dashboards daily. |
| How CLARUS helps | A simple tool for intake staff to run before quoting. The PDF brief attaches to the proposal. The "To be confirmed" list protects the agency from hidden scope. |

> "I don't want to lose a week explaining a new enterprise tool. I want our account managers to run a 5-minute check."

### Persona 4 — Mr. Tariq, Client with a Project Idea

| Field | Detail |
|---|---|
| Name / Age | Tariq, 41 |
| Role | Owner of a small clothing business (clothing brand with 2 stores and Instagram sales) |
| Background | Wants a website to sell clothes online. Not technical. Describes his idea in everyday words. |
| Goals | Get a good website that sells, at a fair price, without being cheated or delayed. |
| Problems | Does not know what to include in a project request. Says "modern" and "ASAP" because he has no better words. When developers ask questions, he gets confused about why it matters. |
| Expectations | Simple questions in plain language. No technical terms. A clear list of what he still needs to decide. Confidence that the developer understood him. |
| Technical knowledge | Low. Uses WhatsApp and Instagram. |
| How CLARUS helps | Chooses "I'm a client". Sees a short, guided form with examples. Gets a beginner-friendly result: "Here is what you clearly said / What is still unclear / What you need to decide". He can share the brief with any developer. |

> "I just want a nice website that sells my clothes. Why do developers keep asking me about 'hosting' and 'CMS'?"

---

## 3. Journey A — Freelancer / Professional

**Goal:** From a pasted client request to a saved, editable brief and checklist, with questions to ask the client.

### 3.1 Step table

| # | Step | User action | System action | Required input | Expected output | Possible error | Next recommended action |
|---|---|---|---|---|---|---|---|
| A1 | Landing Page | Reads hero, "How it works", sees example | Loads landing page, loads sample preview | None | Clear message of what CLARUS does and who it is for | Page fails to load | Click **Get Started** |
| A2 | Sign Up / Login | Creates account or logs in; picks role "Freelancer" | Validates form, hashes password, creates user + profile, logs in | Name, email, password (role on signup or first login) | Account created; redirect to Dashboard | Email already used; weak password; wrong credentials | Continue to Dashboard |
| A3 | Dashboard | Sees summary cards and "Start New Analysis" | Shows project counts, recent projects, empty state with sample option | None | Clear starting point, one main button | No projects yet (empty state with guidance) | Click **Start New Analysis** |
| A4 | New Analysis | Picks project type (optional), pastes client request, optionally titles project | Validates length (30–5000 chars), checks not empty, optional "use sample" fill | Request text (and project title/type optional) | Request accepted; analyse button enabled | Too short, too long, empty, network error | Click **Analyse Request** |
| A5 | AI Analysis | Waits on loading screen | Runs pipeline: clean → extract → detect ambiguity → classify → verify evidence → find missing → check contradictions. Saves results. | Saved ClientRequest | Analysis record saved as Completed, or failed with plain message | Gemini timeout, rate limit, invalid JSON, API error | Review results, or **Retry** if failed |
| A6 | Analysis Results | Reads status summary across confirmed, unclear, missing, vague words, contradictions | Shows original request + grouped requirements; each Confirmed/Unclear item shows quote; vague terms highlighted | Analysis record | Clear picture of what is known and unknown | No items found; verification warnings | Review questions: click **View Questions** |
| A7 | Clarification Questions | Reads questions by priority; edits wording; copies list to send to client | Shows prioritised questions linked to items; copy to clipboard | None (optional edit) | 5–10 prioritised questions ready to send | No questions generated (rare, if all confirmed) | Copy questions, then click **Generate Project Brief** |
| A8 | Project Brief | Reviews generated brief; edits sections; approves | Generates brief from Confirmed items only; puts open items under "To be confirmed"; saves edits | Optional edits; approve checkbox | Editable approved brief with TBC list | Save failed (error banner, keeps text) | Click **Generate Checklist** or **Download PDF** |
| A9 | Deliverables Checklist | Ticks off items, adds or removes items, tracks progress | Generates checklist from confirmed deliverables/features + TBC pending items; saves progress | Toggling items / new item text | Checklist with progress bar and pending list | Item not saved (restore state) | Save / Export, or go to **My Projects** |
| A10 | Save / Export | Downloads PDF, copies brief, or leaves; project stays in history | Builds PDF with ReportLab, returns file; stores project and brief | None | PDF file, copied text, project saved | PDF build error (plain message + retry) | Back to Dashboard or open **My Projects** |

### 3.2 Journey A diagram

```mermaid
flowchart LR
    A1[Landing Page] --> A2[Sign Up / Login]
    A2 --> A3[Dashboard]
    A3 --> A4[New Analysis: paste request]
    A4 --> A5{AI Analysis}
    A5 -- success --> A6[Review Results]
    A5 -- failure --> A4R[Friendly error + Retry]
    A4R --> A5
    A6 --> A7[Clarification Questions]
    A7 --> A8[Project Brief Editor]
    A8 --> A9[Deliverables Checklist]
    A9 --> A10[Save / Copy / PDF Export]
    A10 --> A11[My Projects / Dashboard]
```

### 3.3 Journey A error and recovery rules

| Error | What the user sees | Recovery |
|---|---|---|
| Request too short (under 30 chars) | Inline message under the text area: "Add a little more detail. The request must be at least 30 characters." | Text is kept; user types more |
| Request too long (over 5,000 chars) | Character counter turns red, button disabled, message with current count | User shortens text; text kept |
| Gemini fails after retries | "We could not finish the analysis. Your request is saved." with **Try Again** button | Retry uses the saved request; no re-typing |
| Network lost | Banner: "Connection lost. Check your internet." | Retry button; unsaved editor text kept in browser local storage for brief editor |
| Verification warning | Small amber note on the item: "Quote not found in original request — needs your review" | Item is not shown as Confirmed; user can edit or ask the question |
| No evidence found at all | Empty state: "We could not find clear requirements. Try adding more detail or check the original request." | Link back to edit request |

---

## 4. Journey B — Client

**Goal:** A non-technical client describes an idea in plain words, understands what is clear and what is missing, and gets a simple brief. No freelance marketplace steps. No bidding, no payments.

**Design choice (D-08):** The client journey uses the **same engine and the same result pages**, with slightly different labels ("Your request", "What you need to decide") and a guided input form. This keeps the client journey short and reduces development work.

### 4.1 Step table

| # | Step | User action | System action | Required input | Expected output | Possible error | Next recommended action |
|---|---|---|---|---|---|---|---|
| B1 | Landing Page | Reads the hero; sees "I have a project idea" option | Loads landing page | None | Understands CLARUS helps them describe their project clearly | Page fails | Click **I'm a Client** (or **Get Started**) |
| B2 | Understand CLARUS | Reads a short 3-step explainer in plain words ("1. Describe your idea. 2. See what is missing. 3. Get a clear brief.") | Shows client-focused explainer and a sample result | None | Confidence to start | Confusion (tooltips and examples in plain words) | Click **Start My Project Brief** |
| B3 | Sign up / choose client option | Creates account (or logs in) and confirms role "Client" | Creates client account and profile | Name, email, password | Account created; Client Dashboard | Email exists; weak password | Click **Describe My Project** |
| B4 | Enter project details | Fills the guided form: project title, what they want to build (large text box), optional: must-have features, deadline, budget | Validates text (30–5000 chars); offers examples and prompts; accepts free text only (no jargon required) | Plain description (+ optional fields) | Request saved | Empty/too short | Click **Analyse My Requirements** |
| B5 | Analyse project requirements | Waits on loading screen with friendly text ("Reading your request…") | Runs the same pipeline: extract, classify, verify evidence, find missing items, contradictions | Saved ClientRequest | Saved analysis | API error (saved request + Retry) | Review results |
| B6 | Review missing information | Sees "What you clearly said", "What is unclear", "What is missing", "Questions to answer" | Shows results with client-friendly labels; no AI jargon; quotes from their text | None | Understands what to decide next | Overwhelm: grouped cards with counts, plain labels | Read questions; click **Answer These Questions** |
| B7 | Clarify requirements | Reads prioritised questions and writes answers, or marks "I will decide later" | Saves answers on the question (post-MVP: re-analysis uses answers). MVP: answers are saved and shown to the user to include in the brief. | Text answers (optional) | Saved answers; "To be confirmed" stays for unanswered items | No answers given | Click **Generate My Project Brief** |
| B8 | Generate project brief | Reviews the brief; edits text if wanted; approves | Builds brief: confirmed items as agreed, open items as "To be confirmed" | Optional edits | Simple brief they can share with any developer | Save error | Click **Download PDF** or **Find a Professional** (only if optional feature is enabled) |
| B9 | Explore professional connection (optional, post-MVP) | If the "Find a professional" feature is switched on, opens a simple opt-in list and contacts someone directly | Shows opt-in professional profiles | None | A list of profiles with contact details | No professionals listed (empty state: "No professionals have listed themselves yet. You can still share your brief with any developer.") | Copy or download the brief to share |

### 4.2 Journey B diagram

```mermaid
flowchart LR
    B1[Landing Page] --> B2[Client: Understand CLARUS]
    B2 --> B3[Sign Up / Choose Client]
    B3 --> B4[Describe Project - guided form]
    B4 --> B5{Analyse Requirements}
    B5 -- success --> B6[Review Results: clear / unclear / missing]
    B5 -- failure --> B5R[Retry - request saved]
    B5R --> B5
    B6 --> B7[Answer clarifying questions]
    B7 --> B8[Generate + Review Project Brief]
    B8 --> B9[Download / Copy Brief]
    B9 -. optional, post-MVP .-> B10[Find a Professional]
```

### 4.3 Keeping the client journey simple (rules)

1. The client never sees terms like "tokenisation", "JSON", "Pydantic" or "evidence verification". They see "Your words as proof".
2. The guided form has **one required field** (describe your project). Optional fields (must-have features, deadline, budget) are short and easy.
3. On the results page, statuses use icons plus text plus plain labels: Confirmed = "You clearly said this"; Unclear = "We need more detail"; Missing = "Not mentioned yet".
4. The client sees the questions as "Things to decide or tell your developer".
5. The client journey has **no** hiring, bidding, contracts or payment step. Professional connection, if enabled later, is one optional button at the end.
6. Every page has one primary button, and the stepper shows where the client is.

---

## 5. Complete user workflow diagram (both roles)

```mermaid
flowchart TD
    Start((Visitor arrives)) --> Landing[Landing Page]
    Landing --> GetStarted{Get Started}
    Landing --> Login[Login]
    GetStarted --> Role{Role selected}
    Role -- Freelancer / Team / Agency --> Signup[Sign Up]
    Role -- Client --> Signup
    Login --> HasAccount{Has account?}
    HasAccount -- No --> Signup
    HasAccount -- Yes --> Dash[Role Dashboard]
    Signup --> Dash
    Dash --> New[New Analysis]
    Dash --> Projects[My Projects]
    Dash --> Help[Help Centre]
    New --> Input[Paste Client Request / Guided Client Form]
    Input --> Validate{Valid? 30-5000 chars}
    Validate -- No --> Input
    Validate -- Yes --> Pipeline[AI Pipeline: Preprocess > Extract > Ambiguity > Classify > Verify Evidence > Missing > Contradictions]
    Pipeline --> |API/AI failure| Fail[Saved Request + Retry]
    Fail --> Pipeline
    Pipeline --> Results[Analysis Results Dashboard]
    Results --> Questions[Clarification Questions]
    Questions --> Brief[Project Brief Editor]
    Brief --> Checklist[Deliverables Checklist]
    Brief --> Export[Copy / Download PDF]
    Checklist --> Projects
    Projects --> Details[Project Details + History]
    Details --> Results
    Projects --> Profile[Profile / Settings]
    Landing -. optional, post-MVP .-> FindPro[Professional Directory]
```

**Workflow notes:**

| Element | Rule |
|---|---|
| One engine | Both roles run the same pipeline and see the same results page with role-specific labels. |
| Stepper | 5 steps shown after a project exists: Request → Analysis → Questions → Brief → Checklist. Completed steps can be clicked; future steps are locked until previous data exists. |
| Save points | Request saved on submit; analysis saved on completion; brief edits saved on save button and autosave (debounced); checklist toggles saved at once. |
| Returning users | Dashboard and My Projects show status badges: Draft, Analysed, Brief ready, Archived. Clicking opens Project Details, then any step. |
| Never block the user | If AI analysis fails, the request is saved and the user can retry. If the brief save fails, text stays in the editor. |

---

## 6. Jobs-to-be-done summary

| When… | I want to… | So I can… |
|---|---|---|
| A client sends me a long, messy message | see what is clear and what is missing | ask the right questions before I price the work |
| The client's message has words like "modern" and "ASAP" | know exactly which words are vague and why | turn them into measurable questions |
| The client says two different things | see both statements clearly flagged | ask them to pick one instead of guessing |
| Everything is agreed | get a clean brief and a checklist | start work with confidence and a record |
| I am a client with an idea | describe it simply and learn what I forgot | share a clear brief with any developer |
