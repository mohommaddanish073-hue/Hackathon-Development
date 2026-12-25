"""Phase 16 Deliverables Checklist Generator.

Converts confirmed requirements and agreed deliverables into an actionable
checklist. Unresolved items are not turned into committed tasks.
"""

from typing import Any

CATEGORY_KEYWORDS = [
    ("design", "Design"),
    ("ui", "Design"),
    ("frontend", "Frontend"),
    ("backend", "Backend"),
    ("api", "Backend"),
    ("database", "Backend"),
    ("integrat", "Integration"),
    ("payment", "Integration"),
    ("test", "Testing"),
    ("deploy", "Deployment"),
    ("doc", "Documentation"),
    ("plan", "Planning"),
]


def _category_for(title: str) -> str:
    lowered = title.lower()
    for keyword, category in CATEGORY_KEYWORDS:
        if keyword in lowered:
            return category
    return "Planning"


def generate_checklist_items(analysis) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    seen: set[str] = set()

    for req in analysis.requirements.all():
        if req.classification != "confirmed":
            continue
        title = req.name
        key = title.lower()
        if key in seen:
            continue
        seen.add(key)
        items.append(
            {
                "title": title,
                "description": req.reason or "",
                "category": _category_for(title),
                "priority": req.priority,
                "related_requirement_id": req.id,
            }
        )

    brief = getattr(analysis, "brief", None)
    if brief:
        for deliverable in (brief.sections.get("deliverables") or []):
            if not deliverable or deliverable == "To Be Confirmed.":
                continue
            key = deliverable.lower()
            if key in seen:
                continue
            seen.add(key)
            items.append(
                {
                    "title": deliverable,
                    "description": "Deliverable from project brief.",
                    "category": _category_for(deliverable),
                    "priority": "medium",
                    "related_requirement_id": None,
                }
            )

    if not items:
        items.append(
            {
                "title": "Review and confirm project scope",
                "description": "No confirmed requirements yet; review the analysis first.",
                "category": "Planning",
                "priority": "high",
                "related_requirement_id": None,
            }
        )

    return items