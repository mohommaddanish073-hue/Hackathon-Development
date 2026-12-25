# CLARUS — Database Design and ER Diagram

**Deliverables:** 13. Database Schema, 14. ER Diagram
**Phase 1 Task:** 09
**Note:** This is a design plan only. No Django models exist yet.

---

## 1. Design conventions

| Convention | Rule |
|---|---|
| Database | SQLite for development, PostgreSQL for production. Same models work on both (no Postgres-only fields). |
| Primary keys | Django default `id` (BigAutoField / auto-increment integer) |
| Foreign key naming | Field name uses `<model>_id` in the database (e.g., `project_id`), object name `project` in code |
| Django user | Built-in `auth.User`. Recommendation D-14: store the email (lowercase) in `username`, so login by email works without a custom user model. A `UserProfile` holds CLARUS-specific fields. |
| Timestamps | `created_at` (auto now on create), `updated_at` (auto now on update) where changes happen |
| Text limits | Short fields get `CharField` with max length (limits count in characters) |
| JSON | `JSONField` for lists/objects (supported on SQLite 3.9+ and PostgreSQL) |
| Deleting | Delete a user → projects deleted → all children deleted (`on_delete = CASCADE`). Optional references use `SET_NULL`. |
| Choices | Stored as short lowercase strings, validated in forms and Pydantic |
| Table names | Django defaults: `clarus_userprofile` → app name + model lowercase (e.g., `core_project`, `core_analysis`) |

---

## 2. Model list

| # | Model | Purpose | MVP? |
|---|---|---|---|
| 1 | User (Django built-in) | Account + authentication | Yes |
| 2 | UserProfile | Role and display name | Yes |
| 3 | Project | A client project container | Yes |
| 4 | ClientRequest | Original client text (versioned) | Yes |
| 5 | Analysis | One run of the AI pipeline on one request | Yes |
| 6 | Requirement | One extracted item with status and evidence | Yes |
| 7 | Contradiction | Link between two conflicting requirements | Yes |
| 8 | ClarificationQuestion | Prioritised question generated from findings | Yes |
| 9 | QuestionRequirement (junction) | Which requirements a question is about | Yes |
| 10 | ProjectBrief | Editable brief for a project (versioned) | Yes |
| 11 | ChecklistItem | Work item or pending TBC item | Yes |
| 12 | ProfessionalProfile | Optional public opt-in profile | **No — post-MVP, only if D-07 approved** |

---

## 3. Models in detail

### 3.1 User (Django built-in `auth.User`)

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | Primary key | User ID |
| username | CharField(150) | Unique (stores lowercase email per D-14) | Login name |
| email | EmailField | Unique enforced by signup form | Contact / login |
| password | CharField(128) | Hashed by Django | Authentication |
| first_name | CharField(150) | Optional | Display name (or use profile) |
| is_active | BooleanField | Default true | Disable account |
| is_staff / is_superuser | BooleanField | Default false | Django admin only |
| date_joined | DateTimeField | — | Account age |

### 3.2 UserProfile

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | — | — |
| user_id | OneToOneField → User | Unique, CASCADE | One profile per user |
| role | CharField(20) | Choices: `freelancer`, `client`, `team`, `agency`; default `freelancer` | Controls labels and guidance |
| display_name | CharField(80) | Optional | Shown in UI |
| created_at | DateTimeField | — | — |
| updated_at | DateTimeField | — | — |

### 3.3 Project

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | — | — |
| user_id | ForeignKey → User | CASCADE, indexed | Owner (all access checks use this) |
| title | CharField(150) | Max 150 characters | Project name; auto-generated from request if empty |
| project_type | CharField(20) | Choices: `web_app`, `ecommerce`, `mobile`, `other`, `unsure`; default `unsure` | Hints gap template; optional |
| status | CharField(20) | Choices: `draft`, `analysed`, `brief_ready`, `approved`, `archived`; default `draft` | Project list badge |
| created_at | DateTimeField | Auto now add | — |
| updated_at | DateTimeField | Auto now | Sorted "recent projects" |

**Indexes:** `(user_id, updated_at)` for dashboard and My Projects. **Status rules:** `draft` after creation; `analysed` after a successful analysis; `brief_ready` after a brief is generated; `approved` after user approves; `archived` set manually.

