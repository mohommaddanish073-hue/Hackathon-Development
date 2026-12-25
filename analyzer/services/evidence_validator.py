"""Evidence verification service (Phase 9, Task 9.8).

Checks every extracted evidence phrase against the ORIGINAL unmodified client
text. Offsets always point into `original_text`.
"""

import re
from typing import Any


def verify_evidence(original_text: str, quote: str) -> dict[str, Any]:
    """Verify whether `quote` exists in `original_text`.

    Returns:
        dict with keys: quote, start, end, validation_status
        validation_status is one of:
          - "exact": exact substring match found in original_text
          - "approximate": case-insensitive or whitespace-normalized match
          - "not_found": quote could not be verified in original_text
          - "not_applicable": empty quote
    """
    if not quote or not quote.strip():
        return {
            "quote": "",
            "start": None,
            "end": None,
            "validation_status": "not_applicable",
        }

    # 1. Exact substring match (preferred).
    idx = original_text.find(quote)
    if idx != -1:
        return {
            "quote": quote,
            "start": idx,
            "end": idx + len(quote),
            "validation_status": "exact",
        }

    # 2. Case-insensitive exact match (still mapped to original casing & offsets).
    lower_idx = original_text.lower().find(quote.strip().lower())
    if lower_idx != -1:
        cleaned = quote.strip()
        return {
            "quote": original_text[lower_idx : lower_idx + len(cleaned)],
            "start": lower_idx,
            "end": lower_idx + len(cleaned),
            "validation_status": "approximate",
        }

    # 3. Flexible whitespace match (handles newlines / repeated spaces).
    tokens = [re.escape(part) for part in quote.strip().split()]
    if tokens:
        pattern = r"\s+".join(tokens)
        match = re.search(pattern, original_text, flags=re.IGNORECASE)
        if match:
            return {
                "quote": original_text[match.start() : match.end()],
                "start": match.start(),
                "end": match.end(),
                "validation_status": "approximate",
            }

    # 4. Quote could not be verified — never accept it silently as exact!
    return {
        "quote": quote.strip(),
        "start": None,
        "end": None,
        "validation_status": "not_found",
    }
