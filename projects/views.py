"""Views for CLARUS Phase 7 Client Request Input."""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator
from django.db.models import Q

from dashboard.views import _base_dashboard_context

from .forms import MAX_CONTEXT_LENGTH, MAX_REQUEST_LENGTH, MIN_REQUEST_LENGTH, ClientRequestForm
from .models import ClientRequest, Project


@login_required
def create_request_view(request):
    """Display and process the Client Request Input form.

    Saves the Project and original ClientRequest to SQLite without calling
    Gemini or performing AI extraction inside the form submission view.
    """
    context = _base_dashboard_context(
        request, active_nav="analysis", page_title="New Request"
    )

    if request.method == "POST":
        form = ClientRequestForm(request.POST)
        if form.is_valid():
            is_draft = request.POST.get("action") == "draft"
            status = Project.Status.DRAFT if is_draft else Project.Status.SUBMITTED

            with transaction.atomic():
                project = Project.objects.create(
                    user=request.user,
                    project_name=form.cleaned_data["project_name"],
                    project_category=form.cleaned_data.get("project_category", ""),
                    status=status,
                )
                ClientRequest.objects.create(
                    project=project,
                    original_text=form.cleaned_data["original_text"],
                    additional_context=form.cleaned_data.get("additional_context", ""),
                    source_type=form.cleaned_data["source_type"],
                )

            if is_draft:
                messages.success(request, "Your project draft has been saved.")
            else:
                messages.success(
                    request,
                    "Your client request has been saved and is ready for text processing.",
                )
            return redirect("projects:detail", pk=project.pk)
    else:
        form = ClientRequestForm()

    context.update(
        {
            "form": form,
            "categories": Project.Category.choices,
            "source_types": ClientRequest.SourceType.choices,
            "min_request_length": MIN_REQUEST_LENGTH,
            "max_request_length": MAX_REQUEST_LENGTH,
            "max_context_length": MAX_CONTEXT_LENGTH,
        }
    )
    return render(request, "projects/request_form.html", context)


@login_required
def project_detail_view(request, pk: int):
    """Display a saved project and its original unmodified client request."""
    project = get_object_or_404(
        Project.objects.select_related("client_request"),
        pk=pk,
        user=request.user,
    )
    client_request = getattr(project, "client_request", None)
    analysis = getattr(client_request, "analysis", None) if client_request else None

    context = _base_dashboard_context(
        request, active_nav="projects", page_title=project.project_name
    )
    context.update(
        {
            "project": project,
            "client_request": client_request,
            "analysis": analysis,
        }
    )
    return render(request, "projects/project_detail.html", context)


@login_required
def project_edit_view(request, pk: int):
    """Edit project metadata without overwriting the original client request."""
    project = get_object_or_404(Project, pk=pk, user=request.user)

    if request.method == "POST":
        name = (request.POST.get("project_name") or "").strip()
        if len(name) < 3:
            messages.error(request, "Project name must be at least 3 characters long.")
        else:
            project.project_name = name
            project.description = request.POST.get("description", project.description)
            category = request.POST.get("project_category", project.project_category)
            if category in dict(Project.Category.choices) or category == "":
                project.project_category = category
            new_status = request.POST.get("status")
            if new_status in dict(Project.Status.choices):
                # Only allow safe manual transitions: archive or restore to submitted.
                if new_status in (Project.Status.ARCHIVED, Project.Status.SUBMITTED, Project.Status.DRAFT):
                    project.status = new_status
            project.save()
            messages.success(request, "Project updated.")
            return redirect("projects:detail", pk=project.pk)

    context = _base_dashboard_context(request, active_nav="projects", page_title="Edit Project")
    context.update({"project": project, "categories": Project.Category.choices, "statuses": Project.Status.choices})
    return render(request, "projects/project_edit.html", context)


@login_required
def project_delete_view(request, pk: int):
    """Show confirmation (GET) or securely delete (POST) a project owned by the user."""
    project = get_object_or_404(Project, pk=pk, user=request.user)
    if request.method == "POST":
        name = project.project_name
        project.delete()
        messages.success(request, f"Project '{name}' was deleted.")
        return redirect("dashboard:projects")
    context = _base_dashboard_context(request, active_nav="projects", page_title="Delete Project")
    context["project"] = project
    return render(request, "projects/project_confirm_delete.html", context)


@login_required
@require_POST
def project_archive_toggle_view(request, pk: int):
    project = get_object_or_404(Project, pk=pk, user=request.user)
    if project.status == Project.Status.ARCHIVED:
        project.status = Project.Status.SUBMITTED
        messages.success(request, "Project restored.")
    else:
        project.status = Project.Status.ARCHIVED
        messages.success(request, "Project archived.")
    project.save(update_fields=["status", "updated_at"])
    return redirect("projects:detail", pk=project.pk)

