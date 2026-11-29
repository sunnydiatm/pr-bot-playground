# Greeting helpers for agent responses.

from typing import Any


def greet(name: Any) -> str:
    """Return a greeting for name, falling back to 'Hello, there'.

    If the input is a whitespace-only string or non-string, it is treated as empty.
    """
    if not isinstance(name, str) or not name.strip():
        return "Hello, there"
    return f"Hello, {name.strip()}"
