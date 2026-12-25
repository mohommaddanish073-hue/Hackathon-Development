# CLARUS — Phase 3: Project Setup and Development Environment

This document explains how the CLARUS development environment was set up. It is written for beginners. Read it before you run the project.

## 1. Environment checked

- Operating system: Windows 11 (10.0.26300)
- Python: 3.14.10
- pip: 26.2.2
- Git: 2.56.0
- VS Code: 1.151.1
- Django: 6.1.4
- python-dotenv: 1.2.4
- Bootstrap: 5.3.9 (stored locally)
- No Git repository existed before this phase.

## 2. What a virtual environment is

A virtual environment is a private copy of Python for one project. It keeps the packages for CLARUS separate from other projects on your computer. This makes the project easier to reproduce on another machine.

The virtual environment folder is named `venv`. It is never committed to Git.

Activation commands:

- Command Prompt: `venv\Scripts\activate.bat`
- PowerShell: `venv\Scripts\Activate.ps1`
- Git Bash: `source venv/Scripts/activate`

PowerShell note: the current user policy is `RemoteSigned`. If PowerShell blocks `Activate.ps1`, use Command Prompt or Git Bash instead. You can also run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in one PowerShell window and then activate. This changes only that window.

## 3. Packages installed

Only the packages needed for the foundation were installed:

- `Django==6.1.4` — web framework, ORM, auth, admin, templates.
- `python-dotenv==1.2.4` — reads settings from the `.env` file.

spaCy, Pydantic, the Gemini SDK and ReportLab are intentionally not installed yet. They belong to later phases.

## 4. Django project and apps

The Django project configuration package is named `config`. The four initial apps are:

- `accounts` — future user registration, login, profiles and roles.
- `projects` — future project creation, details, history and saved briefs.
- `analyzer` — future text processing and requirement analysis pipeline.
- `dashboard` — future dashboard and quick actions.

These apps are structural foundations only. They contain no business logic yet.

The service layer lives in `analyzer/services/` as a Python package. The analysis pipeline modules are added in later phases.

## 5. Folder structure

```text
CLARUS project root
├── manage.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
├── config/
├── accounts/
├── projects/
├── analyzer/
├── dashboard/
├── templates/
├── static/
├── media/
├── docs/
└── venv/
```

Important folders:

- `templates/` — Django templates. `base.html` is the reusable layout.
- `static/` — CSS, JavaScript, images, icons, fonts and local Bootstrap files.
- `media/` — user-uploaded files (empty in Phase 3).
- `docs/` — design and setup documentation.

## 6. Settings configured

`config/settings.py` now:

- reads `SECRET_KEY`, `DEBUG` and `ALLOWED_HOSTS` from `.env`.
- registers the four CLARUS apps.
- uses the global `templates/` folder plus app templates.
- uses SQLite (`db.sqlite3`).
- sets the time zone to `Asia/Kolkata`.
- sets the language to `en-us`.
- configures static files (`/static/`) and media files (`/media/`).
- stores the `collectstatic` target in `staticfiles/`.

## 7. URL routing

`config/urls.py` includes:

- Django admin at `/admin/`.
- a temporary foundation-check page at `/`.
- `accounts.urls` at `/accounts/`.
- `projects.urls` at `/projects/`.
- `dashboard.urls` at `/dashboard/`.

Each app has its own `urls.py` file. The `analyzer` app has no public URLs because it is an internal service layer.

## 8. Base template

`templates/base.html` provides:

- the page title block.
- the meta description block.
- extra CSS and JavaScript blocks.
- the main content block.
- a skip link for keyboard users.
- a header and footer that pages can replace.
- Bootstrap 5.3.9, Inter and Manrope fonts.

## 9. Frontend foundation

CSS is split into three files:

- `static/css/base.css` — design tokens and global styles.
- `static/css/components.css` — reusable components.
- `static/css/animations.css` — small motion helpers and reduced-motion support.

JavaScript is split into:

- `static/js/main.js` — shared behaviour.
- `static/js/animations.js` — scroll-reveal foundation.

