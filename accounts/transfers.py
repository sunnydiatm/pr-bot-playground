"""Move money between accounts."""

import sqlite3

from accounts.models import InsufficientFunds
from accounts.storage import change_balance, get_account


def transfer(
    db: sqlite3.Connection, source_id: int, target_id: int, amount: int
) -> None:
    """Move amount cents from the source account to the target account."""
    if amount <= 0:
        raise ValueError("amount must be positive")
    if get_account(db, source_id).balance < amount:
        raise InsufficientFunds(source_id)
    get_account(db, target_id)

    with db:
        change_balance(db, source_id, -amount)
        change_balance(db, target_id, amount)
