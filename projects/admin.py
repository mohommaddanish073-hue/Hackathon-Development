"""Admin registration for the projects app."""

from django.contrib import admin

from .models import ClientRequest, Project


class ClientRequestInline(admin.StackedInline):
    model = ClientRequest
    can_delete = False
    extra = 0
    readonly_fields = ("created_at", "updated_at")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("project_name", "user", "project_category", "status", "updated_at")
    list_filter = ("status", "project_category", "created_at")
    search_fields = ("project_name", "user__email", "user__username")
    readonly_fields = ("created_at", "updated_at")
    inlines = [ClientRequestInline]


@admin.register(ClientRequest)
class ClientRequestAdmin(admin.ModelAdmin):
    list_display = ("project", "source_type", "created_at")
    list_filter = ("source_type", "created_at")
    search_fields = ("project__project_name", "original_text")
    readonly_fields = ("created_at", "updated_at")

