"""Phase 11 Requirement Classification Service.

Consolidates Phase 9 extraction and Phase 10 ambiguity output into a final,
validated classification for each requirement. The original AI classification is
preserved separately so user edits never overwrite it.
"""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class RequirementClassification(BaseModel):
    model_config = ConfigDict(extra="ignore")

    requirement: str = Field(..., min_length=1, max_length=200)
    category: str = "Functional"
    classification: str  # confirmed | unclear | missing
    evidence: str | None = None
    reason: str = ""
    confidence: float | None = Field(default=None, ge=0.0, le=1.0)


def finalise_classifications(
    extraction_data: dict[str, Any],
    ambiguity_data: dict[str, Any],
) -> list[dict[str, Any]]:
    """Return validated final classifications from ambiguity assessments + missing info."""
    results: list[dict[str, Any]] = []

    for assessment in ambiguity_data.get("assessments", []):
        rc = RequirementClassification(
            requirement=assessment["requirement"],
            category=assessment.get("category", "Functional"),
            classification=assessment["status"],
            evidence=assessment.get("evidence"),
            reason=assessment.get("reason", ""),
            confidence=assessment.get("confidence"),
        )
        results.append(rc.model_dump())

    for missing in ambiguity_data.get("missing_information", []):
        rc = RequirementClassification(
            requirement=missing["name"],
            category=missing.get("category", "Project Info"),
            classification="missing",
            evidence=None,
            reason=missing.get("reason", ""),
            confidence=None,
        )
        results.append(rc.model_dump())

    return results