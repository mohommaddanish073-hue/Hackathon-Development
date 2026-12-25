"""Pydantic schemas for Phase 9 AI requirement extraction."""

from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class EvidenceReference(BaseModel):
    """Exact phrase from the original client request supporting an extraction."""

    model_config = ConfigDict(extra="ignore")

    quote: str = ""
    start: Optional[int] = None
    end: Optional[int] = None
    validation_status: Literal["exact", "approximate", "not_found", "not_applicable"] = (
        "not_applicable"
    )


class RequirementExtraction(BaseModel):
    """A single functional or non-functional requirement extracted from client text."""

    model_config = ConfigDict(extra="ignore")

    name: str = Field(..., min_length=1, max_length=200)
    category: Literal[
        "Functional",
        "Non-Functional",
        "Constraint",
        "Deliverable",
        "Project Info",
        "Integration",
        "Design",
        "Other",
    ] = "Functional"
    description: str = ""
    evidence: str = ""
    is_inferred: bool = False
    evidence_ref: Optional[EvidenceReference] = None


class ProjectConstraint(BaseModel):
    """Explicit constraint such as budget, deadline, or technology."""

    model_config = ConfigDict(extra="ignore")

    constraint_type: Literal["budget", "deadline", "technology", "platform", "other"] = "other"
    value: str
    evidence: str = ""
    evidence_ref: Optional[EvidenceReference] = None


class Deliverable(BaseModel):
    """Explicitly requested project deliverable."""

    model_config = ConfigDict(extra="ignore")

    name: str
    description: str = ""
    evidence: str = ""
    evidence_ref: Optional[EvidenceReference] = None


class DateExpression(BaseModel):
    """Date or deadline expression referenced in the request."""

    model_config = ConfigDict(extra="ignore")

    original_text: str
    expression_type: Literal["explicit", "relative", "vague"] = "vague"
    resolved_date: Optional[str] = None


class ProjectInfo(BaseModel):
    """High-level project metadata supported by the request."""

    model_config = ConfigDict(extra="ignore")

    project_type: Optional[str] = None
    purpose: Optional[str] = None
    business_domain: Optional[str] = None
    target_audience: Optional[str] = None
    intended_platform: Optional[str] = None
    evidence: str = ""


class ProjectExtraction(BaseModel):
    """Complete structured extraction returned by Phase 9."""

    model_config = ConfigDict(extra="ignore")

    project_info: ProjectInfo = Field(default_factory=ProjectInfo)
    functional_requirements: list[RequirementExtraction] = Field(default_factory=list)
    non_functional_requirements: list[RequirementExtraction] = Field(default_factory=list)
    constraints: list[ProjectConstraint] = Field(default_factory=list)
    deliverables: list[Deliverable] = Field(default_factory=list)
    date_expressions: list[DateExpression] = Field(default_factory=list)
    explicit_assumptions: list[str] = Field(default_factory=list)
    dependencies: list[str] = Field(default_factory=list)
    unresolved_details: list[str] = Field(default_factory=list)
    contradictions_raw: list[str] = Field(default_factory=list)
