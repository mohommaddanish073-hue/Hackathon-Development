"""Views for CLARUS analysis pipeline and project planning (Phases 8-16)."""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from dashboard.views import _base_dashboard_context
from django.views.decorators.http import require_POST

from projects.models import Project

from .models import (
    Analysis,
    ChecklistItem,
    ClarificationQuestion,
    ExtractedRequirement,
    ProjectBrief,
)
from .services.brief_generator import generate_brief
from .services.checklist_generator import generate_checklist_items
from .services.classification_service import finalise_classifications
from .services.pipeline import run_analysis_pipeline
from .services.question_generator import generate_questions
from projects.services.pdf_exporter import (
    build_analysis_report_pdf,
    build_brief_pdf,
    build_checklist_pdf,
)


def _get_analysis_for_user(request, analysis_pk: int) -> Analysis:
    analysis = get_object_or_404(Analysis, pk=analysis_pk)
    if analysis.client_request.project.user != request.user:
        from django.http import Http404

        raise Http404("Analysis not found.")
    return analysis


@login_required
@require_POST
def run_analysis_view(request, project_pk: int):
    """Run text processing (Phase 8) or the full pipeline (Phases 8-10)."""
    project = get_object_or_404(
        Project.objects.select_related("client_request"),
        pk=project_pk,
        user=request.user,
    )
    client_request = getattr(project, "client_request", None)
    if client_request is None:
        messages.error(request, "No client request text is attached to this project.")
        return redirect("projects:detail", pk=project.pk)

    run_ai = request.POST.get("mode", "full") != "preprocess"
    analysis = run_analysis_pipeline(client_request, run_ai=run_ai)

    if analysis.status == Analysis.Status.FAILED:
        messages.error(
            request,
            analysis.error_message or "Analysis could not be completed. Please try again.",
        )
    elif analysis.status == Analysis.Status.PROCESSED:
        messages.success(
            request,
            "Text processing (Phase 8) completed. Original message preserved verbatim.",
        )
    else:
        messages.success(
            request,
            "Analysis completed! Extracted requirements and ambiguity assessments have been saved.",
        )

    return redirect("projects:detail", pk=project.pk)


@login_required
def analysis_results_view(request, analysis_pk: int):
    analysis = _get_analysis_for_user(request, analysis_pk)
    classifications = finalise_classifications(
        analysis.extraction_data or {}, analysis.ambiguity_data or {}
    )
    questions = analysis.questions.all()
    brief = getattr(analysis, "brief", None)
    checklist = ChecklistItem.objects.filter(analysis=analysis)

    # Progress
    total = checklist.count()
    done = checklist.filter(status=ChecklistItem.Status.COMPLETED).count()
    progress = int((done / total) * 100) if total else 0

    context = _base_dashboard_context(request, active_nav="analysis", page_title=analysis.client_request.project.project_name)
    context.update({
        "analysis": analysis,
        "project": analysis.client_request.project,
        "client_request": analysis.client_request,
        "classifications": classifications,
        "questions": questions,
        "brief": brief,
        "checklist": checklist,
        "checklist_total": total,
        "checklist_done": done,
        "checklist_progress": progress,
    })
    return render(request, "analyzer/analysis_results.html", context)


@login_required
@require_POST
def generate_questions_view(request, analysis_pk: int):
    analysis = _get_analysis_for_user(request, analysis_pk)
    # Clear previously generated (pending) questions to avoid duplicates on re-run.
    analysis.questions.filter(status=ClarificationQuestion.Status.PENDING).delete()
    q_data = generate_questions(
        analysis.client_request.original_text, analysis.ambiguity_data or {}
    )
    req_lookup = {r.name: r for r in analysis.requirements.all()}
    for q in q_data:
        related = None
        if q.get("related_requirement_name"):
            related = req_lookup.get(q["related_requirement_name"])
        ClarificationQuestion.objects.create(
            analysis=analysis,
            related_requirement=related,
            question_text=q["question_text"],
            category=q.get("category", "General"),
            priority=q.get("priority", "medium"),
            status=q.get("status", "pending"),
        )
    messages.success(request, "Clarification questions generated.")
    return redirect("analyzer:results", analysis_pk=analysis.pk)


@login_required
@require_POST
def save_answer_view(request, question_pk: int):
    question = get_object_or_404(ClarificationQuestion, pk=question_pk)
    analysis = question.analysis
    if analysis.client_request.project.user != request.user:
        from django.http import Http404

        raise Http404("Question not found.")
    answer = request.POST.get("user_answer", "").strip()
    action = request.POST.get("action", "save")
    question.user_answer = answer
    if action == "skip":
        question.status = ClarificationQuestion.Status.SKIPPED
    elif answer:
        question.status = ClarificationQuestion.Status.ANSWERED
    else:
        question.status = ClarificationQuestion.Status.PENDING
    question.save(update_fields=["user_answer", "status", "updated_at"])
    messages.success(request, "Answer saved.")
    return redirect("analyzer:results", analysis_pk=analysis.pk)


@login_required
@require_POST
def generate_brief_view(request, analysis_pk: int):
    analysis = _get_analysis_for_user(request, analysis_pk)
    sections = generate_brief(analysis)
    brief, created = ProjectBrief.objects.get_or_create(
        analysis=analysis,
        defaults={"title": sections.get("title", ""), "sections": sections},
    )
    if not created:
        brief.title = sections.get("title", brief.title)
        brief.sections = sections
        brief.version += 1
        brief.is_user_edited = False
        brief.save(update_fields=["title", "sections", "version", "is_user_edited", "updated_at"])
    messages.success(request, "Project brief generated.")
    return redirect("analyzer:brief", analysis_pk=analysis.pk)


