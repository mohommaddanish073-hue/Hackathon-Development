import uuid

from django.db import models


class Brief(models.Model):
    STATE_DRAFT = "draft"
    STATE_SAVED = "saved"
    STATE_CHOICES = [(STATE_DRAFT, "Draft"), (STATE_SAVED, "Saved")]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner_id = models.CharField(max_length=64, db_index=True)
    title = models.CharField(max_length=160)
    project_type = models.CharField(max_length=40, blank=True, default="")
    original_request = models.TextField()
    overview = models.TextField(blank=True, default="")
    state = models.CharField(max_length=10, choices=STATE_CHOICES, default=STATE_DRAFT)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    @property
    def state_label(self):
        return "Saved" if self.state == self.STATE_SAVED else "Draft"


class Point(models.Model):
    STATUS_CONFIRMED = "confirmed"
    STATUS_UNCLEAR = "unclear"
    STATUS_MISSING = "missing"
    STATUS_NA = "na"
    STATUS_CHOICES = [
        (STATUS_CONFIRMED, "Confirmed"),
        (STATUS_UNCLEAR, "Unclear"),
        (STATUS_MISSING, "Missing"),
        (STATUS_NA, "Not applicable"),
    ]
    SOURCE_CLIENT = "client"
    SOURCE_USER = "user"

    brief = models.ForeignKey(Brief, on_delete=models.CASCADE, related_name="points")
    category = models.CharField(max_length=120)
    value = models.TextField(blank=True, default="")
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default=STATUS_UNCLEAR)
    ai_status = models.CharField(max_length=12, choices=STATUS_CHOICES, default=STATUS_UNCLEAR)
    quote = models.TextField(blank=True, default="")
    quote_start = models.IntegerField(null=True, blank=True)
    quote_end = models.IntegerField(null=True, blank=True)
    reason = models.TextField(blank=True, default="")
    priority = models.IntegerField(default=3)
    choices = models.JSONField(default=list, blank=True)
    answer = models.TextField(blank=True, default="")
    answer_source = models.CharField(max_length=10, blank=True, default="")
    answer_at = models.DateTimeField(null=True, blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.category

    # --- Derived state -----------------------------------------------------
    def pending_proposals(self):
        return [p for p in self.proposals.all() if not p.agreed]

    @property
    def quote_verified(self):
        return bool(self.quote) and self.quote_start is not None and self.quote_end is not None

    @property
    def effective_key(self):
        """One of: confirmed, unclear, missing, na, proposed."""
        if self.status == self.STATUS_NA:
            return "na"
        if self.status == self.STATUS_CONFIRMED:
            return "confirmed"
        if self.status == self.STATUS_UNCLEAR:
            return "proposed" if self.pending_proposals() else "unclear"
        if self.status == self.STATUS_MISSING:
            return "proposed" if self.pending_proposals() else "missing"
        return "unclear"

    @property
    def effective_label(self):
        key = self.effective_key
        return {
            "confirmed": "Confirmed",
            "unclear": "Unclear",
            "proposed": "Unclear (proposed)",
            "missing": "Missing",
            "na": "Not applicable",
        }[key]

    @property
    def confirmed_value(self):
        """The value a client answer confirmed, else the stored value."""
        if self.answer_source == self.SOURCE_CLIENT and self.answer:
            return self.answer
        return self.value

    @property
    def display_name(self):
        value = self.confirmed_value
        if value and value.strip().lower() != self.category.strip().lower():
            return f"{self.category}: {value}"
        return self.category

    @property
    def is_open(self):
        return self.status in (self.STATUS_UNCLEAR, self.STATUS_MISSING)

    def restore_status(self):
        """Restore the previous status after removing an answer, proposal or NA.

        A point never returns to Confirmed without proof: a verified quote or a client answer.
        """
        if self.answer_source == self.SOURCE_CLIENT and self.answer:
            self.status = self.STATUS_CONFIRMED
            return
        if self.status in (self.STATUS_NA, self.STATUS_CONFIRMED):
            self.status = (
                self.ai_status
                if self.ai_status in (self.STATUS_CONFIRMED, self.STATUS_UNCLEAR, self.STATUS_MISSING)
                else self.STATUS_UNCLEAR
            )
        if self.status not in (self.STATUS_UNCLEAR, self.STATUS_MISSING):
            self.status = self.STATUS_UNCLEAR
        if self.status == self.STATUS_CONFIRMED and not self.quote_verified:
            self.status = self.STATUS_UNCLEAR


class Proposal(models.Model):
    point = models.ForeignKey(Point, on_delete=models.CASCADE, related_name="proposals")
    text = models.TextField()
    agreed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    agreed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["created_at", "id"]


class Question(models.Model):
    brief = models.ForeignKey(Brief, on_delete=models.CASCADE, related_name="questions")
    point = models.ForeignKey(
        Point, on_delete=models.CASCADE, related_name="questions", null=True, blank=True
    )
    text = models.TextField()
    order = models.IntegerField(default=0)
    is_custom = models.BooleanField(default=False)

    class Meta:
        ordering = ["order", "id"]


class ReferenceLink(models.Model):
    brief = models.ForeignKey(Brief, on_delete=models.CASCADE, related_name="links")
    point = models.ForeignKey(
        Point, on_delete=models.CASCADE, related_name="links", null=True, blank=True
    )
    url = models.URLField(max_length=500)
    note = models.CharField(max_length=240, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at", "id"]


class Section(models.Model):
    brief = models.ForeignKey(Brief, on_delete=models.CASCADE, related_name="sections")
    key = models.CharField(max_length=60)
    title = models.CharField(max_length=120)
    content = models.JSONField(default=dict, blank=True)
    auto_content = models.JSONField(default=dict, blank=True)
    is_edited = models.BooleanField(default=False)
    review_changed = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        constraints = [
            models.UniqueConstraint(fields=["brief", "key"], name="unique_section_key_per_brief")
        ]

    @property
    def items(self):
        if isinstance(self.content, dict):
            return self.content.get("items", [])
        return []

    @property
    def is_custom(self):
        return self.key.startswith("custom_")


class Change(models.Model):
    ACTOR_CLIENT = "client"
    ACTOR_USER = "user"
    point = models.ForeignKey(Point, on_delete=models.CASCADE, related_name="changes")
    old_value = models.TextField(blank=True, default="")
    new_value = models.TextField(blank=True, default="")
    old_status = models.CharField(max_length=12, blank=True, default="")
    new_status = models.CharField(max_length=12, blank=True, default="")
    actor = models.CharField(max_length=10, default=ACTOR_USER)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]
