"""Phase 8 Text Processing Engine using Python and spaCy.

Preserves the original unmodified text at all times and maps sentence/entity
character offsets back to `original_text`.
"""

from datetime import datetime
import logging
import re
from typing import Any

from .entity_extractor import (
    extract_date_expressions,
    extract_entities,
    extract_important_phrases,
)

logger = logging.getLogger(__name__)

_NLP_CACHE: dict[str, Any] = {"loaded": False, "nlp": None, "model_name": ""}


def load_spacy_model():
    """Load spaCy English model if installed, falling back to blank('en') + sentencizer."""
    if _NLP_CACHE["loaded"]:
        return _NLP_CACHE["nlp"], _NLP_CACHE["model_name"]

    try:
        import spacy

        try:
            nlp = spacy.load("en_core_web_sm")
            model_name = "en_core_web_sm"
        except OSError:
            logger.warning(
                "spaCy model 'en_core_web_sm' is not installed; using blank('en') with sentencizer."
            )
            nlp = spacy.blank("en")
            nlp.add_pipe("sentencizer")
            model_name = "spacy_blank_en"

        _NLP_CACHE.update({"loaded": True, "nlp": nlp, "model_name": model_name})
        return nlp, model_name
    except Exception as exc:  # pragma: no cover - defensive fallback
        logger.error("Failed to initialize spaCy: %s", exc)
        _NLP_CACHE.update({"loaded": True, "nlp": None, "model_name": "regex_fallback"})
        return None, "regex_fallback"


def normalize_text_for_processing(original_text: str) -> str:
    """Create a cleaned representation for processing without altering original_text."""
    normalized = original_text.replace("\r\n", "\n").replace("\r", "\n")
    normalized = re.sub(r"[ \t]+", " ", normalized)
    normalized = re.sub(r"\n{3,}", "\n\n", normalized)
    return normalized.strip()


def _segment_sentences_regex(original_text: str) -> list[dict[str, Any]]:
    """Fallback sentence splitter preserving exact offsets into original_text."""
    sentences: list[dict[str, Any]] = []
    for match in re.finditer(r"[^.!?\n]+[.!?]?", original_text):
        raw = match.group(0)
        stripped = raw.strip()
        if not stripped:
            continue
        lead_ws = len(raw) - len(raw.lstrip())
        start = match.start() + lead_ws
        end = start + len(stripped)
        sentences.append({"text": stripped, "start": start, "end": end})
    return sentences


def process_client_text(
    original_text: str,
    reference_dt: datetime | None = None,
) -> dict[str, Any]:
    """Run the full Phase 8 text processing pipeline on a client message."""
    if not isinstance(original_text, str):
        return {
            "original_text": "",
            "normalized_text": "",
            "sentences": [],
            "tokens": [],
            "entities": [],
            "date_expressions": [],
            "important_phrases": [],
            "nlp_model": "",
            "processing_status": "failed",
            "error": "Input must be a text string.",
        }

    if not original_text.strip():
        return {
            "original_text": original_text,
            "normalized_text": "",
            "sentences": [],
            "tokens": [],
            "entities": [],
            "date_expressions": [],
            "important_phrases": [],
            "nlp_model": "",
            "processing_status": "failed",
            "error": "Input text cannot be empty or whitespace only.",
        }

    if len(original_text) > 50000:
        return {
            "original_text": original_text,
            "normalized_text": "",
            "sentences": [],
            "tokens": [],
            "entities": [],
            "date_expressions": [],
            "important_phrases": [],
            "nlp_model": "",
            "processing_status": "failed",
            "error": "Input text exceeds the maximum supported processing length.",
        }

    try:
        nlp, model_name = load_spacy_model()
        normalized_text = normalize_text_for_processing(original_text)

        doc = nlp(original_text) if nlp is not None else None
        sentences: list[dict[str, Any]] = []
        tokens: list[dict[str, Any]] = []

        if doc is not None:
            for sent in doc.sents:
                raw = sent.text
                stripped = raw.strip()
                if not stripped:
                    continue
                lead_ws = len(raw) - len(raw.lstrip())
                start = sent.start_char + lead_ws
                end = start + len(stripped)
                sentences.append({"text": stripped, "start": start, "end": end})

            for token in doc:
                if token.is_space:
                    continue
                tokens.append(
                    {
                        "text": token.text,
                        "start": token.idx,
                        "end": token.idx + len(token.text),
                        "is_alpha": token.is_alpha,
                        "is_digit": token.is_digit,
                        "is_punct": token.is_punct,
                    }
                )
        else:
            sentences = _segment_sentences_regex(original_text)
            for match in re.finditer(r"\S+", original_text):
                tokens.append(
                    {
                        "text": match.group(0),
                        "start": match.start(),
                        "end": match.end(),
                        "is_alpha": match.group(0).isalpha(),
                        "is_digit": match.group(0).isdigit(),
                        "is_punct": not any(ch.isalnum() for ch in match.group(0)),
                    }
                )

        entities = extract_entities(doc, original_text)
        date_expressions = extract_date_expressions(original_text, reference_dt=reference_dt)
        important_phrases = extract_important_phrases(original_text)

        return {
            "original_text": original_text,
            "normalized_text": normalized_text,
            "sentences": sentences,
            "tokens": tokens,
            "entities": entities,
            "date_expressions": date_expressions,
            "important_phrases": important_phrases,
            "nlp_model": model_name,
            "processing_status": "completed",
        }
    except Exception as exc:
        logger.exception("Text processing failed unexpectedly: %s", exc)
        return {
            "original_text": original_text,
            "normalized_text": "",
            "sentences": [],
            "tokens": [],
            "entities": [],
            "date_expressions": [],
            "important_phrases": [],
            "nlp_model": "",
            "processing_status": "failed",
            "error": "Unable to process the client message right now.",
        }
