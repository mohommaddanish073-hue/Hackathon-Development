"""Pydantic schemas for Phase 10 ambiguity detection."""

from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class PriorityAssessment(BaseModel):
    """Context-aware priority level for an unclear or missing item."""

    model_config = ConfigDict(extra="ignore")

    level: Literal["high", "medium", "low"] = "medium"
    rationale: str = ""


class AmbiguityAssessment(BaseModel):
    """Assessment of a single extracted requirement."""

    model_config = ConfigDict(extra="ignore")

    requirement: str = Field(..., min_length=1, max_length=200)
    category: str = "Functional"
    evidence: Optional[str] = None
    evidence_status: Literal["exact", "approximate", "not_found", "not_applicable"] = (
        "not_applicable"
    )
    status: Literal["confirmed", "unclear", "missing"]
    reason: str = Field(..., min_length=1)
    missing_details: list[str] = Field(default_factory=list)
    priority: Literal["high", "medium", "low"] = "medium"
    confidence: Optional[float] = Field(default=None, ge=0.0, le=1.0)
    rule_flags: list[str] = Field(default_factory=list)


class MissingInformation(BaseModel):
    """A relevant project-level detail not mentioned in the client request."""

    model_config = ConfigDict(extra="ignore")

    name: str
    category: str = "Project Info"
    evidence: Optional[str] = None  # Always None / "Not mentioned"
    reason: str
    priority: Literal["high", "medium", "low"] = "medium"
    relevance_note: str = ""


class Contradiction(BaseModel):
    """Two conflicting statements found in the client request."""

    model_config = ConfigDict(extra="ignore")

    statement_a: str
    evidence_a: str
    statement_b: str
    evidence_b: str
    explanation: str
    priority: Literal["high", "medium", "low"] = "high"


class AmbiguityReport(BaseModel):
    """Full structured Phase 10 output ready for Phase 11."""

    model_config = ConfigDict(extra="ignore")

    assessments: list[AmbiguityAssessment] = Field(default_factory=list)
    missing_information: list[MissingInformation] = Field(default_factory=list)
    contradictions: list[Contradiction] = Field(default_factory=list)
    summary: dict[str, int] = Field(default_factory=dict)
