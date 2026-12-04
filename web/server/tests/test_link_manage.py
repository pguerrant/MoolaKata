"""Making and keeping links on their own (links/manage.py; requirements S11.1, S11.3, S11.6), in
process, without a second server: the directory this server sends a peer at every exchange, an
invitation, a signed call's answers as the link keeps them, and certificate keys announced and
accepted (link-protocol.md §4.5). The peer's side of a call is stood in for at `client.call`, the
network's edge: what it answers, refuses, and the pinned certificate key it answers over."""

import datetime as dt
import hashlib

import pytest
from conftest import make_user
from sqlalchemy import select

from moolakata import certs, clock, ids, settings
from moolakata.links import client, keys, manage, signing
from moolakata.store.entities.core import Activity, Secret
from moolakata.store.entities.links import Link
from moolakata.store.entities.users import User

NOW = dt.datetime(2026, 3, 2, 9, 30, tzinfo=dt.UTC)
EARLIER = NOW - dt.timedelta(days=2)
# Certificate keys' fingerprints: the one pinned, the next the peer announced, one it didn't.
PINNED, NEXT, ROGUE = "aa" * 32, "bb" * 32, "cc" * 32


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


# ---------- a signed call's answers, as the link keeps them (S11.6, link-protocol.md §4.5)


class Peer:
    """The other server, as `client.call` would reach it: `answer(path, data)` gives its
    answer or raises its refusal, and `presents` is the pinned certificate key an answer comes
    over (None: none pinned was presented). Each call made is kept in `calls`."""

    def __init__(self):
        self.calls: list[tuple[str, str, dict | None]] = []
        self.pins: list[frozenset[str] | None] = []  # the certificate keys each call pinned
        self.answer = lambda path, data: {"ok": True}
        self.presents: str | None = None

    def call(self, srv, address, peer_key, path, data=None, pins=None, seen=None):
        self.calls.append((address, path, data))
        self.pins.append(pins)
        out = self.answer(path, data)
        if self.presents and seen is not None:
            seen.append(self.presents)
        return out


@pytest.fixture
def peer(monkeypatch) -> Peer:
    p = Peer()
    monkeypatch.setattr(client, "call", p.call)
    monkeypatch.setattr(clock, "_fixed", NOW)
    return p


def _refusing(error: client.LinkError):
    def answer(path, data):
        raise error

    return answer


def _new_key() -> bytes:
    """A peer's link key, its public half raw."""
    return keys.raw_public(signing.Ed25519PrivateKey.generate().public_key())


def _link(srv, state: str = "active", address: str = "https://peer.test", **fields) -> str:
    fields.setdefault("peerKey", keys.b64(_new_key()))
    with srv.db.tx(unscoped="test") as s:
        row = Link(id=ids.new_id("Link"), state=state, role="inviter", address=address, **fields)
        s.add(row)
        return row.id


def _row(srv, link_id: str) -> Link:
    with srv.db.read(unscoped="test") as s:
        return s.get(Link, link_id)


def _admin(srv) -> str:
    with srv.db.read(unscoped="test") as s:
        return s.scalars(select(User.id).where(User.username == "admin")).one()


def _activity_since(srv, before: set[str]) -> list[tuple]:
    """The activity recorded since `before` (the ids there were): its kind, who did it, what
    it is about, and whether it is for admins."""
    with srv.db.read(unscoped="test") as s:
        return [
            (e.kind, e.actorId, e.subjectKind, e.subjectId, e.forAdmins)
            for e in s.scalars(select(Activity))
            if e.id not in before
        ]


def _activity_ids(srv) -> set[str]:
    with srv.db.read(unscoped="test") as s:
        return set(s.scalars(select(Activity.id)))


def test_a_certificate_key_presented_unannounced_waits_for_an_admin_and_the_link_says_so(
    server, peer
):
    """§4.5: the key is kept for an admin to accept, the link shows the refusal and has failed
    since the first such call; accepted, it is the one pinned, the failure gone, and the
    acceptance is in the admins' activity naming the admin."""
    said = "peer.test presented a certificate key other than the one this link was made with."
    peer.answer = _refusing(client.LinkError("certificate-changed", said, offered=ROGUE))
    first = _link(server, peerCert=PINNED, peerCertNext=NEXT)
    again = _link(server, peerCert=PINNED, lastError="unreachable", failingSince=EARLIER)
    for link_id in (first, again):
        with pytest.raises(client.LinkError) as e:
            manage.call(server, link_id, "/link/v1/ping")
        assert e.value.code == "certificate-changed"
    row = _row(server, first)
    assert (row.peerCert, row.peerCertNext, row.peerCertOffered) == (PINNED, NEXT, ROGUE)
    assert (row.lastError, row.failingSince) == (said, NOW)
    row = _row(server, again)
    assert (row.peerCertOffered, row.lastError, row.failingSince) == (ROGUE, said, EARLIER)

    admin, before = _admin(server), _activity_ids(server)
    manage.accept_certificate(server, first, admin)
    row = _row(server, first)
    assert (row.peerCert, row.peerCertNext, row.peerCertOffered) == (ROGUE, None, None)
    assert (row.lastError, row.failingSince) == (None, None)
    assert _activity_since(server, before) == [
        ("link.certificate-accepted", admin, "link", first, True)
    ]


