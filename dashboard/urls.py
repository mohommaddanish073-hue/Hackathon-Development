"""URL routes for the dashboard app.

Included by config/urls.py at /dashboard/.
"""

from django.urls import path

from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.dashboard_home, name="home"),
    path("projects/", views.projects_view, name="projects"),
    path("analysis/", views.analysis_view, name="analysis"),
    path("questions/", views.questions_view, name="questions"),
    path("profile/", views.dashboard_profile_view, name="profile"),
    path("settings/", views.settings_view, name="settings"),
]
