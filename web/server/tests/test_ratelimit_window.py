"""A rate limit's window (requirements S13.7.5): its counts, and the keys it holds. Time is
the window's own clock, set by the test."""

from moolakata.ratelimit import Window


def test_a_window_forgets_a_key_once_its_events_have_lapsed_and_keeps_one_still_counting():
    """S13.7.5.5: a counter is dropped once what it counted has lapsed, so keys never seen again
    (addresses, sessions) don't pile up: once a window, a key whose last event has lapsed, or
    that holds none, is forgotten; one whose events still count is kept, and goes on counting."""
    now = [0.0]
    w = Window(2, 10, clock=lambda: now[0])
    w.hit("lapsed")
    now[0] = 9.0
    assert (w.hit("busy"), w.hit("busy")) == (0.0, 0.0)
    now[0] = 10.0  # a window since the last sweep: "lapsed" last counted 10 s ago
    w.hit("new")
    assert len(w) == 2
    assert w.hit("busy") == 9.0, "its two events still count"
    now[0] = 25.0
    assert w.count("busy") == 0  # its events lapsed, its key held empty
    now[0] = 30.0
    w.hit("new")
    assert len(w) == 1, "the emptied key is forgotten"
