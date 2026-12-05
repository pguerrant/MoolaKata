"""Wash sales worked out again (requirements S3.8, S10.10.4): from the trades of the user's
household alone, in its live accounts, with a reinvestment a replacement as a buy is, a loss
in an IRA none, and no trace of a marriage once it is removed."""

import datetime as dt
from decimal import Decimal as D

import pytest
from conftest import make_user, sign_in
from edits import remove
from sqlalchemy import select
from test_accounts import add, new_account
from test_people import me, relate
from test_positions import trade

from moolakata import clock, ids, washes
from moolakata.store.entities.accounts import Account, Transaction, WashSale

T0 = dt.datetime(2026, 10, 13, 12, tzinfo=dt.UTC)


@pytest.fixture
def frozen():
    clock.fix(T0)
    yield
    clock.fix(None)


def user_id(c) -> str:
    return c.get("/ui/api/session").json()["user"]["id"]


def rows(server, owner: str) -> list[tuple]:
    """An owner's stored wash sales: the sale, the replacement, shares and loss disallowed."""
    with server.db.read(unscoped="test: the wash sales read") as s:
        got = s.scalars(select(WashSale).where(WashSale.ownerId == owner))
        return sorted((w.saleId, w.replacementId, w.quantity, w.disallowed) for w in got)


def txn_ids(server, account_id: str, kind: str) -> list[str]:
    with server.db.read(unscoped="test: the trades read") as s:
        got = s.scalars(
            select(Transaction).where(Transaction.accountId == account_id, Transaction.kind == kind)
        )
        return [t.id for t in sorted(got, key=lambda t: t.date)]


def loss_sale(c, account_id: str, symbol: str = "AAPL") -> None:
    """Ten shares bought at $200 and sold on 2026-06-01 at $150: a $500 long-term loss."""
    trade(c, account_id, "2025-03-01", "buy", "10", "200", symbol)
    trade(c, account_id, "2026-06-01", "sell", "10", "150", symbol)


def test_a_households_wash_sales_are_its_own_from_its_live_accounts_and_counted(server, frozen):
    """S3.8: the wash sales worked out for a user are their household's alone, another user's
    stored ones left as they are, and a buy in an account deleted since replaces nothing; the
    count is of those stored, none for a user without accounts."""
    make_user(server, "jane")
    make_user(server, "bob")
    make_user(server, "carol")
    jane, bob, carol = (sign_in(server, n) for n in ("jane", "bob", "carol"))
    j, b, k = user_id(jane), user_id(bob), user_id(carol)
    # Bob's own wash sale, stored when his buy was saved.
    his = new_account(bob, name="Bob's brokerage", type="brokerage")["id"]
    loss_sale(bob, his, "MSFT")
    trade(bob, his, "2026-06-10", "buy", "10", "155", "MSFT")
    bobs = rows(server, b)
    assert [(q, d) for *_, q, d in bobs] == [(D(10), D("500.00"))]
    # Jane's loss, replaced by four shares in an account deleted later: a plain loss then.
    mine = new_account(jane, name="Brokerage", type="brokerage")["id"]
    old = new_account(jane, name="Old", type="brokerage")["id"]
    loss_sale(jane, mine)
    trade(jane, old, "2026-06-10", "buy", "4", "155", "AAPL")
    [sale] = txn_ids(server, mine, "sell")
    [buy] = txn_ids(server, old, "buy")
    assert rows(server, j) == [(sale, buy, D(4), D("200.00"))]
    assert rows(server, b) == bobs, "Jane's trades leave Bob's wash sale as it was"
    with server.db.tx(unscoped="test: the account deleted, its trades kept") as s:
        s.get(Account, old).mark_deleted(None)
        s.flush()
        assert washes.recompute(s, j) == 0
        assert washes.recompute(s, k) == 0, "no accounts: none"
        assert washes.recompute(s, b) == 1, "Bob's one, counted alone"
    assert rows(server, j) == []
    assert rows(server, b) == bobs


def test_a_reinvested_dividend_replaces_a_loss_as_a_buy_does(server, frozen):
    """S3.8.1: shares reinvested within 30 days of a loss sale replace it: 2 of the 10 sold
    disallow 2/10 of the $500 loss."""
    make_user(server, "jane")
    jane = sign_in(server, "jane")
    a = new_account(jane, name="Brokerage", type="brokerage")["id"]
    loss_sale(jane, a)
    add(jane, a, "-310.00", "2026-06-10", kind="reinvest", symbol="AAPL", quantity="2",
        price="155")  # fmt: skip
    [sale] = txn_ids(server, a, "sell")
    [again] = txn_ids(server, a, "reinvest")
    assert rows(server, user_id(jane)) == [(sale, again, D(2), D("100.00"))]


def test_a_loss_sale_in_an_ira_is_no_wash_sale(server, frozen):
    """S3.8.1: a wash sale is a loss sale in a taxable account; shares sold at a loss in an IRA
    and bought again in a brokerage account keep the price paid."""
    make_user(server, "jane")
    jane = sign_in(server, "jane")
    ira = new_account(jane, name="IRA", type="ira")["id"]
    brk = new_account(jane, name="Brokerage", type="brokerage")["id"]
    loss_sale(jane, ira)
    trade(jane, brk, "2026-06-10", "buy", "10", "155", "AAPL")
    assert rows(server, user_id(jane)) == []
    held = next(r for r in jane.get("/ui/api/positions").json()["open"] if r["symbol"] == "AAPL")
    assert held["cost"] == "1550.00"


@pytest.fixture
def married(server, frozen):
    """Jane and John, married since 2009 by Jane's entry (her side confirms it, S10.10.4),
    and the marriage."""
    make_user(server, "jane")
    make_user(server, "john", sex="male")
    jane, john = sign_in(server, "jane"), sign_in(server, "john")
    wed = relate(jane, me(jane), me(john), "spouse", fromDate="2009-06-14")
    return jane, john, wed