### 3.4 ClientRequest

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | — | — |
| project_id | ForeignKey → Project | CASCADE, indexed | Parent project |
| version | PositiveIntegerField | Unique together with project_id | Request version: 1, 2, 3 … |
| raw_text | TextField | 30–5,000 characters (form validation) | Original client text, never edited |
| char_count | PositiveIntegerField | Filled on save | Quick display and size checks |
| input_mode | CharField(20) | Choices: `paste`, `sample`, `guided_form`; default `paste` | How the request was entered |
| created_at | DateTimeField | Auto now add | — |

**Rules:** every analysis belongs to exactly one request version. When the user edits the request, a new row with `version + 1` is created. Raw text is never modified.

### 3.5 Analysis

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | — | — |
| client_request_id | ForeignKey → ClientRequest | CASCADE, indexed | Text that was analysed |
| project_id | ForeignKey → Project | CASCADE, indexed (denormalised for fast project history) | History listing |
| status | CharField(20) | Choices: `pending`, `completed`, `failed`; default `pending` | Pipeline result |
| model_name | CharField(60) | Optional, e.g., from env setting | Reproducibility |
| prompt_version | CharField(20) | Optional, e.g., `extract-v1` | Prompt tracking |
| duration_ms | PositiveIntegerField | Nullable | Performance tracking |
| counts JSON: confirmed/unclear/missing/contradictions/questions | JSONField | Default empty object | Cached counts for cards (or computed on the fly) |
| error_code | CharField(40) | Nullable | e.g., `rate_limit`, `invalid_json` |
| error_message | CharField(300) | Nullable | Store a short plain message; never displayed raw to users |
| raw_ai_output | JSONField | Nullable, only on success (debug) | Review AI output; not shown in UI |
| created_at | DateTimeField | Auto now add | — |
| completed_at | DateTimeField | Nullable | Set when completed or failed |

**Rules:** only one `completed` analysis is "current" (the latest completed analysis for the project). Failed analysis versions stay in history so the project details page can show them.

### 3.6 Requirement

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | — | — |
| analysis_id | ForeignKey → Analysis | CASCADE, indexed | Owning analysis |
| category | CharField(20) | Choices: `project_type`, `feature`, `deliverable`, `constraint`, `date`, `responsibility`, `budget`, `other` | Grouping on results page |
| text | CharField(300) | Required, not blank | Neutral short statement |
| reason | CharField(300) | Optional | Why the AI extracted it ("short reason") |
| status | CharField(20) | Choices: `confirmed`, `unclear`, `missing`; indexed | Final status (set in Python) |
| source | CharField(20) | Choices: `client_extraction`, `gap_template`, `ai_gap`; default `client_extraction` | Where the item came from |
| evidence_quote | TextField | Nullable | Exact original substring |
| evidence_start | PositiveIntegerField | Nullable | Start offset in ClientRequest.raw_text |
| evidence_end | PositiveIntegerField | Nullable | End offset |
| sentence_id | CharField(8) | Nullable | e.g., `S2` |
| evidence_status | CharField(20) | Choices: `verified`, `candidate`, `none`; default `none` | Result of Stage E |
| evidence_note | CharField(200) | Nullable | e.g., "AI wording kept as suggestion; quote not found" |
| ai_suggestion_text | CharField(300) | Nullable | Original AI wording when evidence is unverified |
| ambiguity_terms | JSONField | Default list `[]` | Terms found in this item, e.g., `["ASAP"]` |
| flags | JSONField | Default list `[]` | e.g., `["quote_not_found"]`, `["incomplete_detail"]` |
| missing_detail | CharField(120) | Nullable | e.g., "payment methods" |
| display_order | PositiveIntegerField | Default 0 | Stable ordering |
| created_at | DateTimeField | Auto now add | — |

**Data rules (enforced in the service layer and tests):**

1. `status = missing` → `evidence_quote`, `evidence_start`, `evidence_end` are `NULL`, `evidence_status = none`, `source` is a gap type.
2. `status = confirmed` → `evidence_status = verified`, quote not null, offsets valid, `ambiguity_terms` empty, not in any contradiction.
3. `status = unclear` → either a verified evidence quote (with ambiguity/incomplete/contradiction flag) or `evidence_status` in `candidate`/`none` with `quote_not_found` flag.
4. `evidence_start < evidence_end` and `raw_text[start:end] == evidence_quote` (checked on save in tests).

### 3.7 Contradiction

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | — | — |
| analysis_id | ForeignKey → Analysis | CASCADE, indexed | Owning analysis |
| requirement_a_id | ForeignKey → Requirement | CASCADE | First statement |
| requirement_b_id | ForeignKey → Requirement | CASCADE | Second statement |
| reason | CharField(250) | Required | Short reason (e.g., "Page count differs: 5 vs 8") |
| created_at | DateTimeField | Auto now add | — |

