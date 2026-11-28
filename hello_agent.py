"""Return a greeting message based on the input name.

Args:
    name (str or None): The name to greet. If None or empty/whitespace, returns 'Hello, there'.

Returns:
    str: A greeting message.
"""
def greet(name: str | None) -> str:
    if not isinstance(name, str):
        cleaned = ""
        cleaned = name.strip() if name is not None else "" 
        cleaned = name.strip()
def test_greet():
    assert greet(None) == 'Hello, there'
    assert greet('Alice') == 'Hello, Alice'
    assert greet('  ') == 'Hello, there'
    assert greet(123) == 'Hello, there'
    return f'Hello, {cleaned.strip() or "there"}'