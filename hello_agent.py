"""
Return a greeting message based on the input name.

Args:
    name (Optional[str]): The name to greet. If None, non-str, or whitespace-only,
        returns 'Hello, there'.

Returns:
    str: A greeting message.
"""

def greet(name: Optional[str]) -> str:
    """Return a greeting for `name`, falling back to `'Hello, there'`."""
    if name is None or not isinstance(name, str) or not name.strip():
        return "Hello, there"
    return f"Hello, {name.strip()}"

# Move this function to test_hello_agent.py for proper test organization