**Rules:** both requirements must belong to the same analysis and be different rows. Both linked requirements are forced to `status = unclear`. One High-priority question is generated per contradiction.

### 3.8 ClarificationQuestion

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | — | — |
| project_id | ForeignKey → Project | CASCADE, indexed | Project |
| analysis_id | ForeignKey → Analysis | CASCADE, indexed | Analysis that produced it |
| text | CharField(350) | Required, not blank | The question |
| priority | CharField(10) | Choices: `high`, `medium`, `low`; indexed | Sorting and filters |
| category | CharField(20) | Same set as Requirement category + `scope`, `money`, `quality` | Topic |
| why_it_matters | CharField(220) | Optional | Short explanation shown under the question |
| source_type | CharField(20) | Choices: `unclear`, `missing`, `contradiction`, `ambiguity` | Where it came from |
| contradiction_id | ForeignKey → Contradiction | Nullable, SET_NULL | Links a contradiction question |
| status | CharField(12) | Choices: `open`, `asked`, `dismissed`, `answered`; default `open` | User progress |
| answer_text | TextField | Nullable (max 2,000 chars) | Client answer recorded by user |
| is_ai_generated | BooleanField | Default true | Transparency |
| user_edited | BooleanField | Default false | Marked after edit |
| display_order | PositiveIntegerField | Default 0 | Stable order |
| created_at | DateTimeField | Auto now add | — |
| updated_at | DateTimeField | Auto now | — |

### 3.9 QuestionRequirement (junction table)

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | — | — |
| question_id | ForeignKey → ClarificationQuestion | CASCADE | — |
| requirement_id | ForeignKey → Requirement | CASCADE | Linked finding |
| — | Unique together | (question_id, requirement_id) | No duplicate links |

Implemented as a Django `ManyToManyField` on ClarificationQuestion with an explicit through model (so the table is clear and can grow later).

### 3.10 ProjectBrief

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | — | — |
| project_id | ForeignKey → Project | CASCADE, indexed | Project |
| analysis_id | ForeignKey → Analysis | Nullable, SET_NULL | Analysis used for generation |
| version | PositiveIntegerField | Default 1; unique together with project_id | Brief version history |
| content | JSONField | Required | Structured brief sections (see below) |
| status | CharField(12) | Choices: `draft`, `approved`; default `draft` | Approval state |
| is_edited | BooleanField | Default false | True after any user edit |
| generated_at | DateTimeField | Auto now add | — |
| approved_at | DateTimeField | Nullable | — |
| updated_at | DateTimeField | Auto now | — |

**`content` JSON structure:**

```json
{
  "overview": "string",
  "goals": ["string"],
  "confirmed_requirements": [
    {"text": "E-commerce website", "category": "feature", "quote": "e-commerce website", "requirement_id": 12}
  ],
  "deliverables": ["string"],
  "timeline": "To be confirmed",
  "constraints": ["string"],
  "responsibilities": ["string"],
  "budget": "Not mentioned — to be confirmed",
  "tbc": [
    {"title": "Exact delivery date", "reason": "Client said ASAP with no date", "requirement_id": 15}
  ],
  "client_answers": [
    {"question": "string", "answer": "string"}
  ]
}
```

**Rules:** only Confirmed requirements go into `confirmed_requirements`. `tbc` holds every unresolved item. The active brief for a project is the latest version. Regenerating creates a new version row and never deletes old rows (history).

### 3.11 ChecklistItem

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | — | — |
| project_id | ForeignKey → Project | CASCADE, indexed | Project |
| brief_id | ForeignKey → ProjectBrief | Nullable, SET_NULL | Brief used to generate it |
| requirement_id | ForeignKey → Requirement | Nullable, SET_NULL | Source finding |
| title | CharField(250) | Required | Checklist text |
| item_group | CharField(10) | Choices: `work`, `pending`; default `work`, indexed | Pending TBC items cannot be ticked |
| source | CharField(20) | Choices: `deliverable`, `feature`, `date`, `tbc`, `user` | Origin |
| is_done | BooleanField | Default false | Progress |
| display_order | PositiveIntegerField | Default 0 | Reordering (P1) |
| created_at | DateTimeField | Auto now add | — |
| completed_at | DateTimeField | Nullable | Set when ticked |

**Rules:** progress counts only `item_group = work` items. `pending` items cannot have `is_done = true` (blocked at the API level).

