"""
Return a greeting message based on the input name.

Args:
    name (str | None): The name to greet. If None, non-str, or whitespace-only,
        returns 'Hello, there'.

Returns:
    str: A greeting message.
"""

def greet(name: str | None) -> str:
    """Return a greeting for `name`, falling back to `'Hello, there'`."""
    if not isinstance(name, str):
        return "Hello, there"
    cleaned = name.strip()
    if not cleaned:
        return "Hello, there"
    return f"Hello, {cleaned}"


def test_greet() -> None:
    assert greet(None) == "Hello, there"
    assert greet("Alice") == "Hello, Alice"
    assert greet("  ") == "Hello, there"
    assert greet(123) == "Hello, there"