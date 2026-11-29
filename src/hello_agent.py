import typing

def greet(name: typing.Any) -> str:
    """
    Return a greeting for a non-empty string, or a default greeting otherwise.
    If `name` is not a string or is an empty string after stripping whitespace, returns 'Hello, there'.
    """

    if not isinstance(name, str) or not name.strip():
        return "Hello, there"

    return f'Hello, {name.strip()}'