def test_a_peer_with_no_link_with_this_one_marks_the_link_broken_and_says_what_to_do(server, peer):
    """S11.6: `not-linked` marks a pending, active or paused link broken, never ends it; the
    link says to end it or link again and has failed since the first failure. An ended or new
    link takes no mark, but says so all the same, and the peer's refusal is what the caller
    gets."""
    said = "The other server has no link with this one: end it, or link again."
    peer.answer = _refusing(client.LinkError("not-linked", "no such link"))
    fresh = _link(server)
    failing = _link(server, state="paused", failingSince=EARLIER)
    ended = _link(server, state="ended")
    for link_id in (fresh, failing, ended):
        with pytest.raises(client.LinkError) as e:
            manage.call(server, link_id, "/link/v1/exchange", {})
        assert (e.value.code, e.value.message) == ("not-linked", "no such link")
    got = {
        link_id: (r.state, r.brokenAt, r.lastError, r.failingSince)
        for link_id in (fresh, failing, ended)
        for r in [_row(server, link_id)]
    }
    assert got == {
        fresh: ("active", NOW, said, NOW),
        failing: ("paused", NOW, said, EARLIER),
        ended: ("ended", None, said, NOW),
    }


def test_an_answer_over_the_pinned_certificate_keeps_it_and_one_over_the_announced_pins_it(
    server, peer
):
    """§4.5: the peer's next key, announced, becomes the one pinned at the first answer over
    it; an answer over the pinned key, or over none pinned, changes nothing."""
    alone = _link(server, peerCert=PINNED)
    waiting = _link(server, peerCert=PINNED, peerCertNext=NEXT)
    peer.presents = PINNED
    assert manage.call(server, alone, "/link/v1/ping") == {"ok": True}
    assert manage.call(server, waiting, "/link/v1/ping") == {"ok": True}
    assert (_row(server, alone).peerCert, _row(server, alone).peerCertNext) == (PINNED, None)
    assert (_row(server, waiting).peerCert, _row(server, waiting).peerCertNext) == (PINNED, NEXT)
    peer.presents = None
    manage.call(server, waiting, "/link/v1/ping")
    assert (_row(server, waiting).peerCert, _row(server, waiting).peerCertNext) == (PINNED, NEXT)
    peer.presents = NEXT
    manage.call(server, waiting, "/link/v1/ping")
    assert (_row(server, waiting).peerCert, _row(server, waiting).peerCertNext) == (NEXT, None)


def test_an_announcement_of_no_new_certificate_key_changes_nothing(server):
    """§4.5: only a fingerprint other than the pinned one is kept as the next; anything else
    leaves the link's keys and its failure as they were."""
    alone = _link(server, peerCert=PINNED, lastError="unreachable", failingSince=EARLIER)
    waiting = _link(server, peerCert=PINNED, peerCertNext=NEXT)
    for link_id in (alone, waiting):
        for said in ("not one", PINNED, None):
            row = _row(server, link_id)
            assert manage.answer_certificate(server, row, {"fingerprint": said}) == {"ok": True}
    row = _row(server, alone)
    assert (row.peerCert, row.peerCertNext, row.peerCertOffered) == (PINNED, None, None)
    assert (row.lastError, row.failingSince) == ("unreachable", EARLIER)
    row = _row(server, waiting)
    assert (row.peerCert, row.peerCertNext, row.peerCertOffered) == (PINNED, NEXT, None)


# ---------- this server's own certificate key, announced (link-protocol.md §4.5)

OWN = "dd" * 32


