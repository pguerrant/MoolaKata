"""Making and keeping links on their own (links/manage.py; requirements S11.1, S11.3, S11.6), in
process, without a second server: the directory this server sends a peer at every exchange."""

from conftest import make_user
from sqlalchemy import select

from moolakata import clock
from moolakata.links import manage
from moolakata.store.entities.users import User


def _both_row_orders(srv) -> list[dict]:
    """The directory read twice: as the database gives unordered rows, then with SQLite's
    `reverse_unordered_selects` on, so an order resting on the rows' own comes out different."""
    out = []
    with srv.db.read(unscoped="test") as s:
        try:
            for reverse in ("OFF", "ON"):
                s.connection().exec_driver_sql(f"PRAGMA reverse_unordered_selects = {reverse}")
                out.append(manage.directory(s))
        finally:
            s.connection().exec_driver_sql("PRAGMA reverse_unordered_selects = OFF")
    return out


def test_a_directory_lists_this_servers_active_users_by_name_each_whole(server):
    """S11.3: the household and this server's own active users, by display name, each with
    the fields the peer shows; a user switched off, or a removed one, is left out, whatever
    session reads it (the exchange reads as the server)."""
    make_user(server, "zed", email="zed@home.lan", sex="female")
    make_user(server, "bea", email="bea@home.lan", sex="male")
    cal = make_user(server, "cal")
    dee = make_user(server, "dee")
    with server.db.tx(unscoped="test") as s:
        s.get(User, cal.id).active = False
        # Nothing removes a user of this server's own; the query states it all the same.
        s.get(User, dee.id).mark_deleted(None, clock.now())
        household = manage.household(s)
        users = {u.username: u.id for u in s.scalars(select(User))}
    want = {
        "household": household,
        "users": [
            {
                "id": users["admin"],
                "username": "admin",
                "displayName": "Ada Admin",
                "email": "admin@home.lan",
                "sex": "male",
            },
            {
                "id": users["bea"],
                "username": "bea",
                "displayName": "Bea",
                "email": "bea@home.lan",
                "sex": "male",
            },
            {
                "id": users["zed"],
                "username": "zed",
                "displayName": "Zed",
                "email": "zed@home.lan",
                "sex": "female",
            },
        ],
    }
    assert _both_row_orders(server) == [want, want]
