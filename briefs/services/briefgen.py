"""Brief section generation. Sections the user has not edited follow the review."""
from briefs import models
from briefs.services import questions

SECTION_DEFS = [
    ("overview", "Overview"),
    ("objective", "Objective"),
    ("audience", "Audience"),
    ("deliverables", "Deliverables"),
    ("creative_direction", "Creative direction"),
    ("specifications", "Specifications"),
    ("references", "References"),
    ("deadline", "Deadline"),
    ("budget", "Budget"),
    ("revisions", "Revisions"),
    ("definition_of_done", "Definition of done"),
    ("outstanding_questions", "Outstanding questions"),
    ("unconfirmed_proposals", "Unconfirmed proposals"),
]
DEFAULT_KEYS = [key for key, _ in SECTION_DEFS]

_BUDGET = ("budget", "price", "cost", "how much")
_DEADLINE = ("deadline", "timeline", "due date", "delivery date", "launch date", "when")
_REVISIONS = ("revision", "rounds of change", "changes included")
_DONE = ("definition of done", "done when", "acceptance", "finished when", "sign off", "sign-off")
_CREATIVE = ("style", "visual", "colour", "color", "tone", "theme", "creative", "mood", "music", "caption")
_AUDIENCE = ("audience", "target", "customer")
_OBJECTIVE = ("purpose", "objective", "goal", "aim")
_SPECS = (
    "spec",
    "format",
    "dimension",
    "size",
    "length",
    "platform",
    "hosting",
    "domain",
    "payment method",
    "number of",
    "how many",
    "content",
    "photo",
    "description",
    "text owner",
    "language",
    "technology",
    "tool",
    "integration",
)


def section_for(category: str) -> str:
    text = (category or "").lower()
    if any(word in text for word in _BUDGET):
        return "budget"
    if any(word in text for word in _DEADLINE):
        return "deadline"
    if any(word in text for word in _REVISIONS):
        return "revisions"
    if any(word in text for word in _DONE):
        return "definition_of_done"
    if any(word in text for word in _CREATIVE):
        return "creative_direction"
    if any(word in text for word in _AUDIENCE):
        return "audience"
    if any(word in text for word in _OBJECTIVE):
        return "objective"
    if any(word in text for word in _SPECS):
        return "specifications"
    return "deliverables"


def _item_text(point) -> str:
    category = point.category.strip()
    value = (point.confirmed_value or "").strip()
    if value and value.lower() != category.lower():
        return f"{category}: {value}"
    return category


def build_generated(brief: models.Brief) -> dict[str, dict]:
    """Return the generated content for each default section."""
    points = list(brief.points.all())
    confirmed = [point for point in points if point.status == models.Point.STATUS_CONFIRMED]
    buckets = {key: [] for key in DEFAULT_KEYS}

    for point in confirmed:
        key = section_for(point.category)
        if key == "deliverables":
            buckets[key].append({"text": _item_text(point), "done_when": ""})
        else:
            buckets[key].append({"text": _item_text(point), "done_when": ""})

    buckets["overview"] = [{"text": brief.overview.strip(), "done_when": ""}] if brief.overview.strip() else []

    link_items = []
    for link in brief.links.all():
        text = link.url if not link.note else f"{link.url} \u2014 {link.note}"
        link_items.append({"text": text, "done_when": ""})
    buckets["references"] = link_items

    open_questions = questions.visible_questions(brief)
    buckets["outstanding_questions"] = [
        {"text": question.text, "done_when": ""} for question in open_questions if not question.is_custom
    ]

    proposals = []
    for point in points:
        for proposal in point.pending_proposals():
            proposals.append({"text": f"{point.category}: {proposal.text}", "done_when": ""})
    buckets["unconfirmed_proposals"] = proposals

    generated = {}
    for key, _title in SECTION_DEFS:
        items = buckets.get(key, [])
        generated[key] = {"items": [item for item in items if item.get("text")]}
    return generated


def sync_sections(brief: models.Brief, force: bool = False):
    """Update sections from the review. Edited sections are never overwritten."""
    generated = build_generated(brief)
    existing = {section.key: section for section in brief.sections.all()}

    order = 0
    for key, title in SECTION_DEFS:
        content = generated[key]
        section = existing.get(key)
        if section is None:
            models.Section.objects.create(
                brief=brief, key=key, title=title, content=content, auto_content=content, order=order
            )
        else:
            if force or not section.is_edited:
                section.content = content
                section.auto_content = content
                section.is_edited = False
                section.review_changed = False
            elif content != section.auto_content:
                section.review_changed = True
            section.order = order
            section.save()
        order += 1

    for section in existing.values():
        if section.is_custom:
            section.order = order
            section.save()
            order += 1


def latest_content(brief: models.Brief) -> dict[str, dict]:
    return build_generated(brief)


def save_sections(brief: models.Brief, payload: list[dict]):
    """Save editor content. payload: [{key, title, items:[{text, done_when}]}]."""
    generated = build_generated(brief)
    existing = {section.key: section for section in brief.sections.all()}
    default_rank = {key: index for index, (key, _title) in enumerate(SECTION_DEFS)}

    posted_keys = set()
    custom_order = len(SECTION_DEFS)
    for entry in payload:
        key = (entry.get("key") or "").strip()
        title = (entry.get("title") or "").strip()[:120]
        items = []
        for item in entry.get("items") or []:
            text = (item.get("text") or "").strip()
            done_when = (item.get("done_when") or "").strip()
            if text or done_when:
                items.append({"text": text, "done_when": done_when})
        content = {"items": items}

        if key in existing:
            section = existing[key]
            posted_keys.add(key)
            if section.is_custom:
                section.title = title or section.title
                section.content = content
                section.is_edited = True
                section.review_changed = False
                section.save()
            else:
                auto = generated.get(key, {"items": []})
                section.content = content
                section.is_edited = content != auto
                section.review_changed = False
                if not section.is_edited:
                    section.auto_content = content
                section.save()
        elif key.startswith("custom_"):
            models.Section.objects.create(
                brief=brief,
                key=key,
                title=title or "New section",
                content=content,
                auto_content={"items": []},
                is_edited=True,
                order=custom_order,
            )
            posted_keys.add(key)
            custom_order += 1

    # Custom sections removed in the editor are deleted. Default sections are kept.
    for key, section in existing.items():
        if section.is_custom and key not in posted_keys:
            section.delete()

    if payload:
        temp = {entry.get("key"): entry for entry in payload}
        for key, section in existing.items():
            if key in default_rank and key in temp:
                section.order = default_rank[key]
                section.save()


def use_latest(brief: models.Brief, key: str):
    generated = build_generated(brief).get(key)
    if generated is None:
        return False
    section = brief.sections.filter(key=key).first()
    if section is None:
        return False
    section.content = generated
    section.auto_content = generated
    section.is_edited = False
    section.review_changed = False
    section.save()
    return True
