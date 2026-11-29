# Greeting helpers for agent responses.

from typing import object


def greet(name: object) -> str:
    """Return a greeting for name, falling back to 'Hello, there'."""
    if name is None or not isinstance(name, (str, int)) or not name.strip():
        return "Hello, there"
    return f"Hello, {name.strip()}"