### 3.12 ProfessionalProfile (post-MVP — only if D-07 approved)

| Field | Type | Constraints | Purpose |
|---|---|---|---|
| id | AutoField (PK) | — | — |
| user_id | OneToOneField → User | CASCADE | One profile per user |
| headline | CharField(120) | Required when visible | Short professional title |
| skills | JSONField | List of up to 10 strings | Search/filter |
| portfolio_url | URLField | Nullable | Work link |
| contact_email | EmailField | Required when visible | Public contact email |
| location | CharField(80) | Nullable | Optional |
| is_visible | BooleanField | Default false | Opt-in switch |
| created_at | DateTimeField | Auto now add | — |
| updated_at | DateTimeField | Auto now | — |

**Rules:** hidden by default. No pricing, bidding, reviews, ratings, payments or order fields. Contact is by email only.

---

## 4. Relationships

| Relationship | Type | On delete |
|---|---|---|
| User → UserProfile | 1 : 1 | CASCADE |
| User → Project | 1 : many | CASCADE |
| User → ProfessionalProfile | 1 : 1 (post-MVP) | CASCADE |
| Project → ClientRequest | 1 : many (versions) | CASCADE |
| Project → Analysis | 1 : many (history) | CASCADE |
| ClientRequest → Analysis | 1 : many (retries/versions) | CASCADE |
| Analysis → Requirement | 1 : many | CASCADE |
| Analysis → Contradiction | 1 : many | CASCADE |
| Requirement → Contradiction | many : many through two FKs (pair) | CASCADE |
| Analysis → ClarificationQuestion | 1 : many | CASCADE |
| ClarificationQuestion ↔ Requirement | many : many (through QuestionRequirement) | CASCADE |
| Project → ProjectBrief | 1 : many (versions) | CASCADE |
| Analysis → ProjectBrief | 1 : many, nullable link | SET_NULL |
| Project → ChecklistItem | 1 : many | CASCADE |
| ProjectBrief → ChecklistItem | 1 : many, nullable | SET_NULL |
| Requirement → ChecklistItem | 1 : many, nullable | SET_NULL |
| Contradiction → ClarificationQuestion | 1 : many, nullable | SET_NULL |

---

## 5. ER diagram

```mermaid
erDiagram
    USER ||--|| USERPROFILE : "has"
    USER ||--o{ PROJECT : "owns"
    USER ||--o| PROFESSIONALPROFILE : "may list (post-MVP)"
    PROJECT ||--o{ CLIENTREQUEST : "has versions"
    PROJECT ||--o{ ANALYSIS : "has history"
    CLIENTREQUEST ||--o{ ANALYSIS : "analysed by"
    ANALYSIS ||--o{ REQUIREMENT : "produces"
    ANALYSIS ||--o{ CONTRADICTION : "flags"
    REQUIREMENT ||--o{ CONTRADICTION : "side A / side B"
    ANALYSIS ||--o{ CLARIFICATIONQUESTION : "generates"
    CLARIFICATIONQUESTION ||--o{ QUESTIONREQUIREMENT : "links"
    REQUIREMENT ||--o{ QUESTIONREQUIREMENT : "is linked"
    PROJECT ||--o{ PROJECTBRIEF : "has versions"
    ANALYSIS ||--o{ PROJECTBRIEF : "source of"
    PROJECT ||--o{ CHECKLISTITEM : "tracks"
    PROJECTBRIEF ||--o{ CHECKLISTITEM : "sources"
    REQUIREMENT ||--o{ CHECKLISTITEM : "sources"
    CONTRADICTION ||--o{ CLARIFICATIONQUESTION : "drives"

    USER {
        int id PK
        string username UK "email"
        string email
        string password
        datetime date_joined
    }
    USERPROFILE {
        int id PK
        int user_id FK
        string role "freelancer|client|team|agency"
        string display_name
    }
    PROJECT {
        int id PK
        int user_id FK
        string title
        string project_type
        string status
        datetime updated_at
    }
    CLIENTREQUEST {
        int id PK
        int project_id FK
        int version
        text raw_text
        int char_count
        string input_mode
    }
    ANALYSIS {
        int id PK
        int client_request_id FK
        int project_id FK
        string status "pending|completed|failed"
        json counts
        string model_name
        string prompt_version
        int duration_ms
        string error_code
        datetime completed_at
    }
    REQUIREMENT {
        int id PK
        int analysis_id FK
        string category
        string text
        string status "confirmed|unclear|missing"
        string source
        text evidence_quote "nullable"
        int evidence_start "nullable"
        int evidence_end "nullable"
        string sentence_id
        string evidence_status "verified|candidate|none"
        json ambiguity_terms
        json flags
        string missing_detail
    }
    CONTRADICTION {
        int id PK
        int analysis_id FK
        int requirement_a_id FK
        int requirement_b_id FK
        string reason
    }
    CLARIFICATIONQUESTION {
        int id PK
        int project_id FK
        int analysis_id FK
        int contradiction_id FK "nullable"
        string text
        string priority "high|medium|low"
        string category
        string why_it_matters
        string source_type
        string status "open|asked|dismissed|answered"
        text answer_text "nullable"
    }
    QUESTIONREQUIREMENT {
        int id PK
        int question_id FK
        int requirement_id FK
    }
    PROJECTBRIEF {
        int id PK
        int project_id FK
        int analysis_id FK "nullable"
        int version
        json content
        string status "draft|approved"
        bool is_edited
    }
    CHECKLISTITEM {
        int id PK
        int project_id FK
        int brief_id FK "nullable"
        int requirement_id FK "nullable"
        string title
        string item_group "work|pending"
        string source
        bool is_done
        int display_order
    }
    PROFESSIONALPROFILE {
        int id PK
        int user_id FK
        string headline
        json skills
        string portfolio_url
        string contact_email
        bool is_visible
    }
```

