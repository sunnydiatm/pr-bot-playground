def greet(name: str) -> str:
    cleaned = name.strip()
    return f'Hello, {cleaned or "there"}'

# Test cases for the new function
assert greet("") == "there"
assert greet(None) == "there"
assert greet("	") == "there"