Bootstrap 5.3.9 is stored locally in `static/vendor/bootstrap/`. Google Fonts is loaded from a CDN.

## 10. Environment variables

`.env` is never committed. `.env.example` contains placeholder values only.

Variables:

- `SECRET_KEY` — required. Generate a new value.
- `DEBUG` — `True` for local development only.
- `ALLOWED_HOSTS` — comma-separated list of host names.
- `GEMINI_API_KEY` — empty in Phase 3. Used in a later phase.

## 11. Database

SQLite is used for local development. Run:

```bash
python manage.py migrate
```

This creates `db.sqlite3`. The database file is not committed to Git. Each developer creates their own local database.

## 12. Git

Git was initialised with the branch `main`. The `.gitignore` excludes:

- `venv/`
- `.env`
- `__pycache__/`
- `*.pyc`
- `db.sqlite3`
- `staticfiles/`
- uploaded media files
- editor and OS files
- `.freebuff/`

## 13. Verification results

- `python manage.py check`: System check identified no issues (0 silenced).
- `python manage.py migrate`: all built-in migrations applied successfully.
- `db.sqlite3` created with Django auth, admin, contenttypes and sessions tables.
- Development server started at `http://127.0.0.1:8000/`.
- `/` returned HTTP 200.
- `/admin/login/` returned HTTP 200.
- `/accounts/`, `/projects/` and `/dashboard/` returned HTTP 404, which is expected because their routes are empty in Phase 3.
- All CSS, JavaScript and image files returned HTTP 200.

## 14. CLARUS — Phase 3 Completion Report

### 1. Environment

- Python version: 3.14.10
- Django version: 6.1.4
- python-dotenv version: 1.2.4
- Bootstrap version: 5.3.9
- Virtual environment: `venv` (active and verified)
- Operating system: Windows 11 (10.0.26300)

### 2. Project structure

- Project created: yes, at the workspace root
- Apps created: `accounts`, `projects`, `analyzer`, `dashboard`
- Templates configured: yes (`templates/` plus `base.html`)
- Static files configured: yes (`static/` with CSS, JS, images and local Bootstrap)

### 3. Database

- Database: SQLite (`db.sqlite3`)
- Migrations: all built-in Django migrations applied
- Status: successful

### 4. Git

- Git initialised: yes, on branch `main`
- `.gitignore`: created
- Initial commit: created after verification

### 5. Verification

- Django system check: passed, 0 issues
- Development server: started successfully at `http://127.0.0.1:8000/`
- Browser test: home page and static files load successfully

### 6. Files created

- `manage.py` — Django command-line entry point.
- `config/settings.py` — environment-based project settings.
- `config/urls.py` — root URL routing.
- `requirements.txt` — Python dependencies.
- `.env.example` — placeholder environment variables.
- `.gitignore` — files excluded from version control.
- `README.md` — quick start and project overview.
- `templates/base.html` — reusable template foundation.
- `templates/landing/home.html` — temporary foundation-check page.
- `static/css/base.css`, `components.css`, `animations.css` — design foundation.
- `static/js/main.js`, `animations.js` — JavaScript foundation.
- `accounts/urls.py`, `projects/urls.py`, `dashboard/urls.py` — app URL foundations.
- `analyzer/services/__init__.py` — service layer package.
- `docs/phase-3/00-project-setup-guide.md` — this setup guide.

### 7. Problems encountered

- PowerShell execution policy is `RemoteSigned`. This can block `Activate.ps1`. Use Command Prompt or Git Bash instead.
- The 21st.dev MCP was not signed in, so no external component references were used. This is not a Phase 3 blocker.
- Image generation was busy earlier. The original SVG assets are used instead.

### 8. Remaining work

The following were intentionally postponed to later phases:

- Django business models and migrations for CLARUS data.
- Authentication and user roles.
- Landing page design and all other pages.
- Gemini API integration.
- spaCy text processing.
- AI requirement extraction and analysis pipeline.
- Project brief generation and PDF export.
- Final mascot and hero animations.

### 9. Next phase

Phase 4 will build the landing page UI. It will use the base template, design tokens, Bootstrap 5 foundation and static asset structure created in Phase 3.
