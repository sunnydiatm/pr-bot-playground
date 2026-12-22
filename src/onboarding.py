"""User onboarding messages."""

from src.name_utils import normalize_name


def welcome_user(name: object) -> str:
    """Build a welcome message for a new user."""
    normalized = normalize_name(name)
    if not normalized:
        return "Welcome!"
    return f"Welcome, {normalized}!"
