from django.urls import path

from briefs import views

app_name = "briefs"

urlpatterns = [
    path("", views.landing, name="landing"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("help/", views.help_page, name="help"),
    path("briefs/", views.my_briefs, name="my_briefs"),
    path("briefs/new/", views.new_brief, name="new_brief"),
    path("briefs/<uuid:brief_id>/review/", views.review, name="review"),
    path("briefs/<uuid:brief_id>/clarify/", views.clarify, name="clarify"),
    path("briefs/<uuid:brief_id>/edit/", views.editor, name="editor"),
    path("briefs/<uuid:brief_id>/reanalyze/", views.reanalyze, name="reanalyze"),
    path("briefs/<uuid:brief_id>/save/", views.save_brief, name="save_brief"),
    path("briefs/<uuid:brief_id>/rename/", views.rename_brief, name="rename_brief"),
    path("briefs/<uuid:brief_id>/duplicate/", views.duplicate_brief, name="duplicate_brief"),
    path("briefs/<uuid:brief_id>/delete/", views.delete_brief, name="delete_brief"),
    path("briefs/<uuid:brief_id>/export/", views.export_pdf, name="export_pdf"),
    path("briefs/<uuid:brief_id>/points/", views.add_point, name="add_point"),
    path(
        "briefs/<uuid:brief_id>/points/<int:point_id>/update/",
        views.update_point,
        name="point_update",
    ),
    path(
        "briefs/<uuid:brief_id>/points/<int:point_id>/answer/",
        views.answer_point,
        name="point_answer",
    ),
    path(
        "briefs/<uuid:brief_id>/points/<int:point_id>/propose/",
        views.propose,
        name="point_propose",
    ),
    path(
        "briefs/<uuid:brief_id>/points/<int:point_id>/agree/",
        views.agree,
        name="point_agree",
    ),
    path(
        "briefs/<uuid:brief_id>/points/<int:point_id>/not-applicable/",
        views.not_applicable,
        name="point_not_applicable",
    ),
    path(
        "briefs/<uuid:brief_id>/points/<int:point_id>/delete/",
        views.delete_point,
        name="point_delete",
    ),
    path("briefs/<uuid:brief_id>/questions/", views.questions_view, name="questions"),
    path("briefs/<uuid:brief_id>/links/", views.links_view, name="links"),
]
