"""User notification messages."""

from src.name_utils import normalize_name


def notify_user(name: object, message: str) -> str:
    """Build a notification addressed to a user."""
    normalized = normalize_name(name)
    if not normalized:
        return f"Notification: {message}"
    return f"Notification for {normalized}: {message}"
