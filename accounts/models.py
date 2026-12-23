"""Account data types."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Account:
    id: int
    owner: str
    balance: int


class InsufficientFunds(Exception):
    """Raised when an account cannot cover a transfer."""
