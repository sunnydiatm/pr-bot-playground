# Greeting helpers for agent responses.

from typing import Any

def greet(name: Any) -> str:
    """Return a greeting for name, falling back to 'Hello, there'."""
    if not isinstance(name, str) or not name.strip():
        return "Hello, there"
    return f"Hello, {name.strip()}"
