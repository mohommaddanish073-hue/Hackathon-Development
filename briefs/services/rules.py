"""Rule based findings with spaCy's blank English pipeline (no model download)."""
import re

import spacy

# Editable list of vague words (section 7).
VAGUE_WORDS = [
    "modern",
    "simple",
    "clean",
    "attractive",
    "professional",
    "nice",
    "futuristic",
    "soon",
    "quickly",
    "urgent",
    "ASAP",
    "as soon as possible",
    "a few",
    "some",
    "cheap",
    "affordable",
]

_nlp = None


def get_nlp():
    global _nlp
    if _nlp is None:
        nlp = spacy.blank("en")
        nlp.add_pipe("sentencizer")
        _nlp = nlp
    return _nlp


def split_sentences(text: str) -> list[dict]:
    doc = get_nlp()(text or "")
    return [
        {"text": sent.text.strip(), "start": sent.start_char, "end": sent.end_char}
        for sent in doc.sents
        if sent.text.strip()
    ]


def find_vague_words(text: str) -> list[dict]:
    found = []
    seen = set()
    for word in VAGUE_WORDS:
        pattern = r"(?<![\w-])" + re.escape(word) + r"(?![\w-])"
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            key = match.start()
            if key in seen:
                continue
            seen.add(key)
            found.append(
                {"word": match.group(0), "start": match.start(), "end": match.end()}
            )
    found.sort(key=lambda item: item["start"])
    return found


_MONTHS = (
    "january|february|march|april|may|june|july|august|september|october|november|december|"
    "jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec"
)
_WEEKDAYS = "monday|tuesday|wednesday|thursday|friday|saturday|sunday|mon|tue|tues|wed|thu|thur|thurs|fri|sat|sun"

_DATE_PATTERNS = [
    rf"\b\d{{1,2}}(?:st|nd|rd|th)?\s+(?:of\s+)?(?:{_MONTHS})\.?(?:,?\s*\d{{4}})?\b",
    rf"\b(?:{_MONTHS})\.?\s+\d{{1,2}}(?:st|nd|rd|th)??(?:,?\s*\d{{4}})?\b",
    r"\b\d{1,2}[/.\-]\d{1,2}[/.\-]\d{2,4}\b",
    r"\b\d{4}-\d{1,2}-\d{1,2}\b",
    rf"\b(?:by|before|until|on|from)\s+(?:{_WEEKDAYS}|next\s+(?:week|month|year)|this\s+(?:week|month|year)|the\s+end\s+of\s+(?:the\s+)?(?:week|month|year)|end\s+of\s+(?:the\s+)?(?:week|month|year))\b",
    r"\b(?:today|tonight|tomorrow|next\s+week|next\s+month|next\s+year|this\s+week|this\s+month|this\s+year)\b",
    r"\b(?:within|in|after)\s+\d+\s*(?:days?|weeks?|months?|years?)\b",
    r"\b(?:end\s+of\s+(?:the\s+)?(?:week|month|year))\b",
    r"\b(?:within|in)\s+(?:a|one|two|three|four|five|six)\s+(?:days?|weeks?|months?)\b",
]
_DATE_RE = re.compile("|".join(f"(?:{p})" for p in _DATE_PATTERNS), flags=re.IGNORECASE)


def find_dates(text: str) -> list[dict]:
    return [
        {"text": m.group(0).strip(), "start": m.start(), "end": m.end()}
        for m in _DATE_RE.finditer(text or "")
    ]


_AMOUNT_PATTERNS = [
    r"(?:₹|rs\.?|inr|usd|\$|eur|€|£)\s*\d[\d,]*(?:\.\d+)?(?:\s*(?:k|thousand|lakh|lakhs|crore|crores))?",
    r"\b\d[\d,]*(?:\.\d+)?\s*(?:rupees|inr|rs\.?|dollars|usd|euros?|eur|pounds|gbp|k)\b",
]
_AMOUNT_RE = re.compile("|".join(f"(?:{p})" for p in _AMOUNT_PATTERNS), flags=re.IGNORECASE)


def find_amounts(text: str) -> list[dict]:
    return [
        {"text": m.group(0).strip(), "start": m.start(), "end": m.end()}
        for m in _AMOUNT_RE.finditer(text or "")
    ]


def analyze(text: str) -> dict:
    text = text or ""
    return {
        "sentences": split_sentences(text),
        "vague_words": find_vague_words(text),
        "dates": find_dates(text),
        "amounts": find_amounts(text),
    }
