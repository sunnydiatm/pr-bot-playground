"""Store accounts in SQLite. Balances are whole cents."""

import sqlite3

from accounts.models import Account


def create_tables(db: sqlite3.Connection) -> None:
    db.execute(
        "CREATE TABLE accounts "
        "(id INTEGER PRIMARY KEY, owner TEXT NOT NULL, balance INTEGER NOT NULL)"
    )


def add_account(db: sqlite3.Connection, owner: str, balance: int) -> int:
    cursor = db.execute(
        "INSERT INTO accounts (owner, balance) VALUES (?, ?)", (owner, balance)
    )
    return cursor.lastrowid


def get_account(db: sqlite3.Connection, account_id: int) -> Account:
    row = db.execute(
        "SELECT id, owner, balance FROM accounts WHERE id = ?", (account_id,)
    ).fetchone()
    if row is None:
        raise KeyError(account_id)
    return Account(*row)


def find_by_owner(db: sqlite3.Connection, owner: str) -> list[Account]:
    rows = db.execute(
        "SELECT id, owner, balance FROM accounts WHERE owner = ? ORDER BY id", (owner,)
    )
    return [Account(*row) for row in rows]


def change_balance(db: sqlite3.Connection, account_id: int, amount: int) -> None:
    """Add amount to the balance. A negative amount takes money out."""
    db.execute(
        "UPDATE accounts SET balance = balance + ? WHERE id = ?",
        (amount, account_id),
    )
