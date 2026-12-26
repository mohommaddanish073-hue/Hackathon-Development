"""Pydantic schemas for the AI reply."""
from typing import List, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ChoiceIn(BaseModel):
    model_config = ConfigDict(extra="ignore")

    label: str = Field(min_length=1, max_length=90)
    description: str = Field(default="", max_length=260)
    effect: str = Field(default="", max_length=260)

    @field_validator("label", "description", "effect")
    @classmethod
    def _strip(cls, value: str) -> str:
        return (value or "").strip()


class PointIn(BaseModel):
    model_config = ConfigDict(extra="ignore")

    category: str = Field(min_length=1, max_length=90)
    value: Optional[str] = Field(default=None, max_length=600)
    status: Literal["confirmed", "unclear", "missing"]
    source_quote: Optional[str] = Field(default=None, max_length=800)
    reason: str = Field(default="", max_length=400)
    question: Optional[str] = Field(default=None, max_length=320)
    priority: int = Field(default=3, ge=1, le=6)
    choices: List[ChoiceIn] = Field(default_factory=list, max_length=4)

    @field_validator("category", "reason")
    @classmethod
    def _strip_required(cls, value: str) -> str:
        cleaned = (value or "").strip()
        if not cleaned:
            raise ValueError("must not be empty")
        return cleaned

    @field_validator("value", "source_quote", "question")
    @classmethod
    def _strip_optional(cls, value):
        if value is None:
            return None
        cleaned = value.strip()
        return cleaned or None


class AnalysisReply(BaseModel):
    model_config = ConfigDict(extra="ignore")

    project_title: str = Field(default="Untitled brief", max_length=140)
    project_type: str = Field(default="Other", max_length=40)
    overview: str = Field(default="", max_length=700)
    points: List[PointIn] = Field(default_factory=list, max_length=40)

    @field_validator("project_title", "project_type")
    @classmethod
    def _strip_title(cls, value: str) -> str:
        return (value or "").strip()

    @field_validator("overview")
    @classmethod
    def _strip_overview(cls, value: str) -> str:
        return (value or "").strip()


# --- Gemini wire schema -------------------------------------------------------
# Every field is required (no defaults) and nullable where needed. Gemini rejects
# response schemas that have many optional fields ("too many states for serving"),
# and without a schema the model invents its own key names (for example "quote"
# or "analysis"). The reply is parsed with these models, then checked again with
# AnalysisReply, which adds the limits and defaults used by the rest of the app.


class GeminiChoice(BaseModel):
    label: str
    description: str
    effect: str


class GeminiPoint(BaseModel):
    category: str
    value: Optional[str]
    status: Literal["confirmed", "unclear", "missing"]
    source_quote: Optional[str]
    reason: str
    question: Optional[str]
    priority: int
    choices: List[GeminiChoice]


class GeminiReply(BaseModel):
    project_title: str
    project_type: str
    overview: str
    points: List[GeminiPoint]
