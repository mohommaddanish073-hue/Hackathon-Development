"""
Django settings for CLARUS.

Project: CLARUS - Clarity Before Creativity.
Phase 3: project foundation only. Business features arrive in later phases.

Values that must stay private (SECRET_KEY, DEBUG, ALLOWED_HOSTS) are read
from the .env file in the project root. See .env.example for the variable names.
"""

import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

# BASE_DIR is the project root: the folder that contains manage.py.
BASE_DIR = Path(__file__).resolve().parent.parent

# Read the local .env file. Real environment variables (for example on a
# hosting platform) take priority over values in .env.
load_dotenv(BASE_DIR / ".env")


def env_bool(name: str, default: bool = False) -> bool:
    """Read a true/false value from an environment variable."""
    return os.getenv(name, str(default)).strip().lower() in {"1", "true", "yes", "on"}


def env_list(name: str, default: str = "") -> list[str]:
    """Read a comma-separated list from an environment variable."""
    raw = os.getenv(name, default)
    return [item.strip() for item in raw.split(",") if item.strip()]


# ---------------------------------------------------------------------------
# Security
# ---------------------------------------------------------------------------

SECRET_KEY = os.getenv("SECRET_KEY", "").strip()
if not SECRET_KEY:
    raise ImproperlyConfigured(
        "SECRET_KEY is missing. Copy .env.example to .env and set a unique secret key."
    )

DEBUG = env_bool("DEBUG", default=False)

ALLOWED_HOSTS = env_list("ALLOWED_HOSTS", "127.0.0.1,localhost")


# ---------------------------------------------------------------------------
# Applications
# ---------------------------------------------------------------------------

INSTALLED_APPS = [
    # Django built-in apps
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # CLARUS apps (structural foundations only in Phase 3)
    "accounts.apps.AccountsConfig",
    "projects.apps.ProjectsConfig",
    "analyzer.apps.AnalyzerConfig",
    "dashboard.apps.DashboardConfig",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # Global templates folder for base templates and shared partials.
        "DIRS": [BASE_DIR / "templates"],
        # Also allow templates stored inside each app (app/templates/...).
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


# ---------------------------------------------------------------------------
# Database
# ---------------------------------------------------------------------------
# SQLite is used for local development. It stores data in db.sqlite3.
# Production will switch to PostgreSQL in a later phase.

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# ---------------------------------------------------------------------------
# Password validation
# ---------------------------------------------------------------------------

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# ---------------------------------------------------------------------------
# Internationalization
# ---------------------------------------------------------------------------

LANGUAGE_CODE = "en-us"

TIME_ZONE = "Asia/Kolkata"

USE_I18N = True

USE_TZ = True


# ---------------------------------------------------------------------------
# Static files (CSS, JavaScript, images, icons, fonts)
# ---------------------------------------------------------------------------
# Static files are project files that you create and ship with the website.
# STATICFILES_DIRS tells Django where to find them during development.

STATIC_URL = "/static/"

STATICFILES_DIRS = [BASE_DIR / "static"]

# Target folder for "python manage.py collectstatic" before deployment.
STATIC_ROOT = BASE_DIR / "staticfiles"


# ---------------------------------------------------------------------------
# Media files (files uploaded by users at runtime)
# ---------------------------------------------------------------------------
# Media files are created after deployment (for example, user uploads).
# The media folder is empty in Phase 3 because uploads are not built yet.

MEDIA_URL = "/media/"

MEDIA_ROOT = BASE_DIR / "media"


# ---------------------------------------------------------------------------
# Authentication redirects
# ---------------------------------------------------------------------------

LOGIN_URL = "accounts:login"
LOGIN_REDIRECT_URL = "dashboard:home"
LOGOUT_REDIRECT_URL = "home"


# ---------------------------------------------------------------------------
# Email (Django 6.1 configuration)
# ---------------------------------------------------------------------------
# Development prints emails to the terminal. No email is sent in Phase 3.

# Development prints emails to the terminal. No real email is sent locally.
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
