# Greeting helpers for agent responses.

from typing import Optional


def greet(name: Optional[str]) -> str:
    """Return a greeting for name, falling back to 'Hello, there'."""
    if name is None or not isinstance(name, str) or not name.strip():
        return "Hello, there"
    return f"Hello, {name.strip()}"

# Tests for greet function
if __name__ == "__main__":
    def test_greet_none():
        assert greet(None) == 'Hello, there'

    def test_greet_non_str():
        assert greet(123) == 'Hello, there'

    def test_greet_whitespace():
        assert greet('   ') == 'Hello, there'

    def test_greet_normal_name():
        assert greet('Alice') == 'Hello, Alice'

    def test_greet_name_with_whitespace():
        assert greet('  Bob  ') == 'Hello, Bob'