def test_a_marriage_removed_leaves_its_wash_sales_off_shares_moved_since(server, married):
    """S3.8, S10.10.4: while married, the first spouse's buy replaces the other's loss; the
    marriage removed, those shares, moved since to another of the first spouse's accounts and
    sold there at a loss, carry no part of it: the loss on them is the price paid less the
    proceeds, $150, all of it washed by their buy back. The spouses are worked out again one
    after the other, the first while the other's wash sale is still stored."""
    jane, john, wed = married
    first, second = sorted((jane, john), key=user_id)
    theirs = new_account(second, name="Theirs", type="brokerage")["id"]
    here = new_account(first, name="Here", type="brokerage")["id"]
    there = new_account(first, name="There", type="brokerage")["id"]
    loss_sale(second, theirs)
    trade(first, here, "2026-06-10", "buy", "10", "155", "AAPL")
    [bought] = txn_ids(server, here, "buy")
    assert [(q, d) for _, r, q, d in rows(server, user_id(second)) if r == bought] == [
        (D(10), D("500.00"))
    ]
    # The ten shares moved from one account to the other, a pair of transfers (S1.7).
    with server.db.tx(unscoped="test: the shares moved") as s:
        stock = s.get(Transaction, bought).instrumentId
        day = dt.date(2026, 7, 1)
        out = Transaction(id=ids.new_id("Txn"), accountId=here, date=day, kind="transfer-out",
                          amount=D(0), instrumentId=stock, quantity=D(-10))  # fmt: skip
        into = Transaction(id=ids.new_id("Txn"), accountId=there, date=day, kind="transfer-in",
                           amount=D(0), instrumentId=stock, quantity=D(10))  # fmt: skip
        s.add_all([out, into])
        s.flush()
        out.transferId, into.transferId = into.id, out.id
    trade(first, there, "2026-08-01", "sell", "10", "140", "AAPL")
    trade(first, there, "2026-08-10", "buy", "10", "145", "AAPL")
    assert remove(jane, "Rltn", wed).status_code == 200
    [sale] = txn_ids(server, there, "sell")
    [back] = txn_ids(server, there, "buy")
    assert rows(server, user_id(first)) == [(sale, back, D(10), D("150.00"))]
    assert rows(server, user_id(second)) == []


def _wash(lot: str | None) -> WashSale:
    return WashSale(id=ids.new_id("WashS"), ownerId="u", saleId="S", replacementId="R",
                    quantity=D(1), disallowed=D(5), heldFrom=dt.date(2026, 1, 2),
                    createdAt=T0, lotId=lot)  # fmt: skip


def test_two_rounds_wash_sales_are_the_same_by_their_lots_in_any_order():
    """S3.8.2: a wash sale is its sold lot's, so rounds that differ in the lot alone differ;
    one without a lot sits beside one with, in either order."""
    assert washes._same([_wash("A"), _wash(None)], [_wash(None), _wash("A")])
    assert not washes._same([_wash("A")], [_wash("B")])


def _moved(server, here: str, there: str, bought: str, day: dt.date) -> None:
    """The ten shares of a buy moved from one account to another, a pair of transfers (S1.7)."""
    with server.db.tx(unscoped="test: the shares moved") as s:
        stock = s.get(Transaction, bought).instrumentId
        out = Transaction(id=ids.new_id("Txn"), accountId=here, date=day, kind="transfer-out",
                          amount=D(0), instrumentId=stock, quantity=D(-10))  # fmt: skip
        into = Transaction(id=ids.new_id("Txn"), accountId=there, date=day, kind="transfer-in",
                           amount=D(0), instrumentId=stock, quantity=D(10))  # fmt: skip
        s.add_all([out, into])
        s.flush()
        out.transferId, into.transferId = into.id, out.id


@pytest.mark.xfail(
    strict=True,
    reason="#834: a deferred loss is lost when its shares move in kind to another account",
)
def test_a_deferred_loss_follows_its_shares_moved_in_kind_to_another_account(server, frozen):
    """S3.8.3, S3.8.4: the $500 loss washed by a buy back of ten shares in A makes their basis
    $2,050; moved in kind to B and sold there for $1,400, the loss is $650, all of it washed by
    the buy back in B: that sale realizes $0 and the new lot costs $1,450 + $650 = $2,100."""
    make_user(server, "jane")
    jane = sign_in(server, "jane")
    a = new_account(jane, name="A", type="brokerage")["id"]
    b = new_account(jane, name="B", type="brokerage")["id"]
    loss_sale(jane, a)
    trade(jane, a, "2026-06-10", "buy", "10", "155", "AAPL")
    [first] = txn_ids(server, a, "sell")
    _, bought = txn_ids(server, a, "buy")  # the buy back, after the shares sold
    _moved(server, a, b, bought, dt.date(2026, 7, 1))
    trade(jane, b, "2026-08-01", "sell", "10", "140", "AAPL")
    trade(jane, b, "2026-08-10", "buy", "10", "145", "AAPL")
    [second] = txn_ids(server, b, "sell")
    [back] = txn_ids(server, b, "buy")
    assert rows(server, user_id(jane)) == sorted(
        [(first, bought, D(10), D("500.00")), (second, back, D(10), D("650.00"))]
    )
    v = jane.get("/ui/api/positions").json()
    assert [r["realized"] for r in v["closed"] if r["symbol"] == "AAPL"] == ["0.00", "0.00"]
    [held] = [r for r in v["open"] if r["symbol"] == "AAPL"]
    assert held["cost"] == "2100.00"
