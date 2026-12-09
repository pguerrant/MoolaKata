"""A transaction's typed values refused in their own words (requirements S1.9.3, S2.1)."""

import datetime as dt

import pytest
from conftest import make_user, sign_in
from edits import make
from test_accounts import new_account
from test_loans_routes import _mortgage_and_checking, _refused_at

from moolakata import clock

T0 = dt.datetime(2026, 10, 13, 12, tzinfo=dt.UTC)


@pytest.fixture
def frozen():
    clock.fix(T0)
    yield
    clock.fix(None)


def test_a_symbol_is_kept_in_capitals_and_its_32_characters_counted_so(server):
    """S2.1: a typed symbol is kept in capitals, at most 32 characters as kept: a letter that
    capitalises to two counts as two."""
    make_user(server, "jane")
    c = sign_in(server, "jane")
    a = new_account(c, name="Brokerage", type="brokerage")["id"]

    def buy(symbol: str):
        return make(c, "Txn", accountId=a, date="2026-09-04", kind="buy", amount="-10.00",
                    symbol=symbol, quantity="1", price="10", fees="0")  # fmt: skip

    r = buy("ß" * 17)
    assert _refused_at(r) == (422, [("symbol", "symbol-invalid", "Enter a symbol such as VTI.")])
    r = buy("ß" * 16)
    assert r.status_code == 200, r.text
    assert r.json()["symbol"] == "SS" * 16


def test_a_loan_payment_under_a_dollar_before_the_start_is_refused_as_a_payment(server, frozen):
    """S1.9.3: money in to a loan is a payment, however small: 50 cents dated before the loan
    starts is refused in a payment's words, not a draw's."""
    c, _, loan = _mortgage_and_checking(server)
    r = make(c, "Txn", accountId=loan["id"], date="2025-12-31", amount="0.50", payee="Extra")
    words = "A loan's payment can't be dated before it starts (Jan 1, 2026)."
    assert _refused_at(r) == (422, [("date", "date-before-loan", words)])
