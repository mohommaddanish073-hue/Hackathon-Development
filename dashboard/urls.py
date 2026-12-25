"""URL routes for the dashboard app.

Included by config/urls.py at /dashboard/.
"""

from django.urls import path

from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.dashboard_home, name="home"),
]

