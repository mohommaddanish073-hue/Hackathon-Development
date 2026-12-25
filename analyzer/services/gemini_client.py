"""Official Google GenAI SDK wrapper for CLARUS (Phase 9).

- Reads GEMINI_API_KEY strictly from environment variables (never hardcoded).
- Never logs or exposes API keys in errors.
- Retries only transient failures with a strict attempt limit.
"""

import logging
import os
import time

logger = logging.getLogger(__name__)

DEFAULT_GEMINI_MODEL = "gemini-3.5-flash-lite"
REQUEST_TIMEOUT_SECONDS = 30
MAX_TRANSIENT_RETRIES = 2


class GeminiClientError(Exception):
    """Raised when a Gemini request cannot be completed safely."""

    def __init__(self, message: str, *, is_config_error: bool = False):
        super().__init__(message)
        self.is_config_error = is_config_error


def get_api_key() -> str:
    return os.getenv("GEMINI_API_KEY", "").strip()


def get_model_name() -> str:
    return os.getenv("GEMINI_MODEL", DEFAULT_GEMINI_MODEL).strip() or DEFAULT_GEMINI_MODEL


def is_gemini_configured() -> bool:
    return bool(get_api_key())


def generate_json(system_instruction: str, user_prompt: str) -> tuple[str, str]:
    """Send a structured JSON generation request to Gemini.

    Returns:
        (raw_json_text, model_name)
    """
    api_key = get_api_key()
    if not api_key:
        raise GeminiClientError(
            "GEMINI_API_KEY is not configured in the environment.",
            is_config_error=True,
        )

    model_name = get_model_name()

    try:
        from google import genai
        from google.genai import types
    except ImportError as exc:
        raise GeminiClientError(
            "The google-genai SDK is not installed.",
            is_config_error=True,
        ) from exc

    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=REQUEST_TIMEOUT_SECONDS * 1000),
    )
    config = types.GenerateContentConfig(
        system_instruction=system_instruction,
        response_mime_type="application/json",
        temperature=0.1,
    )

    last_error: Exception | None = None
    for attempt in range(MAX_TRANSIENT_RETRIES + 1):
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=user_prompt,
                config=config,
            )
            text = (getattr(response, "text", None) or "").strip()
            if not text:
                raise GeminiClientError("Gemini returned an empty response.")
            return text, model_name
        except GeminiClientError:
            raise
        except Exception as exc:
            last_error = exc
            err_str = str(exc).lower()
            # Never retry authentication / invalid key errors endlessly.
            if any(token in err_str for token in ("api_key", "api key", "401", "403", "unauthenticated", "permission")):
                logger.error("Gemini authentication error (key redacted).")
                raise GeminiClientError(
                    "Gemini API authentication failed. Please check the server API key configuration.",
                    is_config_error=True,
                ) from None

            is_transient = any(
                token in err_str for token in ("429", "rate", "quota", "timeout", "503", "500", "unavailable")
            )
            if is_transient and attempt < MAX_TRANSIENT_RETRIES:
                time.sleep(1.0 * (attempt + 1))
                continue

            logger.error("Gemini request failed: %s", type(exc).__name__)
            break

    raise GeminiClientError(
        "The AI service is temporarily unavailable. Please try again later."
    ) from last_error
