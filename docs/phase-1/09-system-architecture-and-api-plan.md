# CLARUS — System Architecture and API Endpoint Plan

**Deliverables:** 18. System Architecture Diagram, 19. API Endpoint Plan
**Phase 1 Tasks:** 13, 14
**Note:** Design only. No APIs or code are written in Phase 1.

---

## 1. System architecture (Task 13)

### 1.1 Architecture style

Simple **monolithic Django application** with a clean internal service layer. One deployable web service, one database, one external AI API.

```mermaid
flowchart TB
    subgraph User[User Device]
        BR[Browser<br/>HTML5 + CSS3 + Bootstrap 5 + JS]
    end

    subgraph Render[Render Web Service]
        subgraph Django[Django Project: clarus]
            URL[URLs + Middleware<br/>CSRF, sessions, auth]
            VIEW[Views + Django Forms<br/>HTML pages + small JSON endpoints]
            TPL[Templates<br/>Bootstrap 5, base + partials]
            AUTH[Django Auth<br/>login, signup, ownership checks]
            subgraph Services[Service Layer - no HTML logic]
                PRE[Preprocessor<br/>Python + spaCy]
                AI[Gemini Client<br/>prompt + JSON call + retries]
                VAL[Validator<br/>Pydantic + evidence check]
                RULE[Rule Engine<br/>ambiguity, classification, gaps, contradictions]
                QG[Question Generator<br/>priority + dedupe]
                BG[Brief + Checklist Builder]
                PDF[ReportLab PDF Builder]
                DBG[Logging + timing]
            end
            ORM[Django ORM]
            STAT[Static files<br/>WhiteNoise: CSS, JS, icons]
        end
    end

    subgraph Data[Data Store]
        DB[(SQLite dev<br/>PostgreSQL production)]
    end

    subgraph Google[External Service]
        GEM[Google Gemini API<br/>structured JSON output]
    end

    BR <-->|HTTPS<br/>forms + fetch JSON| URL
    URL --> VIEW
    VIEW --> TPL
    VIEW --> AUTH
    AUTH --> ORM
    VIEW --> Services
    PRE --> RULE
    Services --> VAL
    Services --> GEM
    VAL --> ORM
    VIEW --> PDF
    ORM <--> DB
    VIEW --> STAT
```

### 1.2 Component responsibilities

| Layer | Component | Responsibility | Must NOT do |
|---|---|---|---|
| Frontend | Templates + Bootstrap + vanilla JS | Render pages, forms, results, editor; small fetch calls for autosave/toggle/copy; validation hints | No business logic, no API keys, no trusted status decisions |
| Web | URLs, middleware, views, forms | Route requests, auth, ownership checks, CSRF, call services, return HTML or JSON, friendly errors | No prompt strings inline; no direct Gemini calls |
| Auth | Django auth + permissions helper | Sessions, password hashing, login/logout, `get_object_or_404` scoped by `user=request.user` | No role-based secrecy (roles change labels only) |
| Services | Pipeline modules (`analysis/services/`) | Pure-ish functions: preprocess, extract, validate, classify, verify, gaps, contradictions, questions, brief, checklist; raise typed errors | No HTTP request objects; no template rendering |
| Integrations | Gemini client wrapper | Build prompt, send request, parse, timeout, retry/backoff, map errors to domain errors | No database writes; no user data beyond request text |
| Data | Django ORM + models | Save/query records with constraints, cascades, indexes | No network calls |
| Export | ReportLab builder | Build brief PDF from stored brief data | No AI calls |
| Static | WhiteNoise | Serve CSS, JS, icons, fonts (in production) | — |
| Infra | Render + env vars | Hosting, HTTPS, PostgreSQL, secrets, logging | — |

### 1.3 Request-response flow — main use case (run analysis)

