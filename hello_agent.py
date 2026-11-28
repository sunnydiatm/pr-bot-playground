def greet(name: str) -> str:
    if name is None or not isinstance(name, str):
        cleaned = ''
    else:
        cleaned = name.strip()
    return f'Hello, {cleaned or "there"}'

# Test cases for the new function
assert greet("") == "Hello, there"
assert greet(None) == "Hello, there"
assert greet("\t") == "Hello, there"