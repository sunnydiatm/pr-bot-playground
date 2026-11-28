def greet(name: str | None) -> str:
    if not isinstance(name, str):
        cleaned = ""
    else:
        cleaned = name.strip()
    return f'Hello, {cleaned or "there"}'