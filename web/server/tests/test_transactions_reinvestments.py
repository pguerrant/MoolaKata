"""A typed reinvestment's income row follows the reinvestment's figures, each one changed
alone, and nothing else of it (requirements S2.4.8, S2.5, S2.7)."""

import pytest
from edits import asked, change, reconcile, saved
from test_accounts import _reinvesting, _rows, add


def _reinvested(c, a: str) -> dict:
    return add(c, a, "-50.00", "2026-09-04", kind="reinvest", symbol="VXUS", quantity="1",
               price="50", fees="0")  # fmt: skip


def _income(c, a: str) -> dict:
    items = c.get(f"/ui/api/transactions?account={a}").json()["items"]
    return next(x for x in items if x["reinvestmentId"])


@pytest.mark.parametrize(
    ("field", "value", "row"),
    [
        ("amount", "-60.00", ("2026-09-04", "dividend", "60.00", "VXUS", None)),
        ("date", "2026-09-05", ("2026-09-05", "dividend", "50.00", "VXUS", None)),
        ("dividendType", "qualified", ("2026-09-04", "dividend", "50.00", "VXUS", "qualified")),
    ],
)
def test_a_reinvestments_income_follows_each_of_its_figures_changed_alone(
    server, field, value, row
):
    """S2.4.8: the income row is of the reinvestment's day, amount and dividend type, so a
    change of any one of them alone moves it too."""
    c, a = _reinvesting(server)
    t = _reinvested(c, a)
    saved(change(c, "Txn", t, **{field: value}))
    assert [r[:5] for r in _rows(c, a) if r[1] == "dividend"] == [row]


def test_a_reinvestment_changed_in_its_notes_leaves_its_income_row_alone(server):
    """S2.4.8, S2.7: a memo changed on the buy changes nothing its income row follows, so the
    row's own reconciled period is not asked about; the buy's isn't reconciled."""
    c, a = _reinvesting(server)
    t = _reinvested(c, a)
    saved(change(c, "Txn", _income(c, a), cleared=True))
    saved(change(c, "Recon", reconcile(c, a, "2026-09-30", "50.00"), finished=True))
    assert asked(change(c, "Txn", _income(c, a), memo="Sep")) == ["reconciled-period"]
    t = c.get(f"/ui/api/transactions/{t['id']}").json()
    assert saved(change(c, "Txn", t, memo="Sep"))["memo"] == "Sep"