---

## 6. Indexes and constraints summary

| Table | Index / constraint | Reason |
|---|---|---|
| Project | `(user_id, updated_at)` | Dashboard recent list, My Projects sort |
| ClientRequest | unique `(project_id, version)` | One row per version |
| Analysis | `(project_id, created_at)`, `(client_request_id)` | Project history, latest analysis |
| Requirement | `(analysis_id, status)` | Grouped results page |
| ClarificationQuestion | `(analysis_id, priority)`, unique `(analysis_id, text)`? | Sorting; see note on duplicates below |
| QuestionRequirement | unique `(question_id, requirement_id)` | No repeated link |
| ProjectBrief | unique `(project_id, version)` | Brief versions |
| ChecklistItem | `(project_id, item_group, display_order)` | Fast checklist grouping |
| ProfessionalProfile | `is_visible` | Directory listing (post-MVP) |

**Duplicate questions:** de-duplication is done by normalised key in the service (not a raw unique on text, because two users can edit text later). The `(analysis_id, text)` unique constraint is optional; the pipeline already removes duplicates.

---

## 7. Data lifecycle and privacy

| Event | Effect |
|---|---|
| New analysis run | New Analysis row + children; previous rows stay for history |
| User edits request | New ClientRequest version; old analysis remains linked to old text |
| Brief regenerated | New ProjectBrief version; old versions kept |
| Delete project | Cascade removes requests, analyses, requirements, contradictions, questions, links, briefs, checklist items |
| Delete account | Cascade removes everything, including ProfessionalProfile (post-MVP) |
| Data sent to Gemini | Only the request text + optional project type hint + sentence list. No user name, email, ID or password |
| Raw AI output | Stored on success only for debugging. Exclude from any public/export endpoint |
| Backups (production) | Manual `pg_dump` before demo; Render Postgres plan backups if available |

---

## 8. Example data flow (sample project)

After the sample request is analysed, the database holds:

| Table | Example rows |
|---|---|
| User | hamza@example.com |
| UserProfile | role = freelancer |
| Project | "E-commerce website for clothing business", type ecommerce, status analysed |
| ClientRequest | version 1, the 100-character sample text |
| Analysis | status completed, counts `{confirmed: 2, unclear: 2, missing: 6, contradictions: 0, questions: 9}` |
| Requirement | Confirmed: "E-commerce website" (quote "e-commerce website", offsets 21–39) · Confirmed: "Clothing business domain" (quote "for my clothing business") · Unclear: "Payment options" (flag `incomplete_detail`, missing_detail "payment methods") · Unclear: "Complete ASAP" (ambiguity `["ASAP"]`) · Missing: product count, shipping, admin panel, content owner, customer accounts, exact deadline |
| ClarificationQuestion | 9 rows: 4 High, 4 Medium, 1 Low |
| QuestionRequirement | e.g., payment question linked to the "Payment options" requirement |
| ProjectBrief | version 1, draft, confirmed requirements = 2, TBC list = 8+ |
| ChecklistItem | work: build core website, launch plan; pending: payment methods, product count, content owner, … |
