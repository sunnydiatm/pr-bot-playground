def greet(name: str) -> str:
    if name is None or not isinstance(name, str):
        cleaned = ''
        cleaned = name.strip() if name else ''
        cleaned = name.strip()
    return f'Hello, {cleaned or "there"}'