
"""Greeting helpers for agent responses."""


def greet(name: object) -> str:
    """Return a greeting for a non-empty string, or a default greeting otherwise."""
    if not isinstance(name, str) or not name.strip():
        return "Hello, there"

    return f"Hello, {name.strip()}"
