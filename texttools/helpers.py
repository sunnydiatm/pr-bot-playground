"""Small text helpers."""

import re
from collections import Counter


def slugify(text: str) -> str:
    """Return lowercase ASCII words joined by hyphens."""
    return "-".join(re.findall(r"[a-z0-9]+", text.lower()))


def truncate(text: str, limit: int) -> str:
    """Shorten text to at most limit characters, ending in '...' if cut."""
    if limit < 3:
        raise ValueError("limit must be at least 3")
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."


def word_counts(text: str) -> dict[str, int]:
    """Count each word, ignoring case."""
    return dict(Counter(re.findall(r"\w+", text.lower())))
