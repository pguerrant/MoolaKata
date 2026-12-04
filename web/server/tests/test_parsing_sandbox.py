"""What the quick worker's sandbox holds, as Settings › Receipts asks it (requirements S9.8.4.2):
what the worker said when it started, once its self-test has answered; none when it won't. The
worker process is the one stand-in: what `Worker` sends down its pipe is read as the worker
reads it and answered by the worker's own `handle`, so the job's name and file are the real
code's on both sides."""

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
    box: dict = {"sent": b""}

    def start(self):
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
