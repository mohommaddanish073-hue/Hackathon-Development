"""Forms and input validation."""
from urllib.parse import urlparse

from django import forms
from django.conf import settings

from briefs.services.analysis import PROJECT_TYPES

PROJECT_TYPE_CHOICES = [("", "Auto-detect (default)")] + [(name, name) for name in PROJECT_TYPES]


class NewBriefForm(forms.Form):
    request_text = forms.CharField(
        label="Client request",
        required=False,
        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "rows": 8,
                "id": "id_request_text",
                "placeholder": "Paste the client's message here, for example on WhatsApp or email.",
                "data-counter": "request-counter",
                "maxlength": "5000",
            }
        ),
    )
    title = forms.CharField(
        label="Title",
        required=False,
        max_length=120,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_title",
                "placeholder": "Optional. AI suggests one if you leave it empty.",
                "maxlength": "120",
            }
        ),
    )
    project_type = forms.ChoiceField(
        label="Project type",
        required=False,
        choices=PROJECT_TYPE_CHOICES,
        widget=forms.Select(attrs={"class": "form-select", "id": "id_project_type"}),
    )

    def clean_request_text(self):
        text = (self.cleaned_data.get("request_text") or "").strip()
        if len(text) < 10:
            raise forms.ValidationError("Paste the client request. It needs at least 10 characters.")
        if len(text) > 5000:
            raise forms.ValidationError("The request is too long. Keep it under 5,000 characters.")
        return text

    def clean_title(self):
        return (self.cleaned_data.get("title") or "").strip()

    def clean_project_type(self):
        value = (self.cleaned_data.get("project_type") or "").strip()
        return value if value in PROJECT_TYPES else ""


def is_valid_http_url(url: str) -> bool:
    if not url or len(url) > 500 or any(ch.isspace() for ch in url):
        return False
    try:
        parsed = urlparse(url)
    except ValueError:
        return False
    return parsed.scheme in ("http", "https") and bool(parsed.netloc) and "." in parsed.netloc


def validate_links(urls, notes) -> tuple[list[tuple[str, str]], list[str]]:
    """Return valid (url, note) pairs and a list of error messages."""
    links, errors = [], []
    notes = list(notes) + [""] * max(0, len(urls) - len(notes))
    for index, raw in enumerate(urls):
        url = (raw or "").strip()
        note = (notes[index] or "").strip()
        if not url and not note:
            continue
        if not url:
            errors.append(f"Link {index + 1} needs a web address.")
            continue
        if not is_valid_http_url(url):
            errors.append(f"Link {index + 1} must start with http:// or https:// and be a full address.")
            continue
        if len(note) > 240:
            errors.append(f"Link {index + 1} note is too long. Keep it under 240 characters.")
            continue
        links.append((url, note))
    if len(links) > settings.MAX_REFERENCE_LINKS:
        errors.append(f"Add up to {settings.MAX_REFERENCE_LINKS} reference links.")
    return links, errors
