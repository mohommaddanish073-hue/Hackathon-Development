"""Phase 9 AI Requirement Extraction Service.

Uses Gemini via `gemini_client`, validates JSON strictly with Pydantic,
and verifies every evidence phrase against `original_text`.
"""

import json
import logging
from typing import Any

from pydantic import ValidationError

from analyzer.schemas.extraction import (
    EvidenceReference,
    ProjectExtraction,
)

from .evidence_validator import verify_evidence
from .gemini_client import GeminiClientError, generate_json

logger = logging.getLogger(__name__)

SYSTEM_INSTRUCTION = """You are CLARUS, an evidence-based project requirement extraction assistant.

Your strict rules:
1. Extract ONLY information supported by the provided client request (and clearly label any additional context).
2. NEVER invent features, budgets, deadlines, technologies, or standard website pages.
3. Preserve exact wording for every `evidence` field by quoting directly from ORIGINAL_CLIENT_REQUEST.
4. Keep vague terms (like "modern", "fast", "user-friendly", "ASAP") intact — do not guess specifications.
5. Use null or empty arrays [] for information that is not mentioned.
6. Flag any contradictory statements inside `contradictions_raw`.
7. Mark anything inferred rather than explicitly requested with `is_inferred: true`.
8. Return ONLY valid JSON matching the requested schema.
"""


def _build_user_prompt(
    original_text: str,
    additional_context: str,
    processed_data: dict[str, Any],
) -> str:
    payload = {
        "ORIGINAL_CLIENT_REQUEST": original_text,
        "ADDITIONAL_CONTEXT_SEPARATE": additional_context or "",
        "NLP_SENTENCES": [s.get("text", "") for s in processed_data.get("sentences", [])],
        "DETECTED_DATE_EXPRESSIONS": processed_data.get("date_expressions", []),
        "DETECTED_ENTITIES": processed_data.get("entities", []),
    }
    schema_hint = {
        "project_info": {
            "project_type": "string or null",
            "purpose": "string or null",
            "business_domain": "string or null",
            "target_audience": "string or null",
            "intended_platform": "string or null",
            "evidence": "exact quote from ORIGINAL_CLIENT_REQUEST",
        },
        "functional_requirements": [
            {
                "name": "string",
                "category": "Functional|Integration|Other",
                "description": "string",
                "evidence": "exact quote from ORIGINAL_CLIENT_REQUEST",
                "is_inferred": False,
            }
        ],
        "non_functional_requirements": [
            {
                "name": "string",
                "category": "Non-Functional|Design|Other",
                "description": "string",
                "evidence": "exact quote from ORIGINAL_CLIENT_REQUEST",
                "is_inferred": False,
            }
        ],
        "constraints": [
            {
                "constraint_type": "budget|deadline|technology|platform|other",
                "value": "string",
                "evidence": "exact quote from ORIGINAL_CLIENT_REQUEST",
            }
        ],
        "deliverables": [
            {
                "name": "string",
                "description": "string",
                "evidence": "exact quote from ORIGINAL_CLIENT_REQUEST",
            }
        ],
        "date_expressions": [
            {
                "original_text": "string",
                "expression_type": "explicit|relative|vague",
                "resolved_date": "YYYY-MM-DD or null",
            }
        ],
        "explicit_assumptions": [],
        "dependencies": [],
        "unresolved_details": [],
        "contradictions_raw": [],
    }
    return (
        "Analyze the JSON input below and return ONLY valid JSON matching the schema.\n\n"
        f"INPUT:\n{json.dumps(payload, ensure_ascii=False, indent=2)}\n\n"
        f"OUTPUT_SCHEMA:\n{json.dumps(schema_hint, indent=2)}"
    )


def _attach_evidence_verification(
    extraction: ProjectExtraction, original_text: str
) -> ProjectExtraction:
    """Verify every extracted quote against `original_text` and attach offsets."""
    for group in (
        extraction.functional_requirements,
        extraction.non_functional_requirements,
        extraction.constraints,
        extraction.deliverables,
    ):
        for item in group:
            verified = verify_evidence(original_text, item.evidence)
            item.evidence_ref = EvidenceReference(**verified)
    return extraction


def extract_requirements(
    original_text: str,
    additional_context: str = "",
    processed_data: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Call Gemini, validate with Pydantic, and verify evidence against original_text."""
    processed_data = processed_data or {}
    user_prompt = _build_user_prompt(original_text, additional_context, processed_data)

    max_validation_attempts = 2
    last_error_msg = ""
    model_used = ""

    for attempt in range(max_validation_attempts):
        try:
            raw_json, model_used = generate_json(SYSTEM_INSTRUCTION, user_prompt)
            parsed = json.loads(raw_json)
            extraction = ProjectExtraction.model_validate(parsed)
            extraction = _attach_evidence_verification(extraction, original_text)
            return {
                "status": "completed",
                "model": model_used,
                "validation_status": "valid",
                "data": extraction.model_dump(),
                "error": "",
            }
        except GeminiClientError as exc:
            return {
                "status": "failed",
                "model": model_used,
                "validation_status": "api_error",
                "data": {},
                "error": str(exc),
                "is_config_error": exc.is_config_error,
            }
        except (json.JSONDecodeError, ValidationError) as exc:
            last_error_msg = f"AI output failed validation ({type(exc).__name__})."
            logger.warning("Extraction validation attempt %d failed: %s", attempt + 1, type(exc).__name__)
            continue

    return {
        "status": "failed",
        "model": model_used,
        "validation_status": "invalid_output",
        "data": {},
        "error": last_error_msg or "AI output could not be validated.",
    }