```mermaid
sequenceDiagram
    actor U as User
    participant B as Browser (Bootstrap/JS)
    participant V as Django View
    participant DB as Database
    participant S as Pipeline Service
    participant P as spaCy Preprocessor
    participant G as Gemini API
    participant V2 as Pydantic + Evidence Verifier

    U->>B: Paste request, click Analyse Request
    B->>V: POST /projects/new/ (CSRF token, raw_text, title, type)
    V->>V: Validate form (30–5000 chars), login + ownership
    V->>DB: Save Project + ClientRequest v1 (Draft)
    V-->>B: Show loading screen (analysis id / pending page)
    B->>V: POST /projects/<id>/analyse/ (fetch JSON)
    V->>DB: Create Analysis (status=pending)
    V->>S: run_analysis(client_request_id)
    S->>P: clean, split sentences, tokens, entities, offsets
    P-->>S: sentences + entities + offset map
    S->>G: Prompt + request text + sentence list + JSON schema
    alt Gemini OK and JSON valid
        G-->>S: Structured JSON (items, quotes, vague terms, candidates, notes)
    else Timeout / 429 / 5xx / invalid JSON
        S->>G: Retry / repair (max 2 attempts)
        G-->>S: Still failing
        S-->>V: raise AnalysisError(code)
        V->>DB: Update Analysis status=failed, error_code
        V-->>B: JSON error + plain message
        B-->>U: "We could not finish the analysis. Your request is saved." + Try Again
    end
    S->>V2: Validate schema (Pydantic)
    S->>V2: Verify quotes against raw text, compute offsets
    S->>S: Ambiguity rules + classification + gap templates + contradictions
    S->>S: Questions (priority + dedupe), Brief draft, Checklist draft
    S->>DB: Save Requirements, Contradictions, Questions, Brief, Checklist, Analysis=completed, counts
    V->>DB: Update Project status=analysed
    V-->>B: JSON {ok: true, redirect_url: /projects/<id>/analysis/<aid>/}
    B-->>U: Redirect to Analysis Results
```

### 1.4 Other key flows

| Action | Method + URL | Server work | Response |
|---|---|---|---|
| Signup | POST `/accounts/signup/` | Form validation → create User + UserProfile → login → redirect | 302 Dashboard |
| Load Results | GET `/projects/<id>/analysis/<aid>/` | Ownership check → fetch analysis + requirements + contradictions + questions counts | HTML page |
| Edit question | POST `/questions/<qid>/edit/` (fetch) | Ownership via question.project.user → validate text → save → `user_edited=True` | JSON |
| Toggle question status/answer | POST `/questions/<qid>/status/` or `/answer/` | Validate choice / length → save | JSON |
| Generate brief | POST `/projects/<id>/brief/generate/` | Build content from Confirmed + TBC → new version (or update draft) | 302 or JSON redirect to editor |
| Autosave brief | POST `/projects/<id>/brief/save/` (fetch) | Validate sizes → update content, `is_edited=True` → update timestamp | JSON `{ok, saved_at}` |
| Toggle checklist | POST `/checklist/<item_id>/toggle/` (fetch) | Ownership → block pending items → toggle → update progress counts | JSON `{ok, is_done, progress}` |
| Download PDF | GET `/projects/<id>/brief/pdf/` | Ownership → load active brief → ReportLab → `FileResponse` | `application/pdf` |
| Delete project | POST `/projects/<id>/delete/` | Ownership → confirm → cascade delete | 302 My Projects |

### 1.5 Error handling boundaries

| Layer | Error type | Handling |
|---|---|---|
| Form | Validation error | Re-render form with inline errors, input kept, HTTP 400 (or 200) |
| View | Not logged in | Redirect to login with `next` |
| View | Not owner / missing object | 404 page |
| Service | `ValidationError` (bad AI JSON after repair) | Mark analysis failed (`invalid_json`), user message + Retry |
| Service | `UpstreamError` (timeout/429/5xx/auth) | Mark analysis failed with mapped `error_code`, user message + Retry |
| Service | Unexpected exception | Log with stack trace and request id; mark failed (`internal_error`); generic friendly message; 500 page for page loads |
| Browser | Network error in fetch | Toast/inline message, revert optimistic control, keep text |
| PDF | Build error | Inline error + suggest Copy Brief; log details |

### 1.6 Deployment architecture (Phase 22 preview)

```mermaid
flowchart LR
    USER[User Browser] -->|HTTPS| RENDER[Render Web Service<br/>Gunicorn + Django<br/>Environment variables:<br/>SECRET_KEY, GEMINI_API_KEY,<br/>GEMINI_MODEL, DATABASE_URL,<br/>DEBUG=False, ALLOWED_HOSTS]
    RENDER -->|WhiteNoise| STATIC[Static files<br/>CSS / JS / icons / fonts]
    RENDER -->|DATABASE_URL| PG[(Render PostgreSQL)]
    RENDER -->|HTTPS API call| GEM[Google Gemini API]
    RENDER --> LOGS[Render Logs]
```

