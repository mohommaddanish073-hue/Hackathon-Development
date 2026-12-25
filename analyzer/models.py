"""Database models for storing Phase 8–10 analysis results."""

from django.db import models

from projects.models import ClientRequest


class Analysis(models.Model):
    """Stores processing, AI extraction, and ambiguity results for a ClientRequest."""

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PROCESSING = "processing", "Processing"
        PROCESSED = "processed", "Processed"
        EXTRACTION_COMPLETED = "extraction_completed", "Extraction Completed"
        AMBIGUITY_COMPLETED = "ambiguity_completed", "Ambiguity Completed"
        FAILED = "failed", "Failed"

    client_request = models.OneToOneField(
        ClientRequest,
        on_delete=models.CASCADE,
        related_name="analysis",
    )
    status = models.CharField(
        max_length=32,
        choices=Status.choices,
        default=Status.PENDING,
    )
    # Phase 8 output (text processing, sentences, entities, dates, offsets)
    processed_data = models.JSONField(default=dict, blank=True)
    # Phase 9 output (Pydantic-validated Gemini extraction)
    extraction_data = models.JSONField(default=dict, blank=True)
    # Phase 10 output (Pydantic-validated ambiguity & contradiction report)
    ambiguity_data = models.JSONField(default=dict, blank=True)

    ai_model = models.CharField(max_length=100, blank=True, default="")
    extraction_validation_status = models.CharField(max_length=40, blank=True, default="")
    error_message = models.TextField(blank=True, default="")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Analysis"
        verbose_name_plural = "Analyses"
        indexes = [
            models.Index(fields=["status"]),
            models.Index(fields=["client_request"]),
        ]

    def __str__(self) -> str:
        return f"Analysis for {self.client_request.project.project_name} ({self.get_status_display()})"


class ExtractedRequirement(models.Model):
    """Individual requirement with verified evidence and ambiguity assessment."""

    class Classification(models.TextChoices):
        CONFIRMED = "confirmed", "Confirmed"
        UNCLEAR = "unclear", "Unclear"
        MISSING = "missing", "Missing"

    class Priority(models.TextChoices):
        HIGH = "high", "High"
        MEDIUM = "medium", "Medium"
        LOW = "low", "Low"

    class EvidenceStatus(models.TextChoices):
        EXACT = "exact", "Exact Match"
        APPROXIMATE = "approximate", "Approximate Match"
        NOT_FOUND = "not_found", "Needs Verification"
        NOT_APPLICABLE = "not_applicable", "Not Applicable"

    analysis = models.ForeignKey(
        Analysis,
        on_delete=models.CASCADE,
        related_name="requirements",
    )
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=80, blank=True, default="Functional")
    description = models.TextField(blank=True, default="")
    evidence_quote = models.TextField(blank=True, default="")
    evidence_start = models.IntegerField(null=True, blank=True)
    evidence_end = models.IntegerField(null=True, blank=True)
    evidence_status = models.CharField(
        max_length=20,
        choices=EvidenceStatus.choices,
        default=EvidenceStatus.NOT_APPLICABLE,
    )
    is_inferred = models.BooleanField(default=False)

    # Phase 11: preserve the original AI classification separately from any
    # user correction stored in `classification`.
    ai_classification = models.CharField(
        max_length=20,
        choices=Classification.choices,
        blank=True,
        default="",
    )

    classification = models.CharField(
        max_length=20,
        choices=Classification.choices,
        default=Classification.UNCLEAR,
    )
    priority = models.CharField(
        max_length=16,
        choices=Priority.choices,
        default=Priority.MEDIUM,
    )
    reason = models.TextField(blank=True, default="")
    missing_details = models.JSONField(default=list, blank=True)
    confidence = models.FloatField(null=True, blank=True)

    # Keeps raw AI output distinguishable from any future user edits.
    is_user_edited = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]
        verbose_name = "Extracted Requirement"
        verbose_name_plural = "Extracted Requirements"

    def __str__(self) -> str:
        return f"{self.name} [{self.classification}]"


class ClarificationQuestion(models.Model):
    """A clarification question generated for an Analysis (Phase 14)."""

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        ANSWERED = "answered", "Answered"
        SKIPPED = "skipped", "Skipped"
        RESOLVED = "resolved", "Resolved"

    class Priority(models.TextChoices):
        HIGH = "high", "High"
        MEDIUM = "medium", "Medium"
        LOW = "low", "Low"

    analysis = models.ForeignKey(
        Analysis,
        on_delete=models.CASCADE,
        related_name="questions",
    )
    related_requirement = models.ForeignKey(
        ExtractedRequirement,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="questions",
    )
    question_text = models.TextField()
    category = models.CharField(max_length=60, blank=True, default="General")
    priority = models.CharField(
        max_length=16,
        choices=Priority.choices,
        default=Priority.MEDIUM,
    )
    status = models.CharField(
        max_length=16,
        choices=Status.choices,
        default=Status.PENDING,
    )
    user_answer = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-priority", "id"]

    def __str__(self) -> str:
        return self.question_text[:60]


class ProjectBrief(models.Model):
    """An editable project brief generated from an Analysis (Phase 15)."""

    analysis = models.OneToOneField(
        Analysis,
        on_delete=models.CASCADE,
        related_name="brief",
    )
    title = models.CharField(max_length=200, blank=True, default="")
    # Structured sections stored as JSON for reliable rendering/editing.
    sections = models.JSONField(default=dict, blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    version = models.PositiveIntegerField(default=1)
    is_user_edited = models.BooleanField(default=False)

    def __str__(self) -> str:
        return self.title or f"Brief for {self.analysis}"


class ChecklistItem(models.Model):
    """A deliverables checklist item linked to a Project (Phase 16)."""

    class Status(models.TextChoices):
        NOT_STARTED = "not_started", "Not Started"
        IN_PROGRESS = "in_progress", "In Progress"
        COMPLETED = "completed", "Completed"
        BLOCKED = "blocked", "Blocked"

    class Priority(models.TextChoices):
        HIGH = "high", "High"
        MEDIUM = "medium", "Medium"
        LOW = "low", "Low"

    project = models.ForeignKey(
        "projects.Project",
        on_delete=models.CASCADE,
        related_name="checklist_items",
    )
    analysis = models.ForeignKey(
        Analysis,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="checklist_items",
    )
    related_requirement = models.ForeignKey(
        ExtractedRequirement,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="checklist_items",
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default="")
    category = models.CharField(max_length=60, blank=True, default="Planning")
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NOT_STARTED,
    )
    priority = models.CharField(
        max_length=16,
        choices=Priority.choices,
        default=Priority.MEDIUM,
    )
    is_user_added = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["id"]

    def __str__(self) -> str:
        return self.title

