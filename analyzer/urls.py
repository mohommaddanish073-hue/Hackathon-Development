"""URL routes for the analyzer app."""

from django.urls import path
from django.views.generic import RedirectView

from . import views

app_name = "analyzer"

urlpatterns = [
    # /analyzer/ has no page of its own. Send it to the analysis entry page.
    path(
        "",
        RedirectView.as_view(pattern_name="dashboard:analysis", permanent=False),
        name="index",
    ),
    path("run/<int:project_pk>/", views.run_analysis_view, name="run"),
    path("results/<int:analysis_pk>/", views.analysis_results_view, name="results"),
    path("questions/generate/<int:analysis_pk>/", views.generate_questions_view, name="generate_questions"),
    path("questions/answer/<int:question_pk>/", views.save_answer_view, name="save_answer"),
    path("brief/generate/<int:analysis_pk>/", views.generate_brief_view, name="generate_brief"),
    path("brief/<int:analysis_pk>/", views.brief_view, name="brief"),
    path("checklist/generate/<int:analysis_pk>/", views.generate_checklist_view, name="generate_checklist"),
    path("checklist/<int:analysis_pk>/", views.checklist_view, name="checklist"),
    path("requirements/<int:requirement_pk>/classify/", views.update_requirement_classification_view, name="classify_requirement"),
    path("export/analysis/<int:analysis_pk>/", views.export_analysis_pdf_view, name="export_analysis"),
    path("export/brief/<int:analysis_pk>/", views.export_brief_pdf_view, name="export_brief"),
    path("export/checklist/<int:analysis_pk>/", views.export_checklist_pdf_view, name="export_checklist"),
]