def test_a_new_certificate_is_told_to_each_active_or_paused_link_not_yet_told_it(
    server, peer, monkeypatch
):
    """Each active or paused link that hasn't confirmed this key is told it, signed, and keeps
    that it was; one told it already, a link in any other state, and a removed link are not."""
    monkeypatch.setattr(certs, "own_key_read", lambda srv, use="link": OWN)
    told = {
        "active": _link(server, address="https://active.test"),
        "paused": _link(server, "paused", "https://paused.test", ownCertTold="ee" * 32),
    }
    untold = {
        "told already": _link(server, address="https://told.test", ownCertTold=OWN),
        **{
            state: _link(server, state, f"https://{state}.test")
            for state in ("invited", "requested", "pending", "ended")
        },
    }
    removed = _link(server, address="https://removed.test")
    with server.db.tx(unscoped="test") as s:
        s.get(Link, removed).mark_deleted(None, EARLIER)
    assert manage.announce_certificate(server) == 2
    assert sorted(peer.calls) == [
        ("https://active.test", "/link/v1/certificate", {"fingerprint": OWN}),
        ("https://paused.test", "/link/v1/certificate", {"fingerprint": OWN}),
    ]
    assert {k: _row(server, v).ownCertTold for k, v in told.items()} == {
        "active": OWN,
        "paused": OWN,
    }
    assert _row(server, untold["pending"]).ownCertTold is None


def test_a_link_that_cant_be_told_now_keeps_none_of_the_others_from_being_told(
    server, peer, monkeypatch
):
    """The one not reached is told at the next run; the rest are told at this one."""
    monkeypatch.setattr(certs, "own_key_read", lambda srv, use="link": OWN)
    links = [_link(server, address=f"https://peer-{n}.test") for n in range(3)]

    def answer(path, data):
        if len(peer.calls) == 1:
            raise client.LinkError("unreachable", "https://peer-?.test didn't answer.")
        return {"ok": True}

    peer.answer = answer
    assert manage.announce_certificate(server) == 2
    assert len(peer.calls) == 3, "each is called"
    missed = peer.calls[0][0]
    told = {_row(server, i).address: _row(server, i).ownCertTold for i in links}
    assert told == {a: (None if a == missed else OWN) for a in told}


# ---------- an invitation (S11.1.1, link-protocol.md §4.1)


def test_an_invitation_is_a_link_waiting_for_the_other_server_and_a_code_shown_once(
    server, monkeypatch
):
    """The code carries this server's link address, its link key's fingerprint, a one-time
    secret, of which the link keeps only the hash, for 24 hours, and its own certificate's key.
    The link names the admin who made it, as does the link key when the invitation makes it,
    and the invitation is in the admins' activity."""
    monkeypatch.setattr(clock, "_fixed", NOW)
    monkeypatch.setattr(certs, "own_key_read", lambda srv, use="link": OWN)
    with server.db.tx(unscoped="test") as s:
        settings.put(s, "publicUrl", "https://home.test", None)
    admin, before = _admin(server), _activity_ids(server)
    link, code = manage.invite(server, admin)
    c = manage.decode_code(code)
    assert c == {
        "a": "https://home.test",
        "f": keys.own_public(server)[1],
        "c": c["c"],
        "t": OWN,
    }
    row = _row(server, link.id)
    assert (row.state, row.role, row.createdById) == ("invited", "inviter", admin)
    assert row.codeHash == hashlib.sha256(c["c"].encode()).hexdigest()
    assert row.codeExpiresAt == NOW + dt.timedelta(hours=24)
    assert (row.address, row.peerKey) == (None, None)
    with server.db.read(unscoped="test") as s:
        key = s.scalars(select(Secret).where(Secret.recordType == "Setting")).one()
        assert (key.recordId, key.field, key.setById) == ("link", "privateKey", admin)
    assert _activity_since(server, before) == [("link.invited", admin, "link", link.id, True)]


# ---------- joining with a code (S11.1.2, S11.6, link-protocol.md §4.1)

# The inviting server's certificate key, as its code names it.
THEIRS = "ab" * 32


class Inviter:
    """The inviting server's unsigned hello, as `client.hello` would reach it: `answer` is
    what it says, and each hello made is kept in `hellos` with the certificate keys it
    pinned."""

    def __init__(self):
        self.key = _new_key()
        self.answer = {"protocol": 3, "key": keys.b64(self.key)}
        self.hellos: list[tuple[str, frozenset[str] | None]] = []

    def hello(self, srv, address, pins=None):
        self.hellos.append((address, pins))
        return self.answer

    def code(self, cert: str | None = THEIRS) -> str:
        return manage.encode_code(
            "https://peer.test/", keys.fingerprint(self.key), "one-time", cert
        )


@pytest.fixture
def inviter(server, peer, monkeypatch) -> Inviter:
    """The inviting server, answering a join with its version; this server's link address
    set, and its own certificate's key `OWN`."""
    i = Inviter()
    monkeypatch.setattr(client, "hello", i.hello)
    monkeypatch.setattr(certs, "own_key_read", lambda srv, use="link": OWN)
    peer.answer = lambda path, data: {"version": "1.4.0"}
    with server.db.tx(unscoped="test") as s:
        settings.put(s, "publicUrl", "https://home.test", None)
    return i


