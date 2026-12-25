"""Database models for CLARUS projects and original client requests."""

from django.conf import settings
from django.db import models


class Project(models.Model):
    """Represents a single project submitted by a CLARUS user."""

    class Category(models.TextChoices):
        WEBSITE = "website", "Website / Web App"
        ECOMMERCE = "ecommerce", "E-commerce"
        MOBILE_APP = "mobile_app", "Mobile Application"
        DATA_ANALYTICS = "data_analytics", "Data Analytics / AI"
        API_BACKEND = "api_backend", "API / Backend"
        OTHER = "other", "Other"

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        SUBMITTED = "submitted", "Submitted"
        PROCESSING = "processing", "Processing"
        PROCESSED = "processed", "Processed"
        EXTRACTION_COMPLETED = "extraction_completed", "Extraction Completed"
        AMBIGUITY_COMPLETED = "ambiguity_completed", "Ambiguity Completed"
        FAILED = "failed", "Failed"
        ARCHIVED = "archived", "Archived"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="projects",
    )
    project_name = models.CharField(max_length=150)
    description = models.TextField(blank=True, default="")
    project_category = models.CharField(
        max_length=40,
        choices=Category.choices,
        blank=True,
        default="",
    )
    status = models.CharField(
        max_length=32,
        choices=Status.choices,
        default=Status.SUBMITTED,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at", "-created_at"]
        verbose_name = "Project"
        verbose_name_plural = "Projects"
        indexes = [
            models.Index(fields=["user", "status"]),
            models.Index(fields=["user", "-updated_at"]),
        ]

    def __str__(self) -> str:
        return f"{self.project_name} ({self.get_status_display()})"


class ClientRequest(models.Model):
    """Stores the original unmodified client request and optional context."""

    class SourceType(models.TextChoices):
        EMAIL = "email", "Email"
        WHATSAPP = "whatsapp", "WhatsApp / Chat"
        CONVERSATION = "conversation", "Direct Conversation"
        OTHER = "other", "Other"

    project = models.OneToOneField(
        Project,
        on_delete=models.CASCADE,
        related_name="client_request",
    )
    original_text = models.TextField()
    additional_context = models.TextField(blank=True, default="")
    source_type = models.CharField(
        max_length=30,
        choices=SourceType.choices,
        blank=True,
        default=SourceType.OTHER,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Client Request"
        verbose_name_plural = "Client Requests"

    def __str__(self) -> str:
        return f"Request for {self.project.project_name}"

