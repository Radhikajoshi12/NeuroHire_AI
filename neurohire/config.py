
import os
from dataclasses import dataclass
from neurohire.errors import ConfigurationError


@dataclass(frozen=True)
class Settings:
    google_api_key: str
    model_name: str
    github_token: str | None
    max_resume_chars: int
    max_job_chars: int
    github_repo_limit: int


def _setting(name: str, default: str = "") -> str:
    value = os.getenv(name)

    if value is not None:
        return value

    try:
        import streamlit as st
        return str(st.secrets.get(name, default))
    except Exception:
        return default


def _positive_int(name: str, default: str, minimum: int, maximum: int) -> int:
    try:
        value = int(_setting(name, default))
    except (TypeError, ValueError):
        raise ConfigurationError(f"{name} must be a valid integer.")

    if not minimum <= value <= maximum:
        raise ConfigurationError(
            f"{name} must be between {minimum} and {maximum}."
        )

    return value


def get_settings(require_api_key: bool = True) -> Settings:
    key = _setting("GOOGLE_API_KEY").strip()

    if require_api_key and not key:
        raise ConfigurationError(
            "GOOGLE_API_KEY is missing. Add it to your root .env file."
        )

    model = _setting("GEMINI_MODEL", "gemini-2.5-flash").strip()

    if not model:
        raise ConfigurationError("GEMINI_MODEL cannot be empty.")

    return Settings(
        google_api_key=key,
        model_name=model,
        github_token=_setting("GITHUB_TOKEN").strip() or None,
        max_resume_chars=_positive_int(
            "MAX_RESUME_CHARS", "45000", 1000, 200000
        ),
        max_job_chars=_positive_int(
            "MAX_JOB_CHARS", "25000", 500, 100000
        ),
        github_repo_limit=_positive_int(
            "GITHUB_REPO_LIMIT", "8", 1, 20
        ),
    )
