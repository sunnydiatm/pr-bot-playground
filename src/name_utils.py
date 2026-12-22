"""Shared name normalisation utilities."""


def normalize_name(name: object) -> str:
    """Return a trimmed, non-empty name or an empty string."""
    if not isinstance(name, str):
        return ""
    return name.strip()
