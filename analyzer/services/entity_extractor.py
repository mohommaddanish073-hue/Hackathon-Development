"""Entity, date/deadline, and important phrase extraction (Phase 8)."""

from datetime import datetime, timedelta
import re
from typing import Any
from zoneinfo import ZoneInfo

APP_TIMEZONE = ZoneInfo("Asia/Kolkata")

CURRENCY_PATTERN = re.compile(
    r"(?:₹|Rs\.?\s*|INR\s*|\$|USD\s*|€|EUR\s*|£|GBP\s*)\s?\d[\d,]*(?:\.\d{1,2})?(?:\s*(?:k|K|lakh|lakhs|crore|million))?",
    flags=re.IGNORECASE,
)

VAGUE_DEADLINE_PATTERN = re.compile(
    r"\b(?:asap|as soon as possible|as quickly as possible|urgent(?:ly)?|soon|at the earliest|right away)\b",
    flags=re.IGNORECASE,
)

RELATIVE_DEADLINE_PATTERN = re.compile(
    r"\b(?:tomorrow|next week|next month|end of this month|end of the month|within\s+\d+\s+(?:day|days|week|weeks|month|months)|in\s+\d+\s+(?:day|days|week|weeks|month|months))\b",
    flags=re.IGNORECASE,
)

EXPLICIT_DATE_PATTERN = re.compile(
    r"\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|"
    r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|"
    r"jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
    r"\s+\d{1,2}(?:st|nd|rd|th)?(?:,?\s+\d{4})?|"
    r"\d{1,2}(?:st|nd|rd|th)?\s+"
    r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|"
    r"jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
    r"(?:,?\s+\d{4})?)\b",
    flags=re.IGNORECASE,
)

PHRASE_PATTERNS: list[tuple[str, re.Pattern]] = [
    (
        "project_type",
        re.compile(
            r"\b(?:e-?commerce\s+website|website|web\s+app(?:lication)?|mobile\s+app(?:lication)?|"
            r"android\s+app|ios\s+app|dashboard|portal|landing\s+page|api|software|system|platform|portfolio)\b",
            flags=re.IGNORECASE,
        ),
    ),
    (
        "design_preference",
        re.compile(
            r"\b(?:modern|attractive|beautiful|professional|stylish|minimal(?:ist)?|clean|dark\s+theme|responsive|figma\s+design)\b",
            flags=re.IGNORECASE,
        ),
    ),
    (
        "feature",
        re.compile(
            r"\b(?:payment\s+options?|payment\s+gateway|online\s+payments?|login|sign\s*up|registration|"
            r"authentication|admin\s+panel|cart|checkout|search|notifications?|reports?|analytics|chat|booking)\b",
            flags=re.IGNORECASE,
        ),
    ),
    (
        "constraint",
        re.compile(
            r"\b(?:python|django|flask|fastapi|react|bootstrap|postgresql|mysql|sqlite|aws|flutter|android|ios)\b",
            flags=re.IGNORECASE,
        ),
    ),
]


def extract_entities(doc, original_text: str) -> list[dict[str, Any]]:
    """Extract named entities using spaCy (when available) + currency fallback."""
    entities: list[dict[str, Any]] = []
    seen: set[tuple[str, int, int]] = set()

    if doc is not None:
        for ent in getattr(doc, "ents", ()):
            key = (ent.label_, ent.start_char, ent.end_char)
            if key not in seen:
                seen.add(key)
                entities.append(
                    {
                        "text": original_text[ent.start_char : ent.end_char],
                        "label": ent.label_,
                        "start": ent.start_char,
                        "end": ent.end_char,
                        "source": "spacy",
                    }
                )

    for match in CURRENCY_PATTERN.finditer(original_text):
        key = ("MONEY", match.start(), match.end())
        if key not in seen:
            seen.add(key)
            entities.append(
                {
                    "text": match.group(0),
                    "label": "MONEY",
                    "start": match.start(),
                    "end": match.end(),
                    "source": "rule",
                }
            )

    return entities


def _resolve_relative_date(expression: str, reference_dt: datetime) -> str | None:
    """Safely resolve unambiguous relative expressions using Asia/Kolkata."""
    lowered = expression.lower().strip()
    if lowered == "tomorrow":
        return (reference_dt + timedelta(days=1)).date().isoformat()

    match = re.match(r"^(?:within|in)\s+(\d+)\s+(day|days|week|weeks)$", lowered)
    if match:
        qty = int(match.group(1))
        unit = match.group(2)
        days = qty * 7 if "week" in unit else qty
        return (reference_dt + timedelta(days=days)).date().isoformat()

    return None


def extract_date_expressions(
    original_text: str, reference_dt: datetime | None = None
) -> list[dict[str, Any]]:
    """Detect explicit, relative, and vague deadline expressions without inventing dates."""
    if reference_dt is None:
        reference_dt = datetime.now(APP_TIMEZONE)

    results: list[dict[str, Any]] = []
    seen_spans: set[tuple[int, int]] = set()

    for match in EXPLICIT_DATE_PATTERN.finditer(original_text):
        span = (match.start(), match.end())
        seen_spans.add(span)
        results.append(
            {
                "original_text": match.group(0),
                "expression_type": "explicit",
                "resolved_date": None,
                "reference_date": reference_dt.date().isoformat(),
                "timezone": str(APP_TIMEZONE),
                "start": match.start(),
                "end": match.end(),
            }
        )

    for match in RELATIVE_DEADLINE_PATTERN.finditer(original_text):
        span = (match.start(), match.end())
        if span in seen_spans:
            continue
        seen_spans.add(span)
        results.append(
            {
                "original_text": match.group(0),
                "expression_type": "relative",
                "resolved_date": _resolve_relative_date(match.group(0), reference_dt),
                "reference_date": reference_dt.date().isoformat(),
                "timezone": str(APP_TIMEZONE),
                "start": match.start(),
                "end": match.end(),
            }
        )

    for match in VAGUE_DEADLINE_PATTERN.finditer(original_text):
        span = (match.start(), match.end())
        if span in seen_spans:
            continue
        seen_spans.add(span)
        results.append(
            {
                "original_text": match.group(0),
                "expression_type": "vague",
                # Never invent a calendar date for vague terms like ASAP.
                "resolved_date": None,
                "reference_date": reference_dt.date().isoformat(),
                "timezone": str(APP_TIMEZONE),
                "start": match.start(),
                "end": match.end(),
            }
        )

    results.sort(key=lambda item: item["start"])
    return results


def extract_important_phrases(original_text: str) -> list[dict[str, Any]]:
    """Lightweight rule-based extraction of potentially useful requirement phrases."""
    phrases: list[dict[str, Any]] = []
    seen: set[tuple[str, int, int]] = set()

    for phrase_type, pattern in PHRASE_PATTERNS:
        for match in pattern.finditer(original_text):
            key = (phrase_type, match.start(), match.end())
            if key not in seen:
                seen.add(key)
                phrases.append(
                    {
                        "text": match.group(0),
                        "type": phrase_type,
                        "start": match.start(),
                        "end": match.end(),
                    }
                )

    phrases.sort(key=lambda item: item["start"])
    return phrases
