import sqlite3

import pytest

from accounts.models import Account, InsufficientFunds
from accounts.reports import average_balance, largest_accounts, total_balance
from accounts.storage import (
    add_account,
    change_balance,
    create_tables,
    find_by_owner,
    get_account,
)
from accounts.transfers import transfer


@pytest.fixture
def db():
    connection = sqlite3.connect(":memory:")
    create_tables(connection)
    yield connection
    connection.close()


def balances(db, *account_ids):
    return [get_account(db, account_id).balance for account_id in account_ids]


def test_add_and_get_account(db):
    account_id = add_account(db, "Asha", 500)

    assert get_account(db, account_id) == Account(account_id, "Asha", 500)


def test_get_account_rejects_unknown_id(db):
    with pytest.raises(KeyError):
        get_account(db, 99)


def test_change_balance_adds_and_takes_out(db):
    account_id = add_account(db, "Asha", 500)

    change_balance(db, account_id, 100)
    change_balance(db, account_id, -250)

    assert balances(db, account_id) == [350]


def test_find_by_owner_returns_only_that_owner(db):
    first = add_account(db, "Asha", 1)
    add_account(db, "Ben", 2)
    second = add_account(db, "Asha", 3)

    assert [account.id for account in find_by_owner(db, "Asha")] == [first, second]


def test_find_by_owner_accepts_quotes(db):
    account_id = add_account(db, "O'Brien", 1)

    assert [account.id for account in find_by_owner(db, "O'Brien")] == [account_id]


def test_find_by_owner_treats_sql_as_a_name(db):
    add_account(db, "Asha", 1)

    assert find_by_owner(db, "' OR '1'='1") == []


def test_transfer_moves_money(db):
    source = add_account(db, "Asha", 500)
    target = add_account(db, "Ben", 100)

    transfer(db, source, target, 200)

    assert balances(db, source, target) == [300, 300]


def test_transfer_can_empty_the_account(db):
    source = add_account(db, "Asha", 500)
    target = add_account(db, "Ben", 0)

    transfer(db, source, target, 500)

    assert balances(db, source, target) == [0, 500]


@pytest.mark.parametrize(
    ("amount", "error"), [(501, InsufficientFunds), (0, ValueError), (-1, ValueError)]
)
def test_rejected_transfer_changes_nothing(db, amount, error):
    source = add_account(db, "Asha", 500)
    target = add_account(db, "Ben", 100)

    with pytest.raises(error):
        transfer(db, source, target, amount)

    assert balances(db, source, target) == [500, 100]


def test_transfer_to_unknown_account_changes_nothing(db):
    source = add_account(db, "Asha", 500)

    with pytest.raises(KeyError):
        transfer(db, source, 99, 100)

    assert balances(db, source) == [500]


def test_reports():
    accounts = [Account(1, "a", 100), Account(2, "b", 400), Account(3, "c", 250)]

    assert total_balance(accounts) == 750
    assert average_balance(accounts) == 250
    assert [account.id for account in largest_accounts(accounts, 2)] == [2, 3]


def test_reports_without_accounts():
    assert total_balance([]) == 0
    assert average_balance([]) == 0
    assert largest_accounts([], 3) == []