- **Dev:** SQLite, Django `runserver`, `.env` file (not committed), `DEBUG=True`.
- **Prod:** PostgreSQL, `DEBUG=False`, `SECRET_KEY` and `GEMINI_API_KEY` in Render env vars, HTTPS only, secure cookies, `ALLOWED_HOSTS` set, WhiteNoise static, `collectstatic` in build, migrations in deploy/release step.
- **Secrets:** `.env.example` lists names only. `.env` in `.gitignore`. If a key leaks, rotate it at once.
- **Background jobs:** none in the MVP (D-13). The service layer is isolated so a task queue can be added later without rewriting views.

---

## 2. API endpoint plan (Task 14)

### 2.1 Conventions

| Topic | Rule |
|---|---|
| Style | Mostly server-rendered HTML pages (Django forms). Small JSON endpoints only for in-page actions (autosave, toggle, edit, copy, status). |
| Base prefix | Pages at root; no `/api/v1/` needed for MVP. JSON endpoints return JSON with `Content-Type: application/json`. |
| Auth | Session cookie. HTML pages: redirect (302) to login when not logged in. JSON endpoints: HTTP 401 with JSON error. |
| Ownership | Every project-scoped URL checks the logged-in user owns the project; else 404. |
| CSRF | Every POST requires Django CSRF token (`X-CSRFToken` header for fetch). |
| Methods | POST for state changes (no PUT/PATCH/DELETE in the MVP for simplicity; Django-friendly). |
| Input format | Forms: `application/x-www-form-urlencoded` / multipart. JSON endpoints: JSON body (or form fields). |
| Output JSON success | `{"ok": true, "data": {...}}` |
| Output JSON error | `{"ok": false, "error": {"code": "short_code", "message": "Plain English message", "fields": {...}}}` |
| Status codes | 200 OK · 201 Created (JSON) · 302 redirect (HTML form success) · 400 validation · 401 not logged in (JSON) · 404 not found/not owner · 409 conflict (stale state) · 429 throttled · 500/502 server/upstream error (API never exposes raw details) |
| Auth column below | "Public" = anyone; "User" = logged in; "Owner" = logged in and owns the project/object |

### 2.2 Authentication endpoints

| Method | URL | Purpose | Input | Output | Auth |
|---|---|---|---|---|---|
| GET | `/accounts/signup/` | Show signup form (with role step) | — | HTML form | Public |
| POST | `/accounts/signup/` | Create account and role, log in | name, email, password, password_confirm, role | 302 → `/dashboard/` or 200 form with errors | Public |
| GET | `/accounts/login/` | Show login form | Optional `next` query | HTML | Public |
| POST | `/accounts/login/` | Authenticate | email, password, next (hidden) | 302 → dashboard/next or form error | Public |
| POST | `/accounts/logout/` | End session | CSRF only | 302 → `/` | User |
| GET | `/accounts/role/` | Optional standalone role step (if signup is split) | — | HTML role cards | Public (during signup) |
| POST | `/accounts/role/` | Save role during signup | role | 302 → dashboard | Public (pending signup) |
| GET | `/accounts/password-reset/` | Optional P1 password reset request page | — | HTML | Public |

### 2.3 Dashboard and help

| Method | URL | Purpose | Input | Output | Auth |
|---|---|---|---|---|---|
| GET | `/` | Landing page (+ sample demo) | — | HTML | Public |
| GET | `/dashboard/` | Role dashboard (counts, recent projects, onboarding card) | — | HTML | User |
| POST | `/dashboard/onboarding/dismiss/` | Hide Getting Started card | CSRF | JSON (or 302) | User |
| GET | `/help/` | Help Centre | Optional `#anchor` | HTML | Public |

### 2.4 Projects and requests

