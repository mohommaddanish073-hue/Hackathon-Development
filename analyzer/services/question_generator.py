"""Phase 14 Clarification Question Generator.

Generates simple, specific questions from unclear requirements, missing
information and contradictions. Uses deterministic rules so tests do not need
a live Gemini API key. Gemini can be used for wording improvements later.
"""

from typing import Any

CATEGORY_MAP = {
    "design": "Design",
    "performance": "Functionality",
    "usability": "Functionality",
    "deadline": "Timeline",
    "payment": "Integrations",
    "modern": "Design",
}

QUESTION_TEMPLATES = {
    "subjective_design": "Can you share a design reference or preferred style (for example, colours, layout or example websites)?",
    "vague_performance": "What performance target should we aim for (for example, page load time or number of users)?",
    "vague_usability": "Which devices or user flows should we prioritise for ease of use?",
    "vague_deadline": "What is your exact expected delivery date or milestone schedule?",
    "unspecified_integration": "Which payment methods or providers should customers be able to use?",
    "unverified_evidence": "Can you confirm the exact wording or source for this requirement?",
}


def _priority_for(priority: str) -> str:
    return priority if priority in {"high", "medium", "low"} else "medium"


def generate_questions(
    original_text: str,
    ambiguity_data: dict[str, Any],
) -> list[dict[str, Any]]:
    """Return a list of question dicts ready to be saved as ClarificationQuestion."""
    questions: list[dict[str, Any]] = []
    seen: set[str] = set()

    for assessment in ambiguity_data.get("assessments", []):
        if assessment.get("status") != "unclear":
            continue
        name = assessment.get("requirement", "")
        flags = assessment.get("rule_flags", []) or []
        template = None
        for flag in flags:
            if flag in QUESTION_TEMPLATES:
                template = QUESTION_TEMPLATES[flag]
                break
        if template is None:
            missing = assessment.get("missing_details", []) or []
            if missing:
                template = f"Could you clarify: {missing[0]}?"
            else:
                template = f"Could you provide more details about '{name}'?"

        key = template.lower()
        if key in seen:
            continue
        seen.add(key)

        category = "General"
        lowered = name.lower()
        for keyword, cat in CATEGORY_MAP.items():
            if keyword in lowered:
                category = cat
                break

        questions.append(
            {
                "question_text": template,
                "category": category,
                "priority": _priority_for(assessment.get("priority", "medium")),
                "related_requirement_name": name,
                "status": "pending",
            }
        )

    for missing in ambiguity_data.get("missing_information", []):
        name = missing.get("name", "")
        template = f"{missing.get('reason', '')} Could you provide this detail?".strip()
        if not template or template == "Could you provide this detail?":
            template = f"Could you provide details about: {name}?"
        key = template.lower()
        if key in seen:
            continue
        seen.add(key)
        questions.append(
            {
                "question_text": template,
                "category": missing.get("category", "Project Info"),
                "priority": _priority_for(missing.get("priority", "medium")),
                "related_requirement_name": None,
                "status": "pending",
            }
        )

    for contradiction in ambiguity_data.get("contradictions", []):
        template = f"The request contains conflicting statements: '{contradiction.get('statement_a')}' vs '{contradiction.get('statement_b')}'. Which one is correct?"
        key = template.lower()
        if key in seen:
            continue
        seen.add(key)
        questions.append(
            {
                "question_text": template,
                "category": "Project Scope",
                "priority": "high",
                "related_requirement_name": None,
                "status": "pending",
            }
        )

    return questions