@login_required
def brief_view(request, analysis_pk: int):
    analysis = _get_analysis_for_user(request, analysis_pk)
    brief = getattr(analysis, "brief", None)
    if request.method == "POST" and brief is not None:
        brief.title = request.POST.get("title", brief.title).strip() or brief.title
        # Update simple text sections from form fields.
        for key in list(brief.sections.keys()):
            field_name = f"section_{key}"
            if field_name in request.POST:
                val = request.POST.get(field_name, "")
                # Handle list fields stored as newline-separated.
                if isinstance(brief.sections.get(key), list):
                    brief.sections[key] = [v.strip() for v in val.splitlines() if v.strip()]
                else:
                    brief.sections[key] = val
        brief.is_user_edited = True
        brief.save(update_fields=["title", "sections", "is_user_edited", "updated_at"])
        messages.success(request, "Brief saved.")
        return redirect("analyzer:brief", analysis_pk=analysis.pk)

    context = _base_dashboard_context(request, active_nav="analysis", page_title="Project Brief")
    context.update({"analysis": analysis, "project": analysis.client_request.project, "brief": brief})
    return render(request, "analyzer/brief.html", context)


@login_required
@require_POST
def generate_checklist_view(request, analysis_pk: int):
    analysis = _get_analysis_for_user(request, analysis_pk)
    project = analysis.client_request.project
    # Avoid duplicating auto-generated items on re-run.
    ChecklistItem.objects.filter(analysis=analysis, is_user_added=False).delete()
    items = generate_checklist_items(analysis)
    for item in items:
        ChecklistItem.objects.create(
            project=project,
            analysis=analysis,
            title=item["title"],
            description=item.get("description", ""),
            category=item.get("category", "Planning"),
            priority=item.get("priority", "medium"),
            related_requirement_id=item.get("related_requirement_id"),
            is_user_added=False,
        )
    messages.success(request, "Checklist generated.")
    return redirect("analyzer:checklist", analysis_pk=analysis.pk)


@login_required
def checklist_view(request, analysis_pk: int):
    analysis = _get_analysis_for_user(request, analysis_pk)
    project = analysis.client_request.project
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "add":
            title = request.POST.get("title", "").strip()
            if title:
                ChecklistItem.objects.create(
                    project=project,
                    analysis=analysis,
                    title=title,
                    description=request.POST.get("description", "").strip(),
                    category=request.POST.get("category", "Planning").strip() or "Planning",
                    priority=request.POST.get("priority", "medium"),
                    is_user_added=True,
                )
                messages.success(request, "Task added.")
        elif action == "delete":
            item = get_object_or_404(ChecklistItem, pk=request.POST.get("item_id"), analysis=analysis)
            item.delete()
            messages.success(request, "Task removed.")
        elif action == "status":
            item = get_object_or_404(ChecklistItem, pk=request.POST.get("item_id"), analysis=analysis)
            new_status = request.POST.get("status")
            if new_status in dict(ChecklistItem.Status.choices):
                item.status = new_status
                item.save(update_fields=["status", "updated_at"])
        elif action == "edit":
            item = get_object_or_404(ChecklistItem, pk=request.POST.get("item_id"), analysis=analysis)
            item.title = request.POST.get("title", item.title).strip() or item.title
            item.description = request.POST.get("description", item.description)
            item.save(update_fields=["title", "description", "updated_at"])
            messages.success(request, "Task updated.")
        return redirect("analyzer:checklist", analysis_pk=analysis.pk)

    items = ChecklistItem.objects.filter(analysis=analysis)
    total = items.count()
    done = items.filter(status=ChecklistItem.Status.COMPLETED).count()
    progress = int((done / total) * 100) if total else 0
    context = _base_dashboard_context(request, active_nav="analysis", page_title="Deliverables Checklist")
    context.update({
        "analysis": analysis,
        "project": project,
        "items": items,
        "total": total,
        "done": done,
        "progress": progress,
        "status_choices": ChecklistItem.Status.choices,
        "priority_choices": ChecklistItem.Priority.choices,
    })
    return render(request, "analyzer/checklist.html", context)


@login_required
def update_requirement_classification_view(request, requirement_pk: int):
    req = get_object_or_404(ExtractedRequirement, pk=requirement_pk)
    analysis = req.analysis
    if analysis.client_request.project.user != request.user:
        from django.http import Http404

        raise Http404("Requirement not found.")
    if request.method == "POST":
        new_cls = request.POST.get("classification")
        if new_cls in dict(ExtractedRequirement.Classification.choices):
            if not req.ai_classification:
                req.ai_classification = req.classification
            req.classification = new_cls
            req.is_user_edited = True
            req.save(update_fields=["classification", "ai_classification", "is_user_edited"])
            messages.success(request, "Classification updated.")
    return redirect("analyzer:results", analysis_pk=analysis.pk)


@login_required
def export_analysis_pdf_view(request, analysis_pk: int):
    analysis = _get_analysis_for_user(request, analysis_pk)
    data = build_analysis_report_pdf(analysis)
    response = HttpResponse(data, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="clarus-analysis-{analysis.pk}.pdf"'
    return response


@login_required
def export_brief_pdf_view(request, analysis_pk: int):
    analysis = _get_analysis_for_user(request, analysis_pk)
    data = build_brief_pdf(analysis)
    response = HttpResponse(data, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="clarus-brief-{analysis.pk}.pdf"'
    return response


@login_required
def export_checklist_pdf_view(request, analysis_pk: int):
    analysis = _get_analysis_for_user(request, analysis_pk)
    data = build_checklist_pdf(analysis)
    response = HttpResponse(data, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="clarus-checklist-{analysis.pk}.pdf"'
    return response
