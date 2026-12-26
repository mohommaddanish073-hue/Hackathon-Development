# BriefReady

BriefReady turns a client's vague message into a clear project brief without presenting guesses as facts.

Paste one client request. BriefReady separates what is **Confirmed**, **Unclear** and **Missing**, proves each point with the client's own words, prepares short questions to send the client, records who gave each answer, and builds an editable brief you can copy or download as a PDF.

## What was built

- **Landing page** (`/`): header, hero with the document illustration, features, How it works (Paste, Review, Clarify, Export), a static before-and-after example, About and FAQ.
- **Dashboard** (`/dashboard/`): dark "New Brief" card, five recent briefs with state, date, score and open-point count.
- **New Brief** (`/briefs/new/`): client request (10–5,000 characters, live counter), optional title, project type (auto-detect plus seven types), up to five reference links (`http`/`https` only, with short note), "Try an example", privacy note, loading state, Cancel confirmation. On any failure all typed values stay on screen.
- **Analysis pipeline**: spaCy blank English pipeline (sentences, vague words, dates, amounts) → Gemini with the Section 8.2 system instruction → Pydantic validation (max 40 points) → quote verification with start/end positions → cleaning (duplicates merged, Missing has no value or quote, unverified "confirmed" becomes Unclear) → one transaction. If Gemini fails, rule findings show in an **Incomplete analysis** panel with **Retry**; nothing is saved and no score is given.
- **Review** (`/briefs/<id>/review/`): request with highlighted quotes, point list grouped Confirmed / Unclear / Missing / Not applicable, filter tabs, score ring, per-point details (value, status, reason, evidence, history), **Clarify**/**Add** buttons, inline edit (with "The client confirmed this value"), **Not applicable** with undo, **Remove** with confirmation, **Add point**, question list with add, edit, move up/down and remove, **Copy Questions**, **Edit request** with reanalysis warning (old data stays until the new analysis succeeds), **Export PDF**, **Open Editor**. Changes save immediately and show "All changes saved".
- **Evidence Tracker**: selecting a point highlights its quote in the request and scrolls to it. A client answer shows "Client's later answer", the text and the date.
- **Clarification** (`/briefs/<id>/clarify/?point=<id>`): one open point per step ("2 of 6"), the client's quote or "The client did not mention this.", why it matters, suggested question with **Copy Question**, 2–4 choice cards (label, description, "Suggestion:" effect), **Explain these**, **My own answer**, **Add reference link** with "What do you like about it?", "Who gave this answer?" with no default, **Save answer**, **Skip for now**, Back/Next and a summary that lists what remains with **Open Editor** and **Back to Review**.
- **Status rules**: client answer → Confirmed; user suggestion → Unclear (proposed); suggestion on a Missing point counts 0; client agreement on a proposal → Confirmed with source "client"; removing an answer or proposal restores the previous status. A point never returns to Confirmed without a verified quote or a client answer.
- **Score** (server-side): 100 × earned ÷ applicable, rounded half up; Confirmed 1, Unclear 0.5, Missing 0, Not applicable excluded; bands 0–49 Low, 50–74 Fair, 75–100 Good; "Not rated" when nothing applies.
- **Editor** (`/briefs/<id>/edit/`): all 13 sections in order, "To be confirmed" for empty sections, deliverables checklist with "Done when", editable sections, custom sections, add/remove items, collapsed read-only request, **Save Brief**, **Copy Brief**, **Copy Client Questions**, **Export PDF**, **Review Requirements**, unsaved marker and leave warning. Sections you edit are never overwritten; when the review changes they show "Review has changed" with **Use latest**.
- **My Briefs** (`/briefs/`): search by title, newest first, Open, Rename, Duplicate ("Copy of …"), Delete with confirmation, browser-tie note.
- **Help** (`/help/`): the three statuses, proposals, the score, privacy and failure behaviour.
- **PDF**: A4, embedded Plus Jakarta Sans (shows `₹`), logo, title, date, sections, checklist, links, outstanding questions, "Unconfirmed proposals", page numbers, filename from the title. Uses the editor's current content even when unsaved.
- **Copy fallback**: if the clipboard fails, the text opens selected in a dialog.
- **Security**: random owner ID in a 30-day session, ownership check on every brief route (others get 404, including export), CSRF on every POST, escaped output, reference links are never fetched, 10 analyses per session and 30 per IP per hour, secrets only in `.env`, keys and request text are never logged.

## Not built (out of scope per the specification)

Login, sign-up, social sign-in, profiles, settings, notifications, dark mode, paid plans, marketplace features, client portal, sending email or messages, file uploads, screenshot reading and team collaboration. The reference image shows Login/Sign Up screens, Profile, Settings, Dark Mode and "Upgrade to Pro"; the specification puts these out of scope, so the app has no account screens and the sidebar shows Dashboard, New Brief, My Briefs and Help. The visual style of the image (white cards, red accents, sidebar, score ring, question list) is used throughout.

## Technology and pinned versions

See `requirements.txt`. Main tools: Python 3.14 (works on 3.11+), Django 6.1.4, SQLite, Bootstrap 5.3.3 (local copy), Lucide 0.468 (local copy), vanilla JavaScript, `google-genai` 3.12.0, Pydantic 2.14.4, spaCy 3.8.21 (blank English pipeline, no model download), ReportLab 5.2.0, python-dotenv, Gunicorn, WhiteNoise. Fonts (Plus Jakarta Sans) and vendor files are stored in `static/`, so the site works without a CDN.

## Project structure

```
manage.py
config/            settings, urls, wsgi
briefs/
  models.py  views.py  urls.py  schemas.py  forms.py  context_processors.py
  services/        rules.py gemini.py analysis.py questions.py
                   scoring.py briefgen.py export.py demo.py
  migrations/  tests/test_briefs.py
templates/         base.html, base_app.html, one file per screen, partials/
static/            css/styles.css, js/app.js, images/, fonts/, vendor/
.env.example  requirements.txt  render.yaml  README.md
```

Views stay thin. Rules, scoring, brief generation and PDF export are plain functions that can be tested alone.

## Run it locally

```bash
python -m venv .venv
# Windows (Git Bash):
.venv/Scripts/python -m pip install -r requirements.txt
# macOS / Linux:
# .venv/bin/python -m pip install -r requirements.txt

cp .env.example .env        # then edit the values (the repo also ships a local .env)
.venv/Scripts/python manage.py migrate
.venv/Scripts/python manage.py runserver 127.0.0.1:8000
```

Open http://127.0.0.1:8000/.

### Environment variables

| Variable | Default | Notes |
|---|---|---|
| `DJANGO_SECRET_KEY` | dev value | Set a long random value in production. |
| `DJANGO_DEBUG` | `True` | Set `False` in production (secure cookies, HTTPS redirect, HSTS turn on). |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma separated. Add your Render host. |
| `GEMINI_API_KEY` | empty | Key for live analysis. Server-side only. |
| `GEMINI_MODEL` | `gemini-3.5-flash-lite` | Gemini model that supports JSON output. Older names can stop working for new keys (see below). |
| `BRIEFREADY_DEMO_MODE` | `False` (`.env.example`) | `True` analyses only the Section 9 sample without a key. |

Optional: `DJANGO_CSRF_TRUSTED_ORIGINS` (comma separated, for HTTPS hosts).

### Demo mode and live analysis

There are two ways to run BriefReady:

1. **Demo mode** (`BRIEFREADY_DEMO_MODE=True`, no key needed). The app shows the sample analysis for the Section 9 request only. Any other text shows "Live analysis is not set up. Demo mode only analyses the example request. Add a GEMINI_API_KEY to analyse your own text." `.env.example` keeps `False` for live analysis; set `True` only if you want to run without a key.
2. **Live analysis** (`BRIEFREADY_DEMO_MODE=False` and `GEMINI_API_KEY` set). Every request goes to Gemini. The model name comes from `GEMINI_MODEL`. Get a key from Google AI Studio (https://aistudio.google.com/apikey), put it in `.env` as `GEMINI_API_KEY=...`, set `BRIEFREADY_DEMO_MODE=False`, and restart the server. The request uses `response_mime_type=application/json` and a plain Pydantic response schema with every field required (`GeminiReply` in `briefs/schemas.py`); the API rejects schemas with many optional fields (HTTP 400 "too many states for serving"). If the model still rejects the schema, the client retries once as plain JSON with the key names written in the prompt. A reply with wrong keys or no points counts as invalid and is retried. Timeouts (30 s), server errors and invalid JSON get one retry; rate limits and blocked replies get their own messages. Pydantic always validates the reply before anything is saved. A 404 (model not offered to this key) shows "Live analysis is not available right now. Try again later."

**Model names change.** On 26 Dec 2026 a new key got `404 NOT_FOUND` for `gemini-2.5-flash` ("no longer available to new users; use models/gemini-3.5-flash-lite"). The default is now `gemini-3.5-flash-lite`. If the model is retired later, put another Gemini model name in `GEMINI_MODEL`.

If `BRIEFREADY_DEMO_MODE=False` and the key is empty, the New Brief screen shows "Live analysis is not set up." and the incomplete panel; nothing is saved.

### Try the sample

In demo mode: click **New Brief → Try an example → Analyze Request** (or browse http://127.0.0.1:8000/briefs/new/ and paste the sample). You get 11 points, 5 confirmed and 1 unclear, 50% Fair, and 6 questions. Record "1 February" as the client's answer for Deadline to see the score move to 59%. In live mode the same text goes to Gemini, so the points come from the model.

## Tests

```bash
.venv/Scripts/python manage.py test briefs
```

39 tests pass. Gemini is mocked. They cover:

1. The sample gives the Section 9 statuses and 50% Fair (score 5.5 of 11).
2. An invented quote never becomes Confirmed.
3. "Modern" is Unclear; an absent deadline is Missing; vague words, dates and amounts are found by rules.
4. A proposal does not raise the score; client agreement does (50% → 59%), reopening lowers it again.
5. Hidden instructions in a request do not change the output format (schema validation, request marked as data in the prompt).
6. Failure keeps the input and saves nothing; incomplete panel, missing key and demo-scope messages.
7. Another session gets 404 on every brief route (pages and POST actions).
8. Edited sections survive point changes; "Review has changed" and "Use latest".
9. Save, reopen, rename, duplicate, delete, search, questions, links, points, reanalysis failure.
10. PDF starts with `%PDF`, uses the title as filename, and handles `₹` and long text.

The browser pass that was done is described under Known limitations.

## Deploy on Render

`render.yaml` is included (free web service, Python environment):

- Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
- Start command: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`
- Health check path: `/`

Set these environment variables in Render: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, `DJANGO_ALLOWED_HOSTS` (your host, e.g. `briefready.onrender.com`), `DJANGO_CSRF_TRUSTED_ORIGINS` (`https://<your host>`), `GEMINI_API_KEY` (for live analysis), `GEMINI_MODEL`, `BRIEFREADY_DEMO_MODE=False` (or `True` for demo mode).

**SQLite on temporary hosting:** the database is a local file. Render's filesystem is temporary unless you add a persistent disk, so briefs, sessions and the rate-limit window can disappear when the service restarts or redeploys. Attach a Render disk (for example at `/var/data`) and point the database there, or move to a hosted database for real use.

## Decisions and simplifications (Section 0, rule 4)

- **Reference image vs specification:** the image shows login, sign-up, profile, settings, dark mode and a paid plan. The specification puts all of these out of scope, so they are not built. Everything else follows the image's visual style.
- **Question order:** questions are created in priority order (1 what is being built, 2 deadline and budget, 3 scope and features, 4 content and responsibilities, 5 acceptance and revisions, 6 style) and can be reordered by hand. When a point is resolved, its question is hidden and returns if the point reopens.
- **Brief state:** a new brief is a Draft. **Save Brief** in the editor marks it Saved. Saving sections on the editor does not change the state unless Save Brief is pressed.
- **Categories → sections mapping:** brief sections are filled from Confirmed points by category words (for example Budget, Deadline, Revisions, Definition of done, style words → Creative direction, audience, purpose, content/hosting/payment methods/numbers/formats → Specifications, everything else → Deliverables). The Overview comes from the AI overview. References come from reference links. Outstanding questions come from open questions; Unconfirmed proposals from pending proposals. Edit any section by hand and it is never overwritten.
- **Deliverables "Done when":** starts empty (shown as "To be confirmed") and is filled by the user.
- **Overview safety check:** the AI overview is kept only if it adds no number that is not in the request and no vague word; otherwise code builds a sentence from Confirmed points.
- **Client answer and value:** when the client gives a later answer, that answer becomes the point's confirmed value in the brief ("Deadline: 1 February").
- **Editing a point:** a changed value drops its quote and confirmation and becomes Unclear, unless the user ticks "The client confirmed this value" (actor "client").
- **Not applicable:** excluded from score and brief; it can be undone and returns to its previous status (never Confirmed without proof).
- **Reanalysis:** it replaces points, answers, proposals and questions only after the new analysis succeeds. Reference links attached to points are kept as brief-level links. Hand-edited sections are kept and may show "Review has changed".
- **Rate limits:** kept in the local in-memory cache (10 per session, 30 per IP per hour). They reset on restart and are per process, which is correct for the single-process setup here.
- **Custom sections:** stored with keys that start with `custom_`.
- **Extra stored fields:** `Point.answer_at` (date of a client answer, shown in the evidence panel), `Section.auto_content` and `Section.review_changed` (needed for "Review has changed" and "Use latest").

## Known limitations

- **Live Gemini:** verified once against the real API on 26 Dec 2026 with `gemini-3.5-flash-lite` and a real key: the request returned verified quotes, statuses and priorities. The model name must be one Google still offers to the key (`GEMINI_MODEL`). Gemini's structured output limit means the full app schema with optional fields is rejected; the smaller `GeminiReply` wire schema is used instead. The plain-JSON fallback path was not seen in use after that fix.
- Browser check: the running app was checked in Chromium at 1440px and 360px for the landing page, New Brief, Review (point details, quote highlight, score 50% → 59%), Clarification (answer saved, next step), Editor (add item, unsaved marker, Save Brief, Export PDF request returns 200), My Briefs (Rename dialog works) and the mobile menu (opens, closes with Escape). No sideways scrolling at 360px. A full keyboard-only run through every screen, and a visual check of every screen at every width, was not done.
- SQLite is used as specified; on temporary hosting the data can be lost on restart.
- The PDF logo is a simple vector drawing of the brand mark, not the exact logo bitmap.
- Rate limits use the in-memory cache, so they do not survive a restart.
- The demo sample is matched ignoring case and extra spaces only.
