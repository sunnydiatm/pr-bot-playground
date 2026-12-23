"""Summaries of a list of accounts."""

from accounts.models import Account


def total_balance(accounts: list[Account]) -> int:
    return sum(account.balance for account in accounts)


def average_balance(accounts: list[Account]) -> float:
    """Return the average balance, or 0 if there are no accounts."""
    if len(accounts) == 0:
        return 0.0
    return total_balance(accounts) / len(accounts)


def largest_accounts(accounts: list[Account], count: int) -> list[Account]:
    """Return the accounts with the highest balances, largest first."""
    ordered = sorted(accounts, key=lambda item: item.balance, reverse=True)
    return ordered[:count]
