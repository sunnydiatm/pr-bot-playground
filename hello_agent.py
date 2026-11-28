"""Return a greeting message based on the input name.

Args:
    name (str or None): The name to greet. If None or empty/whitespace, returns 'Hello, there'.

Returns:
    str: A greeting message.
"""
def greet(name: str | None) -> str:
    if not isinstance(name, str):
        cleaned = ""
    else:
        cleaned = name.strip()
    return f'Hello, {cleaned.strip() or "there"}'