"""String formatting helpers."""

import re


def slugify(text: str) -> str:
    """Convert text into a lowercase hyphenated slug."""
    cleaned = re.sub(r"[^a-zA-Z0-9\s-]", "", text).strip().lower()
    return re.sub(r"[\s_-]+", "-", cleaned)


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate text to max_length including suffix when needed."""
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(text) <= max_length:
        return text
    if max_length <= len(suffix):
        return suffix[:max_length]
    return text[: max_length - len(suffix)] + suffix
