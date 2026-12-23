"""Pricing and listing helpers."""


def apply_discount(price: float, percent: float) -> float:
    """Return the price after taking off a percentage discount."""
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return round(price - price * percent / 100, 2)


def get_page(items: list, page: int, size: int) -> list:
    """Return one page of items. The first page is page 1."""
    if page < 1 or size < 1:
        raise ValueError("page and size must be positive")
    start = (page - 1) * size
    return items[start : start + size]


def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    """Return tags with the new tag added, starting a new list if none is given."""
    if tags is None:
        tags = []
    tags.append(tag.strip().lower())
    return tags
