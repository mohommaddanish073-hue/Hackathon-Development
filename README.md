# CLARUS — Clarity Before Creativity

CLARUS is an AI-powered project requirement analysis platform. It helps freelancers and clients turn unclear project requests into clear requirements, clarification questions, project briefs and deliverables checklists.

CLARUS is not a marketplace. It does not handle bidding, payments, orders or hiring.

## Tech stack

- Python and Django (Django Templates, not React or Next.js)
- HTML5, CSS3, Bootstrap 5, JavaScript
- SQLite for local development
- Google Gemini API, spaCy, Pydantic and ReportLab in later phases
- Git and GitHub for version control

## Quick start (Windows)

1. Clone the repository.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate.bat
   ```

   In Git Bash:

   ```bash
   source venv/Scripts/activate
   ```

4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create your local environment file:

   ```bash
   copy .env.example .env
   ```

   Open `.env` and set `SECRET_KEY` to a new random value. Keep `DEBUG=True` for local work.

6. Create the database tables:

   ```bash
   python manage.py migrate
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

8. Open `http://127.0.0.1:8000/` in your browser.

## Project structure

- `config/` — Django project configuration (settings, URLs, WSGI).
- `accounts/`, `projects/`, `analyzer/`, `dashboard/` — Django apps (foundations only in Phase 3).
- `templates/` — Django templates, including `base.html`.
- `static/` — CSS, JavaScript, images, icons, fonts and local Bootstrap 5 files.
- `media/` — user-uploaded files (empty in Phase 3).
- `docs/` — design and setup documentation.

## Phase status

- Phase 1: project planning and architecture — complete.
- Phase 2: UI/UX design and visual identity — complete.
- Phase 3: project setup and development environment — complete.
- Phase 4 and later phases: not started yet.

## Important notes

- `.env` is not committed to Git. Use `.env.example` as the template.
- `db.sqlite3` is created locally by `migrate`. It is not committed.
- Bootstrap 5.3.9 is stored locally in `static/vendor/bootstrap/`.
- The current home page is a temporary foundation check. Real pages arrive in later phases.
