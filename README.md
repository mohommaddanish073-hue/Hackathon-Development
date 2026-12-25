# CLARUS — Clarity Before Creativity

CLARUS is an AI-powered project requirement analysis platform. It helps clients and freelancers turn unclear project requests into clear requirements, clarification questions, project briefs and deliverables checklists.

CLARUS is not a marketplace. It does not handle bidding, payments, orders or hiring.

## Key features

- Client request input with original text preserved verbatim.
- Text processing (sentence segmentation, entities, dates).
- AI requirement extraction (Google Gemini).
- Ambiguity detection and Confirmed / Unclear / Missing classification.
- Evidence verification against the original request.
- Clarification questions with answers.
- Editable project briefs.
- Deliverables checklists with real progress.
- Project management (search, filter, sort, pagination, edit, archive, delete).
- PDF export (analysis report, brief, checklist).
- Copy-to-clipboard helpers.

## Technology stack

- Python and Django (Django Templates)
- HTML5, CSS3, Bootstrap 5, JavaScript
- SQLite for local development, PostgreSQL for production
- Google Gemini API, spaCy, Pydantic, ReportLab
- Git and GitHub

## System requirements

- Python 3.11+
- pip
- (Optional) PostgreSQL for production

## Installation (Windows)

1. Clone the repository.
2. Open the project folder.
3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate.bat
   ```

   In Git Bash:

   ```bash
   source venv/Scripts/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Download the spaCy model:

   ```bash
   python -m spacy download en_core_web_sm
   ```

6. Create your local environment file:

   ```bash
   copy .env.example .env
   ```

   Open `.env` and set `SECRET_KEY` to a new random value. Keep `DEBUG=True` for local work. Add your `GEMINI_API_KEY`.

7. Apply migrations:

   ```bash
   python manage.py migrate
   ```

8. (Optional) Create a superuser:

   ```bash
   python manage.py createsuperuser
   ```

9. Start the development server:

   ```bash
   python manage.py runserver
   ```

10. Open `http://127.0.0.1:8000/` in your browser.

## Environment configuration

See `.env.example` for all supported variables. Important ones:

- `SECRET_KEY` — Django secret key (required).
- `DEBUG` — `True` locally, `False` in production.
- `ALLOWED_HOSTS` — comma-separated hosts.
- `CSRF_TRUSTED_ORIGINS` — trusted origins for CSRF.
- `DATABASE_URL` — PostgreSQL URL for production (empty uses SQLite).
- `GEMINI_API_KEY` — Google Gemini API key.

## Database setup

Local development uses SQLite (`db.sqlite3`). Production uses PostgreSQL via `DATABASE_URL`. Migrations are applied with `python manage.py migrate`.

## Running tests

```bash
python manage.py test
```

## Deployment (Render)

1. Push the repository to GitHub.
2. Create a new Web Service on Render from the repo.
3. Render will use `build.sh` and `render.yaml`.
4. Set `GEMINI_API_KEY` in the Render dashboard.
5. The app starts with `gunicorn config.wsgi:application`.

## Project structure

- `config/` — Django project configuration (settings, URLs, WSGI).
- `accounts/` — authentication and profiles.
- `projects/` — project and client request management, PDF export.
- `analyzer/` — text processing, AI extraction, ambiguity, briefs, checklists.
- `dashboard/` — dashboard and project listing.
- `templates/` — Django templates.
- `static/` — CSS, JavaScript, images, fonts.
- `docs/` — design and setup documentation.

## Known limitations

- PDF export is synchronous and may be slow for very large reports.
- Live Gemini calls require a valid API key and network access.
- Production email uses console backend by default.

## Future scope

- Multilingual requirement analysis.
- Better contradiction detection.
- Advanced project templates.
- More export formats.
- Collaboration features.

## Contributors

CLARUS development team.
