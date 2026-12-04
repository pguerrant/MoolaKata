"""What the quick worker's sandbox holds, as Settings › Receipts and the admins' alert ask it
(requirements S9.8.4.2): what the worker said when it started, once its self-test has answered;
none when it won't; what the host offers while no worker has started. And the thumbnails it
draws, checked as it answers them. The worker process is the one stand-in: what `Worker` sends
down its pipe is read as the worker reads it and answered by the worker's own `handle` (or as a
test sets it), so the job's name and file are the real code's on both sides. The kernel's
answer to Landlock's version query is the other."""

import base64
import json

import pytest

from moolakata import parsing
from moolakata.receipts import worker
from moolakata.receipts.reading import Worker

# Distinct values, so a state read from anywhere else, or not copied whole, shows.
SAID = {"seccomp": True, "landlock": False, "core": True}


class _Process:
    """The worker's process as `Worker` sees it, without starting one."""

    stdin = stdout = None

    def poll(self):
        return None

    def kill(self):
        pass

    def wait(self, timeout=None):
        return 0


@pytest.fixture
def piped(monkeypatch):
    """A quick worker whose process answers each job through the worker's `handle`, or as the
    test sets `box["recv"]`; started fresh for the test and stopped after it."""
    box: dict = {"sent": b"", "starts": 0}

    def start(self):
        box["starts"] += 1
        self.proc = _Process()
        self.state = dict(SAID)

    def send(self, data, deadline):
        box["sent"] += bytes(data)

    def recv(self, deadline):
        if "recv" in box:
            return box["recv"]()
        sent, box["sent"] = box["sent"], b""
        n = int.from_bytes(sent[:4], "big")
        job = json.loads(sent[4 : 4 + n])
        size = int.from_bytes(sent[4 + n : 8 + n], "big")
        return worker.handle(job, sent[8 + n : 8 + n + size])

    monkeypatch.setattr(Worker, "_start", start)
    monkeypatch.setattr(Worker, "_send", send)
    monkeypatch.setattr(Worker, "_recv", recv)
    monkeypatch.setattr(parsing, "_data_dir", None)
    parsing.stop()
    yield box
    parsing.stop()  # no later test finds the quick worker without its process


def test_the_sandbox_is_what_the_quick_worker_said_once_its_self_test_answers(piped):
    assert parsing.sandbox() == SAID
    assert parsing._worker.state == SAID, "the answer is a copy: the worker's own is kept"


def test_the_sandbox_is_none_when_the_self_test_fails(piped):
    """A self-test that takes longer than its limit stops the worker: what it said when it
    started is no longer what holds, so the sandbox is none, as for a worker that won't start."""
    assert parsing.sandbox() == SAID

    def slow():
        raise TimeoutError

    piped["recv"] = slow
    assert parsing.sandbox() is None
    piped["recv"] = lambda: {"error": "the reader failed (OSError)"}
    assert parsing.sandbox() is None


@pytest.fixture
def host(monkeypatch):
    """The kernel's answer to Landlock's version query, as the test sets it, and the file
    sandbox not pinned, so what this host offers is read."""
    from moolakata import sandbox as kernel

    abi = {"v": 0}
    monkeypatch.setattr(kernel, "_syscall", lambda *a: abi["v"])
    monkeypatch.setattr(parsing, "PINNED", None)
    return abi


def test_without_a_started_quick_worker_the_file_sandbox_is_whether_the_host_offers_landlock(
    piped, host, monkeypatch
):
    """S9.8.4.2: Landlock version 1 or later keeps reading out of the data directory. Asking
    doesn't start the worker: the admins' alert asks on every check."""
    for v, offered in ((0, False), (1, True), (2, True)):
        host["v"] = v
        assert parsing.file_sandbox() is offered, v
    assert piped["starts"] == 0
    assert parsing._worker is None

    def wont(self):
        raise OSError

    monkeypatch.setattr(Worker, "_start", wont)
    assert parsing.file_sandbox(start=True) is None, "a worker that won't start: none"
    assert parsing.file_sandbox() is True, "it found nothing: what the host offers"


def test_once_the_quick_worker_has_started_the_file_sandbox_is_what_it_found(piped, host):
    host["v"] = 3  # the host offers Landlock; the worker found it didn't hold (SAID)
    assert parsing.file_sandbox(start=True) is False
    assert parsing.file_sandbox() is False
    assert piped["starts"] == 1


def _riff(size: int, kind: bytes = b"WEBP") -> bytes:
    return b"RIFF" + (size - 8).to_bytes(4, "little") + kind + bytes(size - 12)


def test_a_thumbnail_for_another_user_is_drawn_by_a_fresh_quick_worker(piped):
    """S9.8.4.2: a file that takes the worker over never sees another user's."""
    small = _riff(64)
    piped["recv"] = lambda: {"webp": base64.b64encode(small).decode()}
    for user in ("User_a", "User_a", "User_b"):
        assert parsing.thumbnail(b"a photo", "image/png", user=user) == small
    assert piped["starts"] == 2


def test_a_thumbnail_is_a_whole_webp_of_at_most_2_mib_sent_as_strict_base64(piped):
    """What the worker answers is checked here (S9.8.4.2): a file that takes it over may
    answer anything. The text's length is refused before it is decoded, with a few
    characters' slack: 2 MiB and 5 bytes is the smallest image whose text is past it."""

    def drawn(text):
        piped["recv"] = lambda: {"webp": text}
        return parsing.thumbnail(b"a photo", "image/png", user="User_a")

    largest = _riff(2 * 1024 * 1024)
    assert drawn(base64.b64encode(largest).decode()) == largest
    assert drawn(base64.b64encode(_riff(2 * 1024 * 1024 + 5)).decode()) is None
    text = base64.b64encode(_riff(64)).decode()
    assert drawn(text) == _riff(64)
    assert drawn(text[:8] + "\n" + text[8:]) is None, "not strict base64"
    assert drawn(base64.b64encode(_riff(64, b"WAVE")).decode()) is None, "RIFF, but not a WebP"


def test_a_worker_answer_carrying_an_error_is_no_thumbnail_whatever_else_it_carries(
    piped, monkeypatch
):
    """S9.8.4.2: an answer is checked here field by field. `Worker.call` already hands an error
    back alone; the thumbnail's own check holds even for an answer that kept its image, so the
    stand-in here is `Worker.call` itself, answering as a taken-over worker might."""
    webp = _riff(64)
    answer = {"error": "the file is damaged", "webp": base64.b64encode(webp).decode()}
    monkeypatch.setattr(Worker, "call", lambda self, op, data, limit, **k: answer)
    assert parsing.thumbnail(b"a photo", "image/png", user="User_a") is None
    answer.pop("error")
    assert parsing.thumbnail(b"a photo", "image/png", user="User_a") == webp, "it is the error"
