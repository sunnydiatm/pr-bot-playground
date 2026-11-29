# Greeting helpers for agent responses.

def greet(name: str) -> str:
    """Return a greeting for name, falling back to 'Hello, there'."""
    if name is None or not isinstance(name, str) or not name.strip():
        return "Hello, there"
    return f"Hello, {name.strip()}"