| Method | URL | Purpose | Input | Output | Auth |
|---|---|---|---|---|---|
| GET | `/projects/` | My Projects list (P1: `q`, `status` query) | — | HTML | User |
| GET | `/projects/new/` | Show New Analysis form (role-aware labels) | — | HTML | User |
| POST | `/projects/new/` | Create project + request v1 | title (optional), project_type, raw_text, input_mode | 302 → loading/analysis page or form errors | User |
| GET | `/projects/<int:project_id>/` | Project Details + analysis history | — | HTML | Owner |
| GET | `/projects/<int:project_id>/edit-request/` | Show edit request form | — | HTML | Owner |
| POST | `/projects/<int:project_id>/requests/` | Save new ClientRequest version (and optionally start analysis) | raw_text, project_type | 302 → new analysis loading or project page | Owner |
| POST | `/projects/<int:project_id>/delete/` | Delete project and children (confirm in UI) | confirm (e.g., title or "yes") | 302 → `/projects/` | Owner |
| POST | `/projects/<int:project_id>/archive/` | Archive / unarchive project (P1) | archived (bool) | JSON or 302 | Owner |
| POST | `/projects/<int:project_id>/analyse/` | Start a new analysis from latest request (or given request_id) | request_id (optional) | JSON `{analysis_id, status}` or redirect | Owner |

### 2.5 Analysis and results

| Method | URL | Purpose | Input | Output | Auth |
|---|---|---|---|---|---|
| GET | `/projects/<int:project_id>/analysis/<int:analysis_id>/` | Analysis Results page | — | HTML (or redirect to Project Details if wrong project) | Owner |
| GET | `/projects/<int:project_id>/analysis/latest/` | Redirect to latest analysis results | — | 302 | Owner |
| GET | `/analyses/<int:analysis_id>/status/` | Poll status if async (optional; useful for loading screen) | — | JSON `{status, counts?, redirect_url?, error?}` | Owner (via project) |
| POST | `/analyses/<int:analysis_id>/retry/` | Retry failed analysis (creates a new Analysis from same request) | CSRF | JSON `{analysis_id}` or 302 | Owner |
| GET | `/requirements/<int:requirement_id>/source/` | Optional JSON: offsets and quote for highlight | — | JSON `{quote, start, end, sentence_id}` | Owner |

### 2.6 Clarification questions

| Method | URL | Purpose | Input | Output | Auth |
|---|---|---|---|---|---|
| GET | `/projects/<int:project_id>/questions/` | Questions page (latest completed analysis or `?analysis=`) | optional analysis id | HTML | Owner |
| POST | `/projects/<int:project_id>/questions/generate/` | Regenerate questions for latest analysis (optional; MVP generates with analysis) | analysis_id | JSON or 302 | Owner |
| POST | `/questions/<int:question_id>/edit/` | Save edited question text | text | JSON `{ok, question}` | Owner |
| POST | `/questions/<int:question_id>/status/` | Mark asked / dismissed / open | status | JSON `{ok, status}` | Owner |
| POST | `/questions/<int:question_id>/answer/` | Save client answer text | answer_text | JSON `{ok, saved_at}` | Owner |
| POST | `/projects/<int:project_id>/questions/restore/` | Restore dismissed questions | analysis_id | JSON or 302 | Owner |

### 2.7 Project brief

| Method | URL | Purpose | Input | Output | Auth |
|---|---|---|---|---|---|
| GET | `/projects/<int:project_id>/brief/` | Brief Editor page (latest version) | optional `?version=` | HTML | Owner |
| POST | `/projects/<int:project_id>/brief/generate/` | Generate brief from latest completed analysis | confirm_overwrite (if edited) | 302 → brief editor or JSON | Owner |
| POST | `/projects/<int:project_id>/brief/save/` | Save edits (autosave + manual) | content (sections), version | JSON `{ok, saved_at, version}` | Owner |
| POST | `/projects/<int:project_id>/brief/approve/` | Approve / unapprove brief (P1) | approved (bool) | JSON or 302 | Owner |
| GET | `/projects/<int:project_id>/brief/versions/` | Brief version list (P1) | — | HTML or JSON | Owner |
| GET | `/projects/<int:project_id>/brief/copy/` | Optional server copy text (fallback if JS blocked) | — | `text/plain` | Owner |

**Note:** Copy to clipboard is done in the browser (Clipboard API) from the rendered brief text. No server endpoint is required for the normal path.

### 2.8 Deliverables checklist