def test_joining_checks_the_inviters_key_then_asks_it_to_link_and_waits_for_its_admin(
    server, peer, inviter
):
    """§4.1: the hello and the join both pin the certificate key the code names; the join
    sends the code's secret, this server's address and its own certificate's key. The link
    waits for the other admin, keeps the peer's keys, version and protocol, names the admin
    who joined, counts as a good call now, and the request is in the admins' activity."""
    admin, before = _admin(server), _activity_ids(server)
    link = manage.join(server, inviter.code(), admin)
    assert inviter.hellos == [("https://peer.test/", frozenset([THEIRS]))]
    assert peer.calls == [
        (
            "https://peer.test/",
            "/link/v1/join",
            {"code": "one-time", "address": "https://home.test", "t": OWN},
        )
    ]
    assert peer.pins == [frozenset([THEIRS])]
    row = _row(server, link.id)
    got = {
        k: getattr(row, k)
        for k in (
            "state",
            "role",
            "address",
            "peerKey",
            "peerCert",
            "peerVersion",
            "peerProtocol",
            "createdById",
            "lastOkAt",
            "brokenAt",
        )
    }
    assert got == {
        "state": "pending",
        "role": "joiner",
        "address": "https://peer.test",
        "peerKey": keys.b64(inviter.key),
        "peerCert": THEIRS,
        "peerVersion": "1.4.0",
        "peerProtocol": 3,
        "createdById": admin,
        "lastOkAt": NOW,
        "brokenAt": None,
    }
    assert _activity_since(server, before) == [("link.requested", admin, "link", link.id, True)]


def test_joining_a_server_whose_certificate_is_public_pins_no_key(
    server, peer, inviter, monkeypatch
):
    """A code naming no certificate key, or naming something that isn't one, means the
    inviter's certificate is public: nothing is pinned, its system roots judge it. This
    server's own certificate public, the join sends no key of its own."""
    monkeypatch.setattr(certs, "own_key_read", lambda srv, use="link": None)
    admin = _admin(server)
    first = manage.join(server, inviter.code(None), admin)
    with server.db.tx(unscoped="test") as s:
        s.get(Link, first.id).state = "ended"
    second = manage.join(server, inviter.code("not a key"), admin)
    assert inviter.hellos == [("https://peer.test/", None)] * 2
    assert peer.pins == [None, None]
    assert [data for _, _, data in peer.calls] == [
        {"code": "one-time", "address": "https://home.test"}
    ] * 2
    assert (_row(server, first.id).peerCert, _row(server, second.id).peerCert) == (None, None)


@pytest.mark.parametrize("other", [True, False], ids=["another key", "no key"])
def test_a_server_without_the_key_the_code_names_is_sent_nothing(server, peer, inviter, other):
    """§4.1: the hello's key must be the one whose fingerprint the code carries; another, or
    none, is refused before the join is sent, and no link is made."""
    inviter.answer = {"protocol": 3, **({"key": keys.b64(_new_key())} if other else {})}
    with pytest.raises(client.LinkError) as e:
        manage.join(server, inviter.code(), _admin(server))
    assert (e.value.code, e.value.message) == (
        "fingerprint-mismatch",
        "The server at that address doesn't have the key the code names: nothing was sent.",
    )
    assert peer.calls == []
    with server.db.read(unscoped="test") as s:
        assert s.scalars(select(Link)).all() == []


def test_joining_a_server_already_linked_is_refused_before_anything_is_sent(server, peer, inviter):
    """S11.6: a link the two have that is neither ended nor broken is the link they have; a
    join is refused before the other server is asked."""
    have = _link(server, peerKey=keys.b64(inviter.key))
    with pytest.raises(client.LinkError) as e:
        manage.join(server, inviter.code(), _admin(server))
    assert (e.value.code, e.value.message) == (
        "already-linked",
        "These two servers are already linked.",
    )
    assert peer.calls == []
    assert (_row(server, have).state, _row(server, have).deleted) == ("active", False)


@pytest.mark.parametrize(("state", "broken"), [("ended", None), ("active", EARLIER)])
def test_joining_again_puts_the_old_link_aside_removed_by_the_admin_who_joined(
    server, peer, inviter, state, broken
):
    """S11.6: an ended link with the inviter is put aside for the new one, a broken one ended
    first (in the admins' activity); either is removed by the admin who joined."""
    admin = _admin(server)
    old = _link(server, state, peerKey=keys.b64(inviter.key), brokenAt=broken)
    before = _activity_ids(server)
    link = manage.join(server, inviter.code(), admin)
    row = _row(server, old)
    assert (row.state, row.deleted, row.deletedById) == ("ended", True, admin)
    ended = [("link.ended", admin, "link", old, True)] if broken else []
    assert sorted(_activity_since(server, before)) == sorted(
        [*ended, ("link.requested", admin, "link", link.id, True)]
    )
