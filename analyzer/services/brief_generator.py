"""Phase 15 Project Brief Generator.

Builds a structured, editable project brief from confirmed requirements,
verified evidence and any answered clarification questions. Unresolved items
are explicitly labelled 'To Be Confirmed' instead of being presented as facts.
"""

from typing import Any

from projects.models import Project


def _confirmed_items(analysis) -> list:
    return [r for r in analysis.requirements.all() if r.classification == "confirmed"]


def _unclear_items(analysis) -> list:
    return [r for r in analysis.requirements.all() if r.classification == "unclear"]


def _missing_items(analysis) -> list:
    return [r for r in analysis.requirements.all() if r.classification == "missing"]


def generate_brief(analysis) -> dict[str, Any]:
    project = analysis.client_request.project
    confirmed = _confirmed_items(analysis)
    unclear = _unclear_items(analysis)
    missing = _missing_items(analysis)

    answers = []
    for q in analysis.questions.all():
        if q.status == "answered" and q.user_answer.strip():
            answers.append(f"Q: {q.question_text}\nA: {q.user_answer.strip()}")

    functional = [r.name for r in confirmed if "functional" in (r.category or "").lower() or r.category in {"Functional", "Integration", "Deliverable"}]
    non_functional = [r.name for r in confirmed if r not in functional and r.category not in {"Functional", "Integration", "Deliverable"}]

    sections = {
        "title": project.project_name,
        "project_overview": (
            f"This brief summarises the requirements for '{project.project_name}'. "
            f"It is based on the original client request and CLARUS analysis."
        ),
        "project_objective": "Deliver the project described in the original client request.",
        "business_context": analysis.extraction_data.get("project_info", {}).get("business_domain") or "Not specified.",
        "target_audience": analysis.extraction_data.get("project_info", {}).get("target_audience") or "To Be Confirmed.",
        "confirmed_functional_requirements": [r.name for r in confirmed if r.category in {"Functional", "Integration", "Deliverable", "Constraint"}] or [r.name for r in confirmed],
        "confirmed_non_functional_requirements": [r.name for r in confirmed if r.category in {"Non-Functional", "Design"}],
        "design_requirements": [r.name for r in confirmed if r.category == "Design"],
        "technical_constraints": [r.name for r in confirmed if r.category == "Constraint"],
        "deliverables": [d.get("name") for d in (analysis.extraction_data.get("deliverables") or []) if d.get("name")],
        "timeline": "To Be Confirmed." if not any(r.category == "Constraint" and "deadline" in r.name.lower() for r in confirmed) else "See confirmed constraints.",
        "dependencies": analysis.extraction_data.get("dependencies") or [],
        "unresolved_questions": [r.name for r in (unclear + missing)],
        "assumptions": ["Items labelled 'To Be Confirmed' are not yet agreed."],
        "additional_notes": "\n".join(answers) if answers else "No clarification answers recorded yet.",
    }

    # Ensure deliverables not empty
    if not sections["deliverables"]:
        sections["deliverables"] = ["To Be Confirmed."]

    return sections