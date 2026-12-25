"""Forms for Phase 7 Client Request Input."""

from django import forms
from django.core.exceptions import ValidationError

from .models import ClientRequest, Project

MIN_REQUEST_LENGTH = 20
MAX_REQUEST_LENGTH = 10000
MAX_CONTEXT_LENGTH = 3000


class ClientRequestForm(forms.Form):
    """Validates a new project name, original client request, and optional details."""

    project_name = forms.CharField(
        max_length=150,
        required=True,
        error_messages={
            "required": "Please enter a project name.",
            "max_length": "Project name cannot exceed 150 characters.",
        },
    )
    project_category = forms.ChoiceField(
        choices=[("", "Select a category (optional)")] + list(Project.Category.choices),
        required=False,
    )
    source_type = forms.ChoiceField(
        choices=ClientRequest.SourceType.choices,
        required=False,
        initial=ClientRequest.SourceType.OTHER,
    )
    original_text = forms.CharField(
        widget=forms.Textarea,
        required=True,
        strip=False,  # Preserve original formatting/indentation in client text.
        error_messages={
            "required": "Please paste or describe the original client request.",
        },
    )
    additional_context = forms.CharField(
        widget=forms.Textarea,
        required=False,
        strip=False,
        max_length=MAX_CONTEXT_LENGTH,
        error_messages={
            "max_length": f"Additional context cannot exceed {MAX_CONTEXT_LENGTH} characters.",
        },
    )

    def clean_project_name(self) -> str:
        name = " ".join(self.cleaned_data["project_name"].split())
        if len(name) < 3:
            raise ValidationError("Project name must be at least 3 characters long.")
        return name

    def clean_original_text(self) -> str:
        raw_text = self.cleaned_data["original_text"]
        meaningful_length = len(raw_text.strip())
        if meaningful_length == 0:
            raise ValidationError("Original client message cannot be empty or whitespace only.")
        if meaningful_length < MIN_REQUEST_LENGTH:
            raise ValidationError(
                f"Please enter at least {MIN_REQUEST_LENGTH} characters so CLARUS has enough detail to analyse."
            )
        if len(raw_text) > MAX_REQUEST_LENGTH:
            raise ValidationError(
                f"Original client message cannot exceed {MAX_REQUEST_LENGTH} characters."
            )
        return raw_text

    def clean_additional_context(self) -> str:
        context = self.cleaned_data.get("additional_context", "")
        if len(context) > MAX_CONTEXT_LENGTH:
            raise ValidationError(
                f"Additional context cannot exceed {MAX_CONTEXT_LENGTH} characters."
            )
        return context

    def clean_source_type(self) -> str:
        return self.cleaned_data.get("source_type") or ClientRequest.SourceType.OTHER
