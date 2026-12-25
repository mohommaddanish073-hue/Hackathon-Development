"""Views for the CLARUS Phase 6 User Dashboard.

All dashboard views require authentication (@login_required).
No fake project or activity records are fabricated here: because the
Project and Analysis models arrive in later phases, statistics accurately
display 0 with helpful empty states.
"""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import redirect, render

from accounts.forms import ProfileUpdateForm
from accounts.models import UserProfile
from projects.models import Project


def _get_or_create_profile(user) -> UserProfile:
    """Safely fetch the user's profile, creating a default one if missing."""
    fallback_name = user.get_full_name().strip() or user.email or user.username
    profile, _ = UserProfile.objects.get_or_create(
        user=user,
        defaults={
            "full_name": fallback_name[:120],
            "role": UserProfile.Role.CLIENT,
        },
    )
    return profile


def _get_initials(name: str) -> str:
    """Build 1-2 uppercase initials for the topbar avatar."""
    parts = [part for part in name.strip().split() if part]
    if not parts:
        return "U"
    if len(parts) == 1:
        return parts[0][:2].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def _build_role_content(role: str) -> dict:
    """Return role-appropriate copy for Client and Freelancer workspaces."""
    if role == UserProfile.Role.FREELANCER:
        return {
            "workspace_label": "Client Requirements Workspace",
            "welcome_line": "Welcome to your client requirements workspace.",
            "subtitle": "Review client requests, uncover unclear details, and prepare clear project plans.",
            "cta_heading": "Analyse Client Requirements",
            "cta_text": "Turn an unclear client message into confirmed items, open questions, and a structured project brief.",
            "cta_button": "Start New Analysis",
        }
    return {
        "workspace_label": "Project Clarity Workspace",
        "welcome_line": "Welcome to your project workspace.",
        "subtitle": "Your workspace is ready. Let's bring clarity to your next project idea.",
        "cta_heading": "Clarify Your Project Idea",
        "cta_text": "Turn a rough project description into clear requirements, missing details, and a structured development plan.",
        "cta_button": "Start New Analysis",
    }


def _base_dashboard_context(request, active_nav: str, page_title: str) -> dict:
    """Build shared context used across all dashboard templates."""
    profile = _get_or_create_profile(request.user)
    display_name = (
        profile.full_name.strip()
        or request.user.get_full_name().strip()
        or request.user.email
        or request.user.username
    )
    if not display_name:
        first_name = "there"
    elif " " in display_name:
        first_name = display_name.split()[0]
    elif "@" in display_name:
        first_name = display_name.split("@")[0]
    else:
        first_name = display_name

    user_projects = Project.objects.filter(user=request.user)
    stats = {
        "total_projects": user_projects.count(),
        "total_analyses": user_projects.filter(
            status__in=[
                Project.Status.EXTRACTION_COMPLETED,
                Project.Status.AMBIGUITY_COMPLETED,
            ]
        ).count(),
        "completed_projects": user_projects.filter(
            status=Project.Status.AMBIGUITY_COMPLETED
        ).count(),
        "attention_projects": user_projects.filter(
            status__in=[Project.Status.DRAFT, Project.Status.FAILED]
        ).count(),
    }

    return {
        "profile": profile,
        "display_name": display_name,
        "first_name": first_name,
        "user_initials": _get_initials(display_name),
        "role_content": _build_role_content(profile.role),
        "stats": stats,
        "recent_projects": user_projects[:5],
        "recent_activities": [],
        "active_nav": active_nav,
        "page_title": page_title,
    }


@login_required
def dashboard_home(request):
    """Main dashboard overview page."""
    context = _base_dashboard_context(request, active_nav="overview", page_title="Overview")
    return render(request, "dashboard/overview.html", context)


@login_required
def projects_view(request):
    """My Projects listing page backed by the logged-in user's saved projects."""
    context = _base_dashboard_context(request, active_nav="projects", page_title="My Projects")

    qs = Project.objects.filter(user=request.user)
    q = (request.GET.get("q") or "").strip()
    if q:
        qs = qs.filter(Q(project_name__icontains=q) | Q(description__icontains=q))
    status = (request.GET.get("status") or "").strip()
    if status:
        qs = qs.filter(status=status)
    sort = request.GET.get("sort", "updated")
    order = request.GET.get("order", "desc")
    sort_map = {
        "name": "project_name",
        "created": "created_at",
        "updated": "updated_at",
        "status": "status",
    }
    sort_field = sort_map.get(sort, "updated_at")
    if order == "asc":
        qs = qs.order_by(sort_field)
    else:
        qs = qs.order_by(f"-{sort_field}")

    paginator = Paginator(qs, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context.update({
        "projects": page_obj.object_list,
        "page_obj": page_obj,
        "paginator": paginator,
        "q": q,
        "status_filter": status,
        "sort": sort,
        "order": order,
        "status_choices": Project.Status.choices,
    })
    return render(request, "dashboard/projects.html", context)


@login_required
def analysis_view(request):
    """Requirement Analysis entry page (AI analysis arrives in Phases 7–9)."""
    context = _base_dashboard_context(
        request, active_nav="analysis", page_title="Requirement Analysis"
    )
    return render(request, "dashboard/analysis.html", context)


@login_required
def questions_view(request):
    """Clarification Questions page (generation arrives in Phase 14)."""
    context = _base_dashboard_context(
        request, active_nav="questions", page_title="Clarification Questions"
    )
    return render(request, "dashboard/questions.html", context)


@login_required
def dashboard_profile_view(request):
    """View and update basic profile details inside the dashboard layout."""
    context = _base_dashboard_context(request, active_nav="profile", page_title="My Profile")
    profile = context["profile"]

    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated successfully.")
            return redirect("dashboard:profile")
    else:
        form = ProfileUpdateForm(instance=profile)

    context["form"] = form
    return render(request, "dashboard/profile.html", context)


@login_required
def settings_view(request):
    """Account settings overview linking to profile edit, password reset, and logout."""
    context = _base_dashboard_context(request, active_nav="settings", page_title="Settings")
    return render(request, "dashboard/settings.html", context)