| Method | URL | Purpose | Input | Output | Auth |
|---|---|---|---|---|---|
| GET | `/projects/<int:project_id>/checklist/` | Checklist page | — | HTML | Owner |
| POST | `/projects/<int:project_id>/checklist/generate/` | Generate checklist from active brief | brief_id (optional) | 302 → checklist or JSON | Owner |
| POST | `/checklist/<int:item_id>/toggle/` | Tick / untick a work item | is_done (bool, optional) | JSON `{ok, is_done, progress: {done, total, percent}}` | Owner |
| POST | `/checklist/<int:item_id>/edit/` | Edit item title (P1) | title | JSON `{ok}` | Owner |
| POST | `/checklist/<int:item_id>/delete/` | Delete custom item (P1) | — | JSON `{ok, progress}` | Owner |
| POST | `/projects/<int:project_id>/checklist/items/` | Add custom item (P1) | title | JSON `{ok, item}` | Owner |
| POST | `/projects/<int:project_id>/checklist/reorder/` | Save new order (P1) | order (list of ids) | JSON `{ok}` | Owner |

### 2.9 Export

| Method | URL | Purpose | Input | Output | Auth |
|---|---|---|---|---|---|
| GET | `/projects/<int:project_id>/brief/pdf/` | Download brief PDF | optional `version` | `application/pdf` attachment (`clarus-<slug>-brief.pdf`) | Owner |
| GET | `/projects/<int:project_id>/checklist/pdf/` | Download checklist PDF (P1) | optional | `application/pdf` | Owner |

### 2.10 Profile and settings

| Method | URL | Purpose | Input | Output | Auth |
|---|---|---|---|---|---|
| GET | `/profile/` | Profile page | — | HTML | User |
| POST | `/profile/` | Save display name / role | display_name, role | 302 → profile + toast | User |
| GET | `/settings/` | Settings page | — | HTML | User |
| POST | `/settings/` | Save basic settings | preferences (MVP: minimal) | 302 → settings | User |
| POST | `/settings/password/` | Change password (P1) | current_password, new_password, confirm | 302 or form errors | User |
| POST | `/settings/delete-account/` | Delete account and all data | confirm_email | 302 → landing + message | User |

### 2.11 Project history and search (P1)

| Method | URL | Purpose | Input | Output | Auth |
|---|---|---|---|---|---|
| GET | `/projects/?q=<text>&status=<status>` | Filter/search My Projects | query params | HTML (filtered) | User |
| GET | `/projects/<int:project_id>/history/` | Analysis history with counts | — | HTML fragment or JSON | Owner |
| GET | `/briefs/` | Saved Briefs list | — | HTML | User |

### 2.12 Optional professional discovery (post-MVP — only if D-07 approved)

| Method | URL | Purpose | Input | Output | Auth |
|---|---|---|---|---|---|
| GET | `/professionals/` | Directory list (only visible profiles) | optional `skill` query | HTML | Public |
| GET | `/professionals/<int:profile_id>/` | Profile detail (visible only) | — | HTML | Public |
| GET | `/profile/professional/` | Edit own professional profile | — | HTML | User |
| POST | `/profile/professional/` | Save profile and visibility toggle | headline, skills, portfolio_url, contact_email, location, is_visible | 302 → profile | User |

**Excluded endpoints (by design):** bids, orders, checkout, payments, commissions, messaging/chat, reviews, ratings, admin tender tools. CLARUS does not include them.

### 2.13 Endpoint summary count

| Group | Endpoints | MVP? |
|---|---|---|
| Authentication | 8 (1 optional P1) | Yes |
| Dashboard / help / landing | 4 | Yes |
| Projects / requests | 9 (archive P1) | Yes |
| Analysis / results | 5 | Yes |
| Questions | 7 | Yes |
| Brief | 6 (versions/approve P1) | Yes |
| Checklist | 7 (4 P1) | Yes |
| Export | 2 (1 P1) | Yes |
| Profile / settings | 6 (1 P1) | Yes |
| History / search | 3 (all P1) | P1 |
| Professional directory | 4 | Post-MVP |
| **Total** | **61 planned endpoints** | MVP ≈ 40 |

### 2.14 API security checklist

- [ ] Every state-changing endpoint is POST + CSRF protected
- [ ] Every project/object lookup is scoped to `request.user` (JSON and HTML)
- [ ] All inputs validated server-side (lengths, enums, ownership)
- [ ] JSON endpoints return 401 JSON (not a login redirect page)
- [ ] Autosave/toggle endpoints reject values for objects the user does not own
- [ ] No raw exception text or stack trace in any HTTP response
- [ ] PDF endpoint requires ownership (no public guessable URLs)
- [ ] Rate limit on login and analysis start (simple throttle/counter)
- [ ] Gemini key used only on the server
