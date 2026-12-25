"""Admin registration for analyzer models."""

from django.contrib import admin

from .models import (
    Analysis,
    ChecklistItem,
    ClarificationQuestion,
    ExtractedRequirement,
    ProjectBrief,
)


class ExtractedRequirementInline(admin.TabularInline):
    model = ExtractedRequirement
    extra = 0
    readonly_fields = (
        "name",
        "category",
        "classification",
        "priority",
        "evidence_status",
        "confidence",
    )


@admin.register(Analysis)
class AnalysisAdmin(admin.ModelAdmin):
    list_display = ("client_request", "status", "ai_model", "extraction_validation_status", "updated_at")
    list_filter = ("status", "extraction_validation_status", "created_at")
    readonly_fields = ("created_at", "updated_at")
    inlines = [ExtractedRequirementInline]


@admin.register(ClarificationQuestion)
class ClarificationQuestionAdmin(admin.ModelAdmin):
    list_display = ("analysis", "category", "priority", "status", "created_at")
    list_filter = ("status", "priority", "category")


@admin.register(ProjectBrief)
class ProjectBriefAdmin(admin.ModelAdmin):
    list_display = ("analysis", "title", "version", "is_user_edited", "updated_at")


@admin.register(ChecklistItem)
class ChecklistItemAdmin(admin.ModelAdmin):
    list_display = ("project", "title", "category", "priority", "status", "updated_at")
    list_filter = ("status", "priority", "category")

