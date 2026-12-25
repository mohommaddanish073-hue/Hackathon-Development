"""Admin registration for the accounts app."""

from django.contrib import admin

from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "user", "role", "created_at")
    list_filter = ("role", "created_at")
    search_fields = ("full_name", "user__email", "user__username")
    readonly_fields = ("created_at",)

