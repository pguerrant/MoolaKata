"""A change of a user's time zone from a date (requirements S14.9.2): what it keeps and replaces,
the one moment it replaces at, the Activity it logs (S10.8), and the bitcoin transactions it
dates again from 00:00 of that date in the new time zone (S1.6.2.6.1)."""

import datetime as dt
import itertools
import json

import pytest
from conftest import make_user, sign_in
from edits import create, make, saved
from sqlalchemy import select
from test_bitcoin_sync import deep

from moolakata import clock, ids, timezones, user_zones
from moolakata.bitcoin import sync
from moolakata.store.entities.accounts import Transaction
from moolakata.store.entities.core import Activity
from moolakata.store.entities.users import User

NOW = dt.datetime(2027, 3, 1, 15, 0, tzinfo=dt.UTC)


@pytest.fixture(autouse=True)
def chicago(monkeypatch):
    # The server's time zone is Chicago, unlike every one these tests choose, so a time zone
    # taken as Auto (the server's) in place of the one chosen gives other days.
    monkeypatch.setenv("TZ", "America/Chicago")
    timezones.host_zone.cache_clear()
    clock.fix(NOW)
    yield
    clock.fix(None)
    timezones.host_zone.cache_clear()


def _own(server, user_id: str, zone: str) -> None:
    """The user's time zone as one they never changed: no entry, theirs at every moment."""
    with server.db.tx(unscoped="test: the user's time zone") as s:
        s.get(User, user_id).timeZone = zone


def _since(c, zone: str, since: str):
    return saved(create(c, "UsrTz", timeZone=zone, since=since))


def _kept(server, user_id: str) -> list[tuple[str, dt.date]]:
    with server.db.read(unscoped="test") as s:
        return [(e.timeZone, e.since) for e in user_zones.entries(s, user_id)]


def test_a_first_change_from_the_earliest_date_is_the_users_one_entry(server):
    """From 1 January 1900 the new time zone covers every moment: the one had before keeps
    no entry of its own."""
    jane = make_user(server, "jane").id
    _own(server, jane, "America/Los_Angeles")
    _since(sign_in(server, "jane"), "America/New_York", "1900-01-01")
    assert _kept(server, jane) == [("America/New_York", dt.date(1900, 1, 1))]


def test_a_correction_replaces_the_entries_from_its_date_on_at_one_moment_by_their_user(
    server, monkeypatch
):
    """An entry from the very date of the correction is replaced too, as is a later one; each
    is deleted by the user, at the one moment of the change (one save, one instant), with a
    clock that moves on at every reading so a second reading can't pass for the first."""
    jane = make_user(server, "jane")
    _own(server, jane.id, "America/Los_Angeles")
    with server.db.tx(unscoped="test: a user's earlier changes") as s:
        u = s.get(User, jane.id)
        user_zones.change(s, u, ids.new_id("UsrTz"), "America/Denver", dt.date(2027, 2, 1))
        user_zones.change(s, u, ids.new_id("UsrTz"), "Asia/Tokyo", dt.date(2027, 2, 15))
    with server.db.tx(unscoped="test: the correction") as s:
        u = s.get(User, jane.id)
        covered = {e.timeZone: e for e in user_zones.entries(s, jane.id)}
        ticks = itertools.count()
        monkeypatch.setattr(clock, "now", lambda: NOW + dt.timedelta(seconds=next(ticks)))
        user_zones.change(s, u, ids.new_id("UsrTz"), "America/New_York", dt.date(2027, 2, 1))
        s.flush()
        replaced = {
            zone: (e.deleted, e.deletedById, e.deletedAt)
            for zone, e in covered.items()
            if zone != "America/Los_Angeles"
        }
        assert replaced == {
            "America/Denver": (True, jane.id, NOW),
            "Asia/Tokyo": (True, jane.id, NOW),
        }
        assert not covered["America/Los_Angeles"].deleted, "from before its date: kept"
    assert _kept(server, jane.id) == [
        ("America/Los_Angeles", dt.date(1900, 1, 1)),
        ("America/New_York", dt.date(2027, 2, 1)),
    ]


def test_a_change_of_time_zone_is_logged_as_the_users_own_profile_change(server):
    """S10.8: one Activity entry, the user's doing about themselves, theirs, naming the field."""
    jane = make_user(server, "jane").id
    c = sign_in(server, "jane")
    with server.db.read(unscoped="test") as s:
        before = set(s.scalars(select(Activity.id)))
    _since(c, "America/New_York", "2027-02-01")
    with server.db.read(unscoped="test") as s:
        rows = [
            (a.kind, a.actorId, a.subjectKind, a.subjectId, a.ownerId, a.forAdmins, a.detail)
            for a in s.scalars(select(Activity))
            if a.id not in before
        ]
    detail = json.dumps({"fields": ["timeZone"]})
    assert rows == [("profile.updated", jane, "user", jane, jane, False, detail)]


def test_a_correction_dates_again_from_00_00_of_its_date_in_the_new_time_zone(server):
    """Jane, in Los Angeles all along, was in Tokyo from Dec 31: Tokyo's Dec 31 began at 15:00
    UTC on Dec 30, so coins received at 01:00 UTC on Dec 31 (17:00 on Dec 30 in Los Angeles,
    19:00 in Chicago, the server's) are dated again to Tokyo's Dec 31."""
    jane = make_user(server, "jane").id
    _own(server, jane, "America/Los_Angeles")
    c = sign_in(server, "jane")
    w = make(c, "Acct", name="Cold storage", type="crypto-wallet").json()["id"]
    got = deep("b" * 64, dt.datetime(2026, 12, 31, 1, 0, tzinfo=dt.UTC), 5_000, 0)
    with server.db.tx(unscoped="test: a read") as s:
        sync.record(s, w, [got])

    def dated() -> dt.date:
        with server.db.read(unscoped="test") as s:
            return s.scalars(select(Transaction.date).where(Transaction.accountId == w)).one()

    assert dated() == dt.date(2026, 12, 30)
    with server.db.tx(unscoped="test: the correction") as s:
        u = s.get(User, jane)
        assert (
            user_zones.change(s, u, ids.new_id("UsrTz"), "Asia/Tokyo", dt.date(2026, 12, 31)) == 1
        )
    assert dated() == dt.date(2026, 12, 31)
