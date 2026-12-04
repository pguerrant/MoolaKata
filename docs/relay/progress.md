# Relay progress: settling mutation survivors, lane 16

Batches 37 to 54 of area core (docs/relay/batch-N.txt; the area's batches are numbered across lanes 14 to 17): `moolakata/money.py`, `moolakata/net.py`, `moolakata/parsing.py`, `moolakata/ratelimit.py`, `moolakata/reimbursements.py`, `moolakata/runtime.py`; whole functions of about 40 survivors, a function with more a batch of its own, 684 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed), leaving out the stale core's `contract.py`. Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on pguerrant/MoolaKata.

## Batch 37

Files: `web/server/tests/test_money_exact.py` (new: `test_ids_money.py` is lane 14's), `web/server/tests/test_net.py`.

Counts (40): killed 28, standing 0, queued 12, bug 0, still left 0.

Killed: parse 11, 13, 14, 15 (a refusal's words, which the field shows); to_cents 3, 4, 6, 7, to_cent 4, 7, quantity 2, 3, 5, 6, quantity_str 7 (money rounds in its own context: a caller's few-digit, Inexact-trapping context and a thread context set in place to round half up change nothing); cents_str 1; Guard.allow 2, 3, 7, 8 and Guard.check 2, 3 (a host in capitals or with its root dot); Guard.check 19 (an IPv6 literal is never looked up); presented 6; _Stream.read 2, 4, _Stream.write 2, 4 (each read and write keeps its timeout; the inner network stream is a stand-in, the outside boundary).

Queued:
- `moolakata.money.x_parse__mutmut_7`: equivalent: a Decimal's text reads back as the same Decimal (NaN and -0 too), so taking it as given or through its text gives the same amount; conventions' Money and Quantity hand a Decimal through before parse anyway.
- `moolakata.money.x_quantity_str__mutmut_9`: equivalent: "F" writes only infinities and NaN differently (in capitals), and a quantity is finite: parse refuses the rest ("amounts must be finite").
- `moolakata.net.xǁCertificateRefusedǁ__init____mutmut_1`: equivalent: unread text: every catch (links' `_unreachable`, certs' `_probe`) writes its own words from `fingerprint`, never the exception's text.
- `moolakata.net.xǁGuardǁallow__mutmut_5`: equivalent: the host is lowered first, so it holds no capital X; stripping X's as well as dots changes nothing.
- `moolakata.net.xǁGuardǁallow__mutmut_10`: equivalent: as allow 5, for the hosts allowed by name.
- `moolakata.net.xǁGuardǁcheck__mutmut_5`: equivalent: as allow 5, for the host checked.
- `moolakata.net.xǁGuardǁcheck__mutmut_20`: equivalent: as allow 5: the lowered host has no X to strip beside the brackets.
- `moolakata.net.xǁGuardǁcheck__mutmut_14`: equivalent: `use or "XXXX"` differs only where hosts are allowed by name for a client named "" or "XXXX" (placeholder text, notes 13b); the clients are smtp, bitcoin and link. (`self._named.get(use, ())` would say the same: a `remove:` of the `or ""` if the owner likes.)
- `moolakata.net.xǁGuardǁcheck__mutmut_23`: remove: the system resolver's addresses never carry a `%scope` (getaddrinfo gives an IPv6 scope apart, in `info[4][3]`, checked on Python 3.14), and it is the only resolver the server builds, so `.split("%")[0]` never changes an address.
- `moolakata.net.xǁGuardǁcheck__mutmut_24`: remove: as check 23.
- `moolakata.net.xǁGuardǁcheck__mutmut_27`: equivalent: the resolver's addresses don't depend on the port (getaddrinfo gives the same addresses for a numeric port or none), and only the addresses are read.
- `moolakata.net.xǁUsingǁcheck__mutmut_2`: equivalent: the port reaches only the resolver, as check 27.

Also (not counted, notes 3): `Guard.check` 19, killed by a direct test, is code no caller reaches: remove: brackets never reach `check` (httpcore passes an IPv6 host bare, and every allowed host is a `urlsplit(...).hostname`), so `host.strip("[]")` serves only a direct call.

Proof: `pguerrant/MoolaKata:47342755179` (success): killed 28, survived 10, not run 2. Every change counted killed shows killed; the 10 survived and 2 not run (`parse` 7, `quantity_str` 9) are all queued ones. The money.py job ran about 2h50m (stats part 4 failed, so mutmut made its own stats).

Doubts:
1. Possible bug outside this batch: `system_resolver` keeps only `info[4][0]`, dropping an IPv6 scope, so a name an admin allowed by name that resolves to a link-local `fe80::…` address is dialed without its interface and fails (EINVAL; tried here). Not settled here (`system_resolver` has no survivor in this batch); maybe a question for the owner.
2. The rounding-mode test changes the thread's context in place (`getcontext().rounding`, restored in `finally`); it kills the `rounding=None` changes only because money.py's `setcontext(CONTEXT)` makes CONTEXT the importing thread's context, as it is in pytest's main thread and the proof's. If that reads as contrived, those four (to_cents 3, 6, quantity 2, 5) are `equivalent:` instead (CONTEXT already rounds half to even).

## Batch 38

Files: `web/server/tests/test_net.py`. Main merged in first (notes 17: #802 merged; c4552e27).

Counts (32): killed 22, standing 0, queued 10, bug 0, still left 0.

Killed: _Stream.start_tls 4, 7, 27, 29, 30 (a handshake keeps its time limit; a pinned connection names the key it met: the TLS connection is a stand-in presenting a real self-signed certificate, the outside boundary); _Backend.connect_tcp 7, 9, 10, 11, 14, 15, 16 (the socket goes to the checked address with the port, time limit, local address and options asked: httpcore's `SyncBackend.connect_tcp`, the socket opener, stands in); _Decoded.__init__ 13 (an answer named gzip but wrapped as zlib is refused); _Decoded.__iter__ 2, 11, 28, 35, 40 (an answer of exactly the ceiling, its stream's end in a second piece, is read whole in every coding, a byte more refused), 32 (a deflate answer breaking after its first piece is a decoding error, never retried as raw), 10, 12, 27 (an answer is never inflated past the ceiling and a byte: peak memory under `tracemalloc`, 2.0x the ceiling on the code, 5x and 78x on the changes, bound 3.5x).

Queued:
- `moolakata.net.xǁ_Backendǁconnect_tcp__mutmut_3`: equivalent: the port reaches only the resolver, whose addresses don't depend on it (batch 37's Guard.check 27, Using.check 2).
- `moolakata.net.xǁ_Decodedǁ_too_large__mutmut_1`: equivalent: unread text: every caller reports a network error by its type alone (prices' sources, bitcoin's sources, links' `_unreachable`); certs only logs it.
- `moolakata.net.xǁ_Decodedǁ__iter____mutmut_19`: equivalent: unread text, as _too_large 1.
- `moolakata.net.xǁ_Decodedǁ__iter____mutmut_13`: equivalent: zlib is asked for one byte more: an answer past the ceiling is refused either way, holding at most a byte more.
- `moolakata.net.xǁ_Decodedǁ__iter____mutmut_30`: equivalent: as iter 13, in the raw-deflate retry.
- `moolakata.net.xǁ_Decodedǁ__iter____mutmut_29`: equivalent: the raw-deflate retry runs only on the first piece, where `size` is 0, so `max - size + 1` and `max + size + 1` are the same.
- `moolakata.net.xǁ_Decodedǁ__iter____mutmut_31`: equivalent: `first` is read only as a truth value, and None is false as False is.
- `moolakata.net.xǁ_Decodedǁ__iter____mutmut_38`: equivalent: `flush()` never gives a byte here: each piece is given room for all it decodes to up to the ceiling and a byte, and one that fills that room is refused already, so nothing is left for flush (tried on 600 random answers in three wrappings); `size = len(out)` adds 0 either way. (`remove:` the flush's size check, keeping the flush, if the owner likes; iter 40 is killed only because the check is there, on an answer of exactly the ceiling.)
- `moolakata.net.xǁ_Decodedǁ__iter____mutmut_39`: equivalent: as iter 38.
- `moolakata.net.x_tls_context__mutmut_3`: equivalent: `SSLContext.check_hostname` is set from a truth value, so None sets it False (checked; notes 18: a change the library ignores).

Also (not counted, notes 3): connect_tcp 10, 11, 16, killed by a direct test, are code no caller reaches differently: shape: `_Network`'s pool is built with no local address or socket options, so httpcore always passes None for both.

Proof: `pguerrant/MoolaKata:47380996537` (success): killed 22, survived 10. Every change counted killed shows killed; the 10 survived are the queued ones. Its stats stage passed with main merged in (notes 17).

Doubts:
1. The memory test (iter 10, 12, 27) reads peak memory with `tracemalloc` and leans on CPython's zlib taking about twice a piece's output while it joins its buffers (2.0x the ceiling on the code). The 3.5x bound leaves about 1.5x of room on each side (5x on iter 12). If that reads as too fragile, the three are `mark:` instead, since nothing but memory tells them apart.
2. The flush block's size check (iter 38, 39 equivalent) matters only at exactly the ceiling (iter 40). The owner may prefer to drop the check and keep the flush.

## Batch 39

Files: `web/server/tests/test_net.py`.

Counts (26): killed 9, standing 0, queued 17, bug 0, still left 0.

Killed: _Transport.handle_request 25, 27, 33, 34 (an answer in no coding announcing more than the ceiling is refused before a piece of its body is taken, its connection let go), 32, 36 (one decoding to exactly the ceiling is read whole, announcing exactly the ceiling, or as gzip announcing more coded bytes than the ceiling), 21, 22 (an empty or blank Content-Encoding names no coding: read as sent), 55 (a decoded answer names neither its coding nor the length of its coded bytes). Every answer comes from `httpx.MockTransport` in `net.network`'s place, the outside boundary, as the file's other tests.

Queued:
- `moolakata.net.xǁ_Networkǁ__init____mutmut_3`: mark: the pool's connection limit is a tuning value no requirement names (notes 14).
- `moolakata.net.xǁ_Networkǁ__init____mutmut_13`: mark: as _Network 3.
- `moolakata.net.xǁ_Networkǁ__init____mutmut_8`: equivalent: httpcore's `ConnectionPool` defaults `max_connections` to 10, the value given.
- `moolakata.net.xǁ_Networkǁ__init____mutmut_4`: mark: the pool's kept-alive connections, a tuning value no requirement names.
- `moolakata.net.xǁ_Networkǁ__init____mutmut_9`: mark: as _Network 4 (httpcore's default is None, unlimited).
- `moolakata.net.xǁ_Networkǁ__init____mutmut_14`: mark: as _Network 4.
- `moolakata.net.xǁ_Networkǁ__init____mutmut_5`: mark: how long an idle connection is kept, a tuning value no requirement names.
- `moolakata.net.xǁ_Networkǁ__init____mutmut_10`: mark: as _Network 5 (httpcore's default is None, kept forever).
- `moolakata.net.xǁ_Networkǁ__init____mutmut_15`: mark: as _Network 5.
- `moolakata.net.xǁ_Transportǁhandle_request__mutmut_18`: equivalent: httpx's headers are read without regard to case.
- `moolakata.net.xǁ_Transportǁhandle_request__mutmut_20`: equivalent: the default is lowered at once, so "IDENTITY" reads as "identity".
- `moolakata.net.xǁ_Transportǁhandle_request__mutmut_28`: equivalent: as handle_request 18.
- `moolakata.net.xǁ_Transportǁhandle_request__mutmut_51`: equivalent: as handle_request 18 (httpx's `__delitem__` lowers the name too).
- `moolakata.net.xǁ_Transportǁhandle_request__mutmut_56`: equivalent: as handle_request 51.
- `moolakata.net.xǁ_Transportǁhandle_request__mutmut_24`: equivalent: unread text: every caller reports a network error by its type alone (prices' sources and cboe, bitcoin's sources and node, links' `_unreachable`); certs only logs the type; quotes and refresh log `%r` only of an error a source didn't wrap, and every source wraps these.
- `moolakata.net.xǁ_Transportǁhandle_request__mutmut_37`: equivalent: unread text, as handle_request 24.
- `moolakata.net.xǁ_Transportǁhandle_request__mutmut_42`: equivalent: unread text: `_Decoded`'s host is read only in its refusals' words (`_too_large`, the damaged answer's DecodingError), as handle_request 24.

Also (not counted, notes 3): handle_request 55, killed by a direct test of the decoded answer's headers, can't matter through a caller today: httpx never checks a response's Content-Length against what it reads, and no caller reads an answer's Content-Length (links' signing reads its own headers only). Kept as the rule the code's comment states ("httpx sees the answer as it now is"); not a `remove:`.

Proof: `pguerrant/MoolaKata:47389905001` (success): killed 9, survived 17. Every change counted killed shows killed; the 17 survived are the queued ones. Each change was also tried first on a scratch copy of net.py (notes 1), giving the same split.

Doubts:
1. handle_request 25, 27, 33, 34 differ from the code only in when the refusal comes (before the body is taken, rather than after the ceiling's worth of it is read and decoded); the test pins that as the rule, since that early check is the only reason the line is there. If the owner reads the announced length as a mere saving, they're `mark:` or `remove:` of the early check instead.
2. The _Network tuning values (pool size, kept-alive count, idle expiry) are queued `mark:`; the owner may prefer `# pragma: no mutate` on the whole pool constructor.
