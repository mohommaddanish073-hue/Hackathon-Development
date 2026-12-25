"""URL routes for the projects app.

Included by config/urls.py at /projects/.
"""

from django.urls import path
from django.views.generic import RedirectView

from . import views

app_name = "projects"

urlpatterns = [
    # /projects/ has no page of its own. Send it to the dashboard project list.
    path(
        "",
        RedirectView.as_view(pattern_name="dashboard:projects", permanent=False),
        name="index",
    ),
    path("new/", views.create_request_view, name="create"),
    path("<int:pk>/", views.project_detail_view, name="detail"),
    path("<int:pk>/edit/", views.project_edit_view, name="edit"),
    path("<int:pk>/delete/", views.project_delete_view, name="delete"),
    path("<int:pk>/archive/", views.project_archive_toggle_view, name="archive"),
]