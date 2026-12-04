"""What this server takes from a linked server, on its own (links/receive.py; requirements
S11.4, S11.9)."""

import datetime as dt

from moolakata import ids
from moolakata.links import receive
from moolakata.store.entities.links import Link, LinkFile

EARLIER = dt.datetime(2026, 3, 1, tzinfo=dt.UTC)


def test_a_receipt_not_yet_arrived_is_found_by_its_link_and_its_id_together(server):
    """S11.4: a receipt waiting to arrive is the one of that link with that id; another
    link's receipt of the same id, or another receipt of the link, is not it."""
    with server.db.tx(unscoped="test") as s:
        a, b = (Link(id=ids.new_id("Link"), state="active", role="inviter") for _ in "ab")
        s.add_all([a, b])
        s.flush()
        waiting = {
            key: LinkFile(linkId=link.id, fileId=fid, missedAt=EARLIER)
            for key, link, fid in (("a1", a, "Rcpt_1"), ("a2", a, "Rcpt_2"), ("b1", b, "Rcpt_1"))
        }
        s.add_all(waiting.values())
        a_id, b_id = a.id, b.id
        want = {key: row.id for key, row in waiting.items()}
    with server.db.read(unscoped="test") as s:
        found = {
            (link, fid): getattr(receive._missing(s, link, fid), "id", None)
            for link in (a_id, b_id)
            for fid in ("Rcpt_1", "Rcpt_2")
        }
    assert found == {
        (a_id, "Rcpt_1"): want["a1"],
        (a_id, "Rcpt_2"): want["a2"],
        (b_id, "Rcpt_1"): want["b1"],
        (b_id, "Rcpt_2"): None,
    }
