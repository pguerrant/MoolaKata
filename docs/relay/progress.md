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

## Batch 40

Files: `web/server/tests/test_net.py`, `web/server/tests/test_parsing_sandbox.py` (new: no parsing test file of lane 16's own; the sandbox's earlier tests are in `test_reading.py`).

Counts (35): killed 19, standing 0, queued 16, bug 0, still left 0.

Killed: Client.__init__ 9, 12, 13, 14 (a call's User-Agent is "MoolaKata"), 15 (only gzip and deflate are asked for, though httpx asks for br and zstd where their libraries are installed: httpx's `_client.ACCEPT_ENCODING` set to that, standing for the installed libraries), 32 (S13.5: every call has a time limit on connecting, reading, writing and the pool), 49 (a redirect is handed back, never followed), 39 (a caller's other httpx settings are kept: `base_url`); get_bytes 4 (a whole read sends its caller's headers, as Tiingo's key); sandbox 2, 3, 6, 7, 11, 12, 14, 16 (the sandbox is what the worker said at start once its self-test answers), 9, 10 (none when the self-test times out or answers an error, though the stopped worker still holds what it said). The worker process is the one stand-in (`Worker._start`, `_send`, `_recv`): the frames `Worker` sends are read back and answered by the worker's own `handle`. The net tests use `httpx.MockTransport` in `net.network`'s place, as the file's others.

Queued:
- `moolakata.net.xǁClientǁ__init____mutmut_4`: equivalent: unread text: the TypeError for `verify` is a programmer's error no caller makes (none passes `verify`), read by no user.
- `moolakata.net.xǁClientǁ__init____mutmut_5`: equivalent: unread text, as Client 4.
- `moolakata.net.xǁClientǁ__init____mutmut_6`: equivalent: unread text, as Client 4.
- `moolakata.net.xǁClientǁ__init____mutmut_7`: equivalent: unread text, as Client 4.
- `moolakata.net.xǁClientǁ__init____mutmut_10`: equivalent: a header's name is read without regard to case (RFC 9110 §5.1; httpx replaces its own User-Agent whatever the case), so only the name's spelling on the wire differs.
- `moolakata.net.xǁClientǁ__init____mutmut_11`: equivalent: as Client 10.
- `moolakata.net.xǁClientǁ__init____mutmut_16`: equivalent: as Client 10, for Accept-Encoding.
- `moolakata.net.xǁClientǁ__init____mutmut_17`: equivalent: as Client 16.
- `moolakata.net.xǁClientǁ__init____mutmut_36`: mark: without the line httpx's own 5 s limit applies, still a limit on every step: which limit is a tuning value no requirement names (notes 14; S13.5 says only "with timeouts").
- `moolakata.net.xǁClientǁ__init____mutmut_33`: equivalent: httpx reads `follow_redirects` as a truth value, so None follows none, as False.
- `moolakata.net.xǁClientǁ__init____mutmut_37`: equivalent: httpx's own default is `follow_redirects=False`.
- `moolakata.net.xǁClientǁ__init____mutmut_50`: remove: `Client._max` is never read (the ceiling is `_Transport`'s own `_max`).
- `moolakata.parsing.x__call__mutmut_10`: equivalent: `Worker.call`'s default limit, `reading.TIME_LIMIT`, is 60 s, as `parsing.LIMIT` is.
- `moolakata.parsing.x_sandbox__mutmut_8`: equivalent: the worker's `selftest` never reads the file sent with it, so four bytes of one change nothing it answers.
- `moolakata.parsing.x_sandbox__mutmut_13`: shape: the guard differs only when the worker is gone, or holds no state, after a self-test it answered: only another thread's `stop` or `use_data_dir` in the gap between `_call` and the second hold of the lock makes that. Reading the state under the same hold as the call (`_call` handing it back) would make the gap impossible and the guard needless.
- `moolakata.parsing.x_sandbox__mutmut_15`: shape: as sandbox 13.

Also (not counted, notes 3): Client 39, killed by a direct test, is code no caller reaches differently: remove: no caller passes Client a keyword beyond `max_bytes`, `pins`, `use` and `headers` (popped first), so `**kw` always reaches httpx empty. Kept as the signature's rule; the owner may prefer to drop `**kw`.

Proof: `pguerrant/MoolaKata:47397166368` (success): killed 19, survived 16. Every change counted killed shows killed; the 16 survived are the queued ones. Each change was also tried first on a scratch copy of the module (notes 1), giving the same split.

Doubts:
1. The Accept-Encoding test (Client 15) sets httpx's private `_client.ACCEPT_ENCODING` to what httpx builds where brotli and zstandard are installed: a library default standing for the environment, not the module's own code. With neither library installed (as now) httpx's default is already "gzip, deflate", so without that stand-in Client 15 is `equivalent:`, and the explicit header only guards against a dependency bringing brotli in.
2. The sandbox tests stand in for the worker process at `Worker._start`, `_send` and `_recv` (as `test_reading.py`'s `no_process` does), answering through the worker's real `handle`. The started worker's state is set by the stand-in, since `_start` computes it from the process's hello.
3. sandbox 13, 15 (`shape:`) mark a real gap, if a narrow one: `use_data_dir` or `stop` from another thread between the self-test and reading the state. A test could force it only by hooking the lock or the answer's `in` check, so it is left to the owner's choice of closing the gap.

## Batch 41

Files: `web/server/tests/test_parsing_sandbox.py`.

Counts (37): killed 26, standing 0, queued 11, bug 0, still left 0.

Killed: file_sandbox 1, 9, 10, 13, 14 (with no started quick worker, the file sandbox is whether the host offers Landlock 1 or later, and asking never starts the worker, as the admins' alert asks), 3, 4, 6, 7, 8, 11, 12 (once the worker started, it is what the worker found, not the host), 5 (none when the worker won't start, and the host's answer after); thumbnail 5, 9 (S9.8.4.2: another user's thumbnail is drawn by a fresh worker); _bytes 5, 7, 9 (a 2 MiB thumbnail, the largest, is read whole), _bytes 8 and thumbnail 29, 30, 31 (2 MiB and 5 bytes, the smallest whose text is past the bound, is none), _bytes 16, 18, 19 (text that isn't strict base64 is none), thumbnail 33 (a RIFF that isn't a WebP is none). Stand-ins: the worker process (the file's `piped` fixture, now counting starts; its answers set by the test where it checks the answer) and the kernel's Landlock version query (`sandbox._syscall`), both outside boundaries.

Queued:
- `moolakata.parsing.x__bytes__mutmut_4`: equivalent: `>=` differs only for text exactly at the bound, and neither caller's bound is a whole base64 length (a thumbnail's 2796210 is 2 more than a multiple of 4, a photo's 89478493 1 more), which the strict decode refuses either way.
- `moolakata.parsing.x__bytes__mutmut_6`: equivalent: for a whole number of characters, `len > ⌊4·limit/3⌋ + 8` and `len > 4·limit/3 + 8` hold together.
- `moolakata.parsing.x__bytes__mutmut_10`: equivalent: the one length it lets through, the bound plus 1, is never a whole base64 length (`limit * 4 // 3` is 0, 1 or 2 more than a multiple of 4), so the strict decode refuses it.
- `moolakata.parsing.x__bytes__mutmut_11`: equivalent: unread text: both callers catch `Malformed` and give their own answer (a thumbnail none, a photo "the photo can't be shown").
- `moolakata.parsing.x__bytes__mutmut_12`: equivalent: unread text, as _bytes 11.
- `moolakata.parsing.x__bytes__mutmut_13`: equivalent: unread text, as _bytes 11.
- `moolakata.parsing.x__bytes__mutmut_23`: equivalent: unread text, as _bytes 11.
- `moolakata.parsing.x__bytes__mutmut_24`: equivalent: unread text, as _bytes 11.
- `moolakata.parsing.x__bytes__mutmut_25`: equivalent: unread text, as _bytes 11.
- `moolakata.parsing.x_thumbnail__mutmut_12`: remove: a guard restating another: `Worker.call` hands an error back as `error` alone (whatever else the worker sent), so the answer holds no `webp` and the thumbnail is none either way.
- `moolakata.parsing.x_thumbnail__mutmut_13`: remove: as thumbnail 12.

Proof: `pguerrant/MoolaKata:47406953071` (success): killed 26, survived 11. Every change counted killed shows killed; the 11 survived are the queued ones. Each change was also tried first on a scratch copy of parsing.py (notes 1), giving the same split.

Doubts:
1. `_bytes` bounds the answer's text before decoding, with 8 characters' slack, so a thumbnail up to 4 bytes past 2 MiB (and a photo a few bytes past 64 MiB) is taken. Not counted a bug (the bound guards memory, and a few bytes don't matter); the test pins 2 MiB read and 2 MiB + 5 bytes refused, leaving the slack itself unpinned. The owner may prefer a bound on the decoded bytes, which would also make _bytes 4, 6, 10 matter.

Ruling (coordinator, after the proof): `parsing.x_thumbnail__mutmut_12` and `_13` repeat a check `Worker.call` makes, a second guard (notes 22), so they are kept and killed directly, not queued `remove:`. Test: `test_a_worker_answer_carrying_an_error_is_no_thumbnail_whatever_else_it_carries` in `web/server/tests/test_parsing_sandbox.py`, with `Worker.call` itself the stand-in (a taken-over worker's answer carrying an error and an image); tried on a scratch copy of parsing.py, both caught. Both names are added to `batch-42.names`, so batch 42's proof covers them. Counts now (37): killed 28, standing 0, queued 9, bug 0, still left 0.

## Batch 42

Files: `web/server/tests/test_parsing_sandbox.py`.

Counts (26): killed 24, standing 0, queued 2, bug 0, still left 0.

Killed: as_jpeg 2, 8, 9 (a photo is drawn by the worker's own `jpeg` job), 3 (the file is what is sent), 4, 7 (S9.8.4.2: another user's photo is drawn by a fresh worker), 28, 29, 30, 31, 32 (a photo is a JPEG of at most 64 MiB: 64 MiB read whole, 64 MiB and 6 bytes, the smallest whose text is past the bound, refused), 33, 34, 35, 38 (any other answer, not strict base64, not a JPEG or none drawn, is refused as "the photo can't be shown", the words the receipt's page shows after "The photo can't be shown: "); text_layer 26, 31 (a line of 2,000 characters is read, 2,001 refused; lines past the 20,000th left unread); _parsed 11, 12, 13 (an import answered out of shape fails as "the reader answered out of turn", the words its job shows); read_ofx 4, 7, read_csv 5, 9 (S9.8.4.2: another user's import is read by a fresh worker). Stand-in: the worker process, through the file's `piped` fixture (its own `handle` answers the photo and import jobs; the test sets the answer where it checks one). Each change was tried first on a scratch copy of parsing.py (notes 1), giving the same split.

Queued:
- `moolakata.parsing.x_as_jpeg__mutmut_27`: equivalent: `b"\xFF\xD8\xFF"` and `b"\xff\xd8\xff"` are the same bytes; only the literal's spelling differs.
- `moolakata.parsing.x_text_layer__mutmut_29`: equivalent: unread text: the one caller (`connector/files.py`'s `_keep`) catches the ReadError and keeps the PDF by its name alone, never showing the words.

Also proved here (batch 41's ruling, counted under batch 41): `moolakata.parsing.x_thumbnail__mutmut_12`, `_13`.

Proof: `pguerrant/MoolaKata:47418099595` (success): killed 26, survived 2. Every change counted killed shows killed (batch 42's 24 and batch 41's thumbnail 12, 13); the 2 survived are the queued ones.

Doubts:
1. The 64 MiB photo bound, like batch 41's 2 MiB thumbnail and the text layer's 2,000 characters and 20,000 lines, is no requirement's number: S9.8.4.2 says only that the server checks the worker's answer field by field. Pinned as a rule (the answer's shape, as batch 41 did), not as a tuning value (notes 14). If the coordinator reads them as tuning, as_jpeg 30, 31, 32 and text_layer 26, 31 become `mark:` (as_jpeg 28, 29, a 64-byte bound, stay killed by any ordinary photo).
2. The 64 MiB test builds an 89 MB base64 text twice (about 0.4 s and a few hundred MB for a moment); under the brief's second, but the heaviest test in the file.

## Batch 43

Files: `web/server/tests/test_parsing_sandbox.py`, `web/server/tests/test_ratelimit_window.py` (new: no file of this lane's held ratelimit's tests; `test_core.py` and `test_small_edges.py` are closed to lanes, notes 15).

Counts (38): killed 38, standing 0, queued 0, bug 0, still left 0.

Killed: propose_csv 1, 5, 9 (S1.3.2: a trade history's columns are guessed only when asked, for an account that holds instruments), 6, 10 (S9.8.4.2: another user's CSV is proposed by a fresh worker), 68, 69, 72, 73, 80, 81 (the server returns the proposal's headers, sample, mapping and trailer), 82, 84, 86, 87 (a trailer of 2 is returned as 2), 83, 85, 88 (a proposal naming no trailer has 0), 33, 34, 37, 38, 42, 46, 47, 50, 51, 60, 61 (S9.8.4.2, checked field by field: 500 headers of 200 characters, 8 sample rows of 500 cells of 500 characters and mapping values of 200 taken, one more of any refused), 36, 49 (a header or cell that isn't text refused, not a TypeError), 44, 45 (a row's length and its cells each checked), 65, 66, 67 (refused in the words the import's job shows, "the reader answered out of turn"); Window._sweep 5, 6 (S13.7.5.5: once a window a lapsed or emptied key is forgotten, one whose events still count kept and still counting; the window's clock set by the test). Stand-in: the worker process, through the file's `piped` fixture (its own `handle` answers the trade-history proposal; the test sets the answer where it checks the bounds). Each change was tried first on a scratch copy of parsing.py and ratelimit.py (notes 1), giving the same split.

Also (not counted, notes 3): propose_csv 1, killed by a direct call, is a default no caller leaves: remove: `ui/imports.py`, the one caller, always passes `trades` (whether the account holds instruments). And propose_csv 83, 85, 88 are a shape the worker never sends: shape: `csvfile.propose` always names a trailer, so the default 0 serves only a taken-over worker's answer.

Proof: `pguerrant/MoolaKata:47426608144` (success): killed 38, survived 0.

Doubts:
1. The proposal's bounds (500 headers, 200-character headers and mapping values, 8 sample rows, 500 cells of 500 characters) are pinned as S9.8.4.2's field-by-field check of an untrusted worker, as batch 42's ruling kept the photo and text-layer bounds; the area PR would name them in S9.8.4.2 beside those.
2. A proposal with no trailer is taken as trailer 0 (pinned as the code states); the owner may prefer refusing it as out of turn, like any other missing field of the answer, which would make 83, 85, 88 a `bug:` instead.

## Batch 44

Files: `web/server/tests/test_ratelimit_window.py`, `web/server/tests/test_ratelimit_sign_in.py` (new: SignInGuard's rules), `web/server/tests/test_reimbursements_sums.py` (new: `test_reimbursements.py` is lane 21's, notes 15).

Counts (32): killed 27, standing 0, queued 5, bug 0, still left 0.

Killed: Window.hit 4, wait 6, count 5 (S13.7.5: an event counts inside its window, gone from the count, the wait and the limit from the instant it lapses); hit 9, 10, wait 12, 13 (past the limit the wait runs to the oldest event's lapse; the clock starts past 0); Window.check 4, too_many 2, 10, 11 (refused as 429 `rate-limited`, "Too many calls. Try again in a moment.", Retry-After the whole seconds, at least 1); address_key 5, 6 (a host that isn't an address counts as itself; a missing one, None or the sign-in's "-", as one key); SignInGuard._trim 4 (a failure lapses at its instant, 15 minutes on); _count 4 (only failures inside 15 minutes lock); asked 1, 2 (by default the tenth reset request locks for 15 minutes); locked 13 (half a second left reads as half a second, 0 at the instant); _sweep 3, 6, 11 (S13.7.5.5: the sweep keeps failures, slowed usernames and wrong codes that still count, and they go on counting toward the lock, the pause and the fifth code, S10.1.6.3); failed 8 (a username holds only its failures of the last 15 minutes: a direct look at `_by_user`, notes 2 and 22); code_done 1 (a done two-step sign-in forgets its wrong codes); reimbursements._sums 11, 15, 20, 22 (a spending paid back by two deposits has their sum, a deposit paying two spendings theirs, another's pairing isn't in it, and the 501st id asked is summed once). Records built through the API (user, account, transactions, pairings); no stand-ins. Each change was tried first on a scratch copy of ratelimit.py and reimbursements.py (notes 1), giving the same split.

Queued:
- `moolakata.ratelimit.x_address_key__mutmut_10`: equivalent: `ip_network` reads `strict` as a truth value (`if strict:`), so None is False (notes 18).
- `moolakata.ratelimit.xǁSignInGuardǁ_sweep__mutmut_1`: mark: the sweep's cadence (once a window) is a cost choice no requirement names; with `now + swept` it sweeps on every call, forgetting only what has already lapsed, sooner. No caller's answer differs: lapsed failures and ended locks count for nothing anyway, and a pending sign-in's codes go after 15 minutes when the sign-in itself lasts five (`twostep.pending_user` refuses it first); only `held()`, read by tests alone, shows the difference.
- `moolakata.ratelimit.xǁSignInGuardǁlocked__mutmut_12`: equivalent: `left >= 0` differs only at `left == 0`, where it gives `left`, 0.0, the same as the 0.0 it replaces.
- `moolakata.ratelimit.xǁSignInGuardǁdelay__mutmut_14`: equivalent: at n == 3, `min(5.0, 0.5 * (3 - 3))` is 0.0, the same as the 0.0 it replaces.
- `moolakata.ratelimit.xǁSignInGuardǁcode_wrong__mutmut_14`: equivalent: the pop runs only when `n + 1 >= 5`, so four wrong codes are held under the key (n came from it, under the lock): it is always there, and pop's default is never used.

Also (not counted, notes 3): asked 1, 2, killed by a direct call, are defaults no caller leaves: remove: `ui/session.py`, the one caller, always passes Settings' `lockoutFailures` and `lockoutMinutes`. And failed 8 is a second trim (notes 22): every caller asks `delay` for the username first, which trims it, so only the memory between the two differs.

Proof: `pguerrant/MoolaKata:47434971361` (success): killed 27, survived 4, not run 1. Every change counted killed shows killed; the 4 survived and 1 not run (`locked` 12) are the queued ones.

Doubts:
1. failed 8 is killed by looking at the guard's private `_by_user` (no public count of a username's held failures; `held()` counts keys). Following notes 22 as a second trim; if the coordinator reads it as code no caller needs, it is `remove:` instead.
2. `_sweep` 1 is queued `mark:` as a cost cadence (notes 14 in spirit: not a value, but a "how often" no requirement names). Batch 43 killed Window._sweep 5, 6, which forget wrongly; this one only forgets correctly, more often.
3. address_key 6 is killed by asking that None and the sign-in's "-" be one key, a consistency the code gives (gate and hellos pass None, the sign-in "-"), rather than by naming data "XX-XX" (notes 13b). If that consistency isn't a rule (no limiter gets both), it is `equivalent:` instead.

## Batch 45

Files: `web/server/tests/test_reimbursements_marks.py` (new: `test_reimbursements.py` is lane 21's, notes 15; `test_reimbursements_sums.py` holds the sums alone).

Counts (38): killed 31, standing 0, queued 7, bug 0, still left 0.

Killed: marked 8, 20 (S2.9: only the accounts asked; the caller reads as the server, so nothing else narrows it), 9, 21 (a deleted transaction's marks, whole or a part's, aren't awaited), 22 (nor a deleted part's), 41 (an unpaired pairing pays nothing), 49 (two pairings of one spending add up), 52, 56, 70, 74, 75, 76 (each mark carries its own spending id, payee, category and who owes it, a part's from the part), 93 (a transaction's parts by their ids whichever order the database gives the rows in, read with `reverse_unordered_selects` off and on, notes 16a), 94 (a transaction marked whole and in a part too is listed whole first: the save holds both marks); offers 2, 3 (nothing offered for a mark with nothing awaited, a second guard beside the caller's `awaited > 0`, notes 22), 4 (a dollar awaited is offered), 15 (only the accounts asked), 16 (not a deleted deposit), 17 (not a transfer), 19 (not a dividend, a trade's), 20, 27 (from the spending's own day), 21, 28 (to 90 days after it, S2.9.2), 26, 43 (a deposit of a dollar, a dollar free, is offered), 36, 37 (a deposit is offered at what of it isn't yet pairing other spending), 42 (one all paired is not). Records built through the API (accounts, transactions with parts, a dividend, a transfer, pairings, deletes); `marked` and `offers` called with an unscoped session; no stand-ins. Each change was tried first on a scratch copy of reimbursements.py (notes 1), giving the same split.

Queued:
- `moolakata.reimbursements.x_marked__mutmut_25`: equivalent: Split has one foreign key to Transaction (`transactionId`), so the join SQLAlchemy infers is the one written.
- `moolakata.reimbursements.x_marked__mutmut_27`: equivalent: as marked 25.
- `moolakata.reimbursements.x_marked__mutmut_40`: equivalent: without the filter every live pairing is read, but `paid` is looked up only at the marks' own (spending, part) keys, so the others' sums are never read; only the work differs.
- `moolakata.reimbursements.x_offers__mutmut_1`: mark: offering at most 5 deposits is a choice no requirement names (S2.9.2 says only which deposits are offered; notes 14).
- `moolakata.reimbursements.x_offers__mutmut_18`: equivalent: a transaction of 0 or less has nothing free (its amount less paired sums the table's `amount > 0` check keeps positive), so the `f > 0` filter drops it anyway.
- `moolakata.reimbursements.x_offers__mutmut_25`: equivalent: as offers 18, for a transaction of exactly 0.
- `moolakata.reimbursements.x_offers__mutmut_49`: equivalent: the second key differs only where the free amount equals the amount awaited, where the first key already sets those deposits apart, and among them it is the same for all.

Also (not counted, notes 3): offers 2, 3 repeat the caller's own filter (`ui/reimbursements.awaiting` keeps only marks with something awaited), killed by a direct call as a second guard (notes 22).

Proof: `pguerrant/MoolaKata:47445637161` (success): killed 30, survived 8 (marked 94 among them, before its test). Second proof, with marked 94's test: `pguerrant/MoolaKata:47450119705` (success): killed 31, survived 7. Every change counted killed shows killed; the 7 survived are the queued ones.

Doubts:
1. A transaction can be marked reimbursable as a whole and in its parts at once (the save checks each mark against its own amount only), so its whole and a part are both awaited and both counted: a payback of the whole and one of the part could pay the same money back twice. marked 94 is killed by pinning the order the code gives (whole first); the owner may want the two marks refused together (`shape:`), which would leave 94 equivalent.
2. S2.9.2 says a deposit "of the amount awaited or less" is offered; `offers` also offers larger ones last (its docstring: an expense report paying several), as S2.9.2's next sentence allows. Pinned as the code states (big deposit last); the requirement's wording may want "first" for the smaller ones.
3. Both tests take about 1.8 s locally (some twenty API saves each), in line with `test_reimbursements.py`'s and `test_reimbursements_sums.py`'s.

## Batch 46

Files: `web/server/tests/test_runtime.py`.

Counts (37): killed 36, standing 0, queued 1, bug 0, still left 0.

Killed: record_run 4 to 19 (S13.4: a task's last run is kept by its name, started, finished and error, read back through `last_runs`; a later run takes its place, its error cleared when it has none; a second task's run is kept beside it), 20 to 27 (a task's end is told to every stream as `task` with its name alone: Settings › Backups and Key storage reload on theirs), 28 to 39 (S12.11.2: the end of any task asks the alerts task to look at once, but for `alerts`, `alert-summaries`, `linked-copies` and `quotes`; each of the four and two others asked in turn). Records through the test server's own store; the stream read through a real subscriber on the server's broker, bound to the test's loop; the alerts task a no-op registered on the server's own `Tasks`, its `requested` flag read; no stand-ins. Each change was tried first on a scratch copy of runtime.py (notes 1), giving the same split. runtime.py is the same at 849031dd and MojoKata main (notes 25).

Queued:
- `moolakata.runtime.x_record_run__mutmut_1`: equivalent: `TaskRun` is seen `server` (no access view), so a session naming no reason reads and writes it exactly as one naming "runtime: record": `scoping._scope` refuses an unscoped session only for tables with a view, and nothing else reads the session's scope.

Proof: `pguerrant/MoolaKata:47459028400` (success): killed 36, survived 1. Every change counted killed shows killed; the 1 survived is the queued one.

Doubts:
1. S12.11.2 says the alerts look at once "after any other background task ends but the linked copies' sweeper"; the code also skips `alert-summaries` and `quotes` (its comment: the Watchlist's quotes raise none). Pinned as the code states (28 to 36); the requirement's wording may want those two named beside the sweeper, or the code may want them to ask.

## Batch 47

Files: none (no test written: batch 46's `test_a_tasks_last_run_is_kept_by_its_name_each_run_replacing_the_one_before` in `web/server/tests/test_runtime.py`, already on the branch, catches every change it counts killed).

Counts (7): killed 6, standing 0, queued 1, bug 0, still left 0.

Killed: last_runs 4 to 9 (S13.4: a task's last run reads back whole, its start, end and error each its own; the test's two runs differ in all three, one with an error and one without). Each change was tried first on a scratch copy of runtime.py (notes 1) against that test: all six failed it; change 1 passed the whole file. runtime.py is the same at 849031dd and MojoKata main (notes 25).

Queued:
- `moolakata.runtime.x_last_runs__mutmut_1`: equivalent: as record_run 1 (batch 46): `TaskRun` is seen `server` (no access view), so a read naming no reason reads it exactly as one naming "runtime: last runs"; `scoping._scope` refuses an unscoped session only for tables with a view.

Proof: `pguerrant/MoolaKata:47463618296` (success): killed 6, survived 1. Every change counted killed shows killed; the 1 survived is the queued one.

Doubts: none.

## Batch 48

Files: `web/server/tests/test_runtime.py`.

Counts (188): killed 181, standing 0, queued 7, bug 0, still left 0.

Killed: register_tasks 2, 3 (S13.4: the registered tasks record each run as their last); 33 to 49, 61 to 73, 84 to 96, 115 to 121, 130 to 132, 144 to 161 (the run, schedule and last-run halves), 181 to 193, 202 to 211, 213 to 215, 221 to 234, 241 to 254, 257 to 270, 272 to 287, 300 to 312, 314 to 320, 325, 327 to 329 (each task resumes from its last recorded run, by its own name, on the schedule its requirement names: hourly prune (S13.4), bitcoin reads (S1.6.2) and link pulls (S11.4), the daily certificate look (S13.3), email every five minutes (S16.2), the copies' sweeper every minute (S11.9.4.2), the alerts every 15 minutes (S12.11.2), the host's events within a quarter of an hour (S15.4.7); backups and prices Daily at Settings' times and zone, the quotes Spaced at Settings' interval; options and the daily summaries an `Every` that comes round again after their last run); 13 to 16, 20 to 31 (S14.6, S16.12: a backup of this server's config and store, then the most recent days kept as *Copies kept* says: 4, neither the default 14 nor the least kept 3); 55, 57 (schema.md §4.4.1: the hourly prune removes a one-time token from the instant it expires, one a second later kept); 194, 197 to 200 (S3.6: option expiry runs as the server for today's date, the real `expire_due` called through: a session naming no reason is refused at the Account select); 124 to 128, 153 to 157, 216 to 219, 235 to 239, 255, 281, 282, 289, 323, 324 (each task's body hands its work this server and, where it takes one, the run's context: prices, quotes, bitcoin, the links' announcement then exchange, the sweeper, the alerts, the daily summaries, the host's events); 170, 174 (S16.2: the mail task's SMTP carries its password opened with the server's secrets key and goes through the server's egress guard); 330 to 334 (S16.2: a queued email asks for the mail task at once). Stand-ins: `maintenance.backup` (a real one takes over 2 s of the database's key derivation; the stand-in records its arguments and makes today's folder, `prune` real), and the work of each task in the hand-off test (`pricing.refresh`, `quotes.refresh`, `sync.sync_all`, `manage.announce_certificate`, `manage.exchange_all`, `copies.sweep`, `alerts.evaluate`, `alerts.daily_summaries`, `runtime.take_host_events`), each recording what it was given: the test is of runtime's wiring, and the network ones are outside calls. `options.expire_due` is wrapped and called through. Each change was tried first on a scratch copy of runtime.py (notes 1, 30: absolute PYTHONPATH, the unchanged copy passing and a broken one failing), giving the same split. runtime.py is the same at 849031dd and MojoKata main 242f5840 (notes 25).

Queued:
- `moolakata.runtime.x_register_tasks__mutmut_6`: equivalent: `settings.get` marks its own statement unscoped ("a setting's value, for the server"), so the backup time's read gives the same in a session naming no reason.
- `moolakata.runtime.x_register_tasks__mutmut_17`: equivalent: as register_tasks 6, for *Copies kept*.
- `moolakata.runtime.x_register_tasks__mutmut_97`: equivalent: as register_tasks 6, for the price refresh's time and zone.
- `moolakata.runtime.x_register_tasks__mutmut_133`: equivalent: as register_tasks 6, for the quotes' interval.
- `moolakata.runtime.x_register_tasks__mutmut_165`: equivalent: as register_tasks 6, and the SMTP password's `Secret` is seen `server` (no access view), so `smtp_settings` reads the same in a session naming no reason.
- `moolakata.runtime.x_register_tasks__mutmut_212`: mark: looking for expired options hourly is a tuning value no requirement names (S3.6 says only "the day after"; notes 14).
- `moolakata.runtime.x_register_tasks__mutmut_326`: mark: looking for due daily summaries every ten minutes is a tuning value no requirement names (S12.11 names only the summary's time; notes 14).

Proof: `pguerrant/MoolaKata:47471357553` (success): killed 181, survived 7. Every change counted killed shows killed; the 7 survived are the queued ones.

Doubts:
1. The schedule test pins the intervals the requirements name (hourly, daily, five minutes, every minute, 15 minutes, a quarter of an hour) as `Every(n)` exactly; for the host's events "within a quarter of an hour" is read as at most 900 s, so 901 is killed. The two no requirement names (options hourly, summaries every ten minutes) are queued `mark:`, their `Every(None)` changes still killed by asking only that they come round again.
2. The backup run's `maintenance.backup` is a stand-in (a real backup took 2.4 s here, over the brief's second); `prune` runs for real. The tasks' work in the hand-off test is stood in at each callee, as the file's mail, certificate and host-events tests already do.
3. register_tasks 2, 3 are killed by calling the registered `Tasks`' private `_record` directly (notes 2): running a task through `tick` would also launch the backups, due at once with no last run.

## Batch 49

Files: `web/server/tests/test_runtime.py`.

Counts (17): killed 15, standing 0, queued 2, bug 0, still left 0.

Killed: restart 7, 9 to 18 (S15.7.2: a restart sends SIGTERM to the server's own process on its listener's loop, no sooner than the time given for the request's answer to go out first; a real event loop, `os.kill` a stand-in since it would stop the test, the wait bounded so a change that sends nothing fails rather than hangs); build 7, 10 (S15.7.2: the unlock hands the locked screen's progress, `server.reencrypting`, to the store it opens; `maintenance.open_store` is wrapped and called through, because a real re-encryption run takes 2.7 s here); _build 13, 14 (S17.7: the stub price source is saved at the unlock only in dev mode with `--stubs`. The `config.dev and` guard is tested directly with a hand-made config with stubs but no dev mode, notes 22: `dev_config` is the only place stubs are set, and it always sets dev). The builds run on a copy of the worker's database at head (about 0.1 to 0.45 s each). Each change was tried first on a scratch copy of runtime.py (notes 1, 30: an absolute PYTHONPATH, the unchanged copy passing and a broken one failing), with the same split. runtime.py is the same at 849031dd and MojoKata main 242f5840 (notes 25).

Queued:
- `moolakata.runtime.x_restart__mutmut_1`: mark: the one second a restart waits for the request's answer to go out is a tuning value no requirement names (S15.7.2 says only "restarts itself at once"; notes 14). Both callers in ui/settings.py use the default.
- `moolakata.runtime.x__build__mutmut_5`: equivalent: unread text: the branch only writes a log line ("no users yet: ..."); what follows runs the same either way.

Proof: `pguerrant/MoolaKata:47476338123` (success): killed 15, survived 2. Every change counted killed shows killed; the 2 that survived are the queued ones.

Doubts:
1. The restart changes that send nothing, or send it wrong (7, 9 to 11), fail only once the test's 10-second bound runs out, so each takes about 10 s to fail; on the unchanged code the test takes 0.05 s.

## Batch 50

Files: `web/server/tests/test_runtime.py`.

Counts (29): killed 26, standing 0, queued 3, bug 0, still left 0.

Killed: check_restored 10, 11 (S15.6.8, S14.10.5: only live receipts with a file are checked: a deleted receipt and one whose file was pruned, neither with a file, aren't reported), 19, 20 (a receipt that opens under the restored receipts key, by its own file id, isn't reported), 38, 39 (nor a secret that opens under the restored secrets key), 58 to 62, 72 to 75 (Settings › Key storage's report carries the restore's time and the receipts it set aside, read back whole), 95, 96, 88, 93, 97 (the check is in Activity as `db.restore-checked`, by no one, for the admins), 89, 94, 98 to 101 (with the counts of receipts and secrets that don't open, the two its text names). Records built through the test server's store (receipts, a receipt file written under the restored key, secrets sealed through the secrets repo); no stand-ins. Each change was tried first on a scratch copy of runtime.py (notes 1, 30: an absolute PYTHONPATH, the unchanged copy passing and a broken one failing), giving the same split. runtime.py is the same at 849031dd and MojoKata main 242f5840 (notes 25).

Queued:
- `moolakata.runtime.x_check_restored__mutmut_102`: remove: the Activity entry's `setAside` count is read by nothing (its text, `ui/activity.py`'s `db.restore-checked`, names only receipts and secrets; Settings › Key storage reads the set-aside names from the report file): the owner may want it named in the text instead.
- `moolakata.runtime.x_check_restored__mutmut_103`: remove: as check_restored 102.
- `moolakata.runtime.x_check_restored__mutmut_104`: remove: as check_restored 102.

Also (not counted: no survivor of this batch is its code, which is in `ui/activity.py`): bug: Activity's text for `db.restore-checked` ("After the restore: {receipts} receipts and {secrets} secrets don't open") names two fields `ui/activity.render` never fills, so rendering the entry raises `KeyError: 'receipts'`: the admins' Activity list fails (a 500) on any page holding it. Test: `test_runtime.py::test_a_restores_check_reads_in_activity_as_how_many_receipts_and_secrets_dont_open` (xfail, strict). Killing 98 to 101 rests on the direct look at the entry's detail, which is what that text is meant to read.

Also: batch 49's restart test's bound is 2 s, not 10 (the coordinator's word on batch 49's doubt): a change that sends nothing now fails in 2 s; the unchanged run still takes 0.05 s.

Proof: `pguerrant/MoolaKata:47479924703` (success): killed 26, survived 3. Every change counted killed shows killed; the 3 survived are the queued ones.

Doubts:
1. The Activity bug sits in `ui/activity.py` (another lane's module), but its test is in `test_runtime.py`, beside the check that writes the entry; the fix (render filling `receipts` and `secrets` from the detail) may want it moved with it. The xfail expects "0 receipts and 0 secrets", the template's own wording; "1 receipts" would read badly, which the fix may also want to settle.
2. 102 to 104 are queued `remove:` rather than killed by pinning the whole detail: no reader of the set-aside count exists; if the owner wants the text to name it, they become killable once it does.

Filed: the Activity bug is MojoKata/MoolaKata#832, cited in its test's xfail reason.

## Batch 51

Files: `web/server/tests/test_runtime.py` (also, first and in its own commit: batch 50's bug filed as #832, cited in its test's xfail reason).

Counts (23): killed 3, standing 0, queued 20, bug 0, still left 0.

Killed: record_reencryption 9, 14, 18 (S15.7.4, S10.8: the re-encryption an unlock ran is recorded in Activity for the admins, by no one; the test reads it back through an admin's own scoped session, so the access view decides: `forAdmins` None, left out (its default False) or False hides it). The re-encryption's report file is written by hand in the data directory (its run is reencrypt.py's, tested there). Each change was tried first on a scratch copy of runtime.py (notes 1, 30: an absolute PYTHONPATH, the unchanged copy passing and a broken one failing), giving the same split. runtime.py is the same at 849031dd and current MojoKata main (notes 25).

Queued:
- `moolakata.runtime.x_record_reencryption__mutmut_4`: equivalent: as record_run 1 (batch 46): the session only adds an Activity row; `scoping._scope` looks only at selects, the write checks run only for a user's session (and Activity is kept by the server), so a session naming no reason writes the same.
- `moolakata.runtime.x_record_reencryption__mutmut_10`: remove: the `keys.reencrypted` entry's detail (why, receipts and secrets set aside, copies) is read by nothing: its text (`ui/activity.py`) names none of it, the API hands out only the text, and Settings › Key storage reads the last re-encryption from its report file (S16). As check_restored 102 (batch 50): the owner may want the text to name some of it instead (S15.7.4 says what a rotation's entry holds, not a re-encryption's).
- `moolakata.runtime.x_record_reencryption__mutmut_15`: remove: as record_reencryption 10 (the detail left out).
- `moolakata.runtime.x_record_reencryption__mutmut_19`: remove: as record_reencryption 10 (the `why` key).
- `moolakata.runtime.x_record_reencryption__mutmut_20`: remove: as record_reencryption 10.
- `moolakata.runtime.x_record_reencryption__mutmut_21`: remove: as record_reencryption 10 (the `why` value).
- `moolakata.runtime.x_record_reencryption__mutmut_22`: remove: as record_reencryption 10.
- `moolakata.runtime.x_record_reencryption__mutmut_23`: remove: as record_reencryption 10.
- `moolakata.runtime.x_record_reencryption__mutmut_24`: remove: as record_reencryption 10 (the `receiptsSetAside` count).
- `moolakata.runtime.x_record_reencryption__mutmut_25`: remove: as record_reencryption 10.
- `moolakata.runtime.x_record_reencryption__mutmut_26`: remove: as record_reencryption 10.
- `moolakata.runtime.x_record_reencryption__mutmut_27`: remove: as record_reencryption 10 (the `secretsSetAside` count).
- `moolakata.runtime.x_record_reencryption__mutmut_28`: remove: as record_reencryption 10.
- `moolakata.runtime.x_record_reencryption__mutmut_29`: remove: as record_reencryption 10.
- `moolakata.runtime.x_record_reencryption__mutmut_30`: remove: as record_reencryption 10 (the `copies` outcomes).
- `moolakata.runtime.x_record_reencryption__mutmut_31`: remove: as record_reencryption 10.
- `moolakata.runtime.x_record_reencryption__mutmut_32`: remove: as record_reencryption 10.
- `moolakata.runtime.x_record_reencryption__mutmut_33`: remove: as record_reencryption 10.
- `moolakata.runtime.x_record_reencryption__mutmut_34`: remove: as record_reencryption 10.
- `moolakata.runtime.x_record_reencryption__mutmut_35`: remove: as record_reencryption 10.

Proof: `pguerrant/MoolaKata:47482236290` (success): killed 3, survived 20. Every change counted killed shows killed; the 20 survived are the queued ones.

Doubts:
1. The 19 detail changes are queued `remove:` as batch 50's set-aside count was, rather than killed by pinning a detail nobody reads. The host's `moolakata keys reencrypt` (keys/cli.py) queues a `keys.reencrypted` entry with the same detail, so whatever the owner decides (remove it, or have the text name what was set aside) applies to both.

## Batch 52

Files: `web/server/tests/test_runtime.py`.

Counts (37): killed 31, standing 0, queued 1, bug 5, still left 0.

Killed: take_host_events 10, 16, 28, 29 (S15.4.7, S15.7.4: a host command's entry is `via` "host", which Activity's list shows as "On the host"), 11, 17, 30 (for the admins: read back through an admin's own scoped session, so the access view decides), 12, 18, 31 to 34 (its text names what it did, from the queued detail: "A backup was made on the host (moolakata-20261204.db)"), 41 to 44 (the kinds taken are returned, which the host-events task reads to rerun the alerts on a phrase checked on the host); 21, 23, 26, 27 (a queued line naming no kind is still recorded, as the host's, of kind `host`); unlock 2, 14, 15, 20, 24, 25 and _complete 3 (S15.7.2: with a re-encryption pending, the run's seed is the one asked for, the locked screen's progress is set and an earlier failure's words cleared (`error` null in the lock state, not ""), the server holds the run in `background` while it lasts and lets it go once done, and an unlock that waits, the default, returns only once it has ended); unlock 1, 28, _open 8 (S17.7: the seed asked for reaches the serve, and an unlock not asking seeds nothing). Events queued through the real `maintenance.queue_host_event`, entries read and rendered through `ui/activity.render`. Stand-ins: `runtime.build` and `runtime._serve` in the unlock tests (each tested on its own; a real unlock opens the database under its key derivation and starts every task and the receipt reader), as the file's re-encryption-failure and relock tests already do; `reencrypt.pending` and `check_phrase` as in the existing failure test. Each change was tried first on a scratch copy of runtime.py (notes 1, 30: an absolute PYTHONPATH, the unchanged copy passing and a broken one failing), giving the same split. runtime.py is the same at 849031dd and MojoKata main 45edfe7c (notes 25).

Also (not counted, notes 3): take_host_events 21, 23, 26, 27, killed by a hand-written queue line, are a shape no writer makes: shape: `maintenance.queue_host_event`, the queue's one writer, always names a kind, so the default `host` serves only a hand-edited file. And unlock 1, killed by a direct call, is a default that matters to no caller today: the unlock page and the welcome leave it, but `seed` is read only in dev mode (`_serve`), where the start unlocks first with `seed` given and those routes then find the store open.

Queued:
- `moolakata.runtime.x_take_host_events__mutmut_5`: equivalent: as record_reencryption 4 (batch 51): the session only adds Activity rows; `scoping._scope` looks only at selects, the write checks run only for a user's session, so a session naming no reason writes the same.

Bug:
- `moolakata.runtime.x_take_host_events__mutmut_35`: bug: a host command's Activity entry is dated when the server took it (the unlock, or the quarter-hourly take), not when the host ran it: S15.7.4 has Activity record when a rotation (and every `keys verify`) happened, a command run while the server was down "recorded at the next unlock". The host's own time is kept only as the detail's `at`, which nothing reads, so these five changes to it survive. Test: `test_runtime.py::test_a_host_commands_entry_is_dated_when_the_host_ran_it` (xfail, strict).
- `moolakata.runtime.x_take_host_events__mutmut_36`: bug: as take_host_events 35 (the `at` key renamed).
- `moolakata.runtime.x_take_host_events__mutmut_37`: bug: as take_host_events 35 (the time left out).
- `moolakata.runtime.x_take_host_events__mutmut_38`: bug: as take_host_events 35.
- `moolakata.runtime.x_take_host_events__mutmut_39`: bug: as take_host_events 35.

Proof: `pguerrant/MoolaKata:47484942041` (success): killed 31, survived 6. Every change counted killed shows killed; the 6 survived are the queued one and the five bug ones.

Doubts:
1. The bug (take_host_events 35 to 39) reads S15.7.4's "when" as the time the host ran the command, which Activity's time column should show; today a command run while the server was down shows the next unlock's time, and one run beside it up to a quarter of an hour late. The fix would date the entry from the queued `at` (and could then drop it from the detail).
2. unlock 15 is killed on the lock state's `error` being null after a fresh re-encryption starts, not "": the locked screen itself reads it only as true or false, so the screen alone shows no difference.

## Batch 53

Files: `web/server/tests/test_runtime.py`.

Counts (15): killed 15, standing 0, queued 0, bug 0, still left 0.

Killed: _serve 13, 14, 6, 11, 15, 7, 12, 16, 17 (S15.6.5: every unlock is a check of the recovery phrase, in Activity as `key.unlocked`, by no one, for the admins, its text naming the key it opened by fingerprint, which Settings › Key Storage reads as a confirmation; read back through an admin's own scoped session and rendered through `ui/activity.render`); 20 to 25 (S17.7: in dev mode the serving hands its server and the `--seed` asked for, True or False, to dev mode's start-up, off the event loop; without dev mode none). The real `_serve` runs on the test server, its tasks and receipt reader started and stopped (no receipt waiting, so no worker process starts). Stand-in: `devmode.after_start`, recording what it was given (seeding the sample household is its own work, and slow). Each change was tried first on a scratch copy of runtime.py (notes 1, 30: an absolute PYTHONPATH, the unchanged copy passing and a broken one failing), giving the same split. runtime.py is the same at 849031dd and MojoKata main 45edfe7c (notes 25).

Proof: `pguerrant/MoolaKata:48238096051` (success): killed 15. Every change counted killed shows killed.

Doubts: none.

## Batch 54

Files: `web/server/tests/test_runtime.py`.

Counts (27): killed 20, standing 0, queued 7, bug 0, still left 0.

Killed: start 3, 4, 26 to 31, 1 (S17.7: a dev server unlocks at start with the phrase kept beside its data, the seed asked for passed on, and none asked seeds nothing); 15 (S9.8.4.2: the reader's workers are kept out of the data directory); 19 (the server knows the listener's loop, which the certificate's load and a restart are handed to); 22, 23, 79, 81 (the listener serves this server's app and host app with its config); 24 (every stream's news, published from any thread, reaches it); 5 (the server holds its data directory while it runs: a restore's lock is refused); 7, 10, 11 (a second start on a held directory refuses in the words main.py prints after "refusing to start: "). The real `start` runs as main.py runs it, on `keyed_config` with the dev phrase file written by `devmode.remember_phrase`. Stand-ins: `listener.run` (the outside boundary, recording what it was handed and looking at the server from inside it), `sandbox.not_dumpable` (never this test process's, as the file's other start tests), and `build` and `_serve` through the file's `_stand_in_the_open` (each tested on its own, batches 49 and 53). Each change was tried first on a scratch copy of runtime.py (notes 1, 30: an absolute PYTHONPATH, the unchanged copy passing and a broken one failing), giving the same split. runtime.py is the same at 849031dd and MojoKata main 45edfe7c (notes 25).

Also (not counted, notes 3): start 1, killed by a direct call, is a default no caller leaves: remove: `main.serve`, the one caller, always passes `seed` (its own default False).

Queued:
- `moolakata.runtime.x_start__mutmut_18`: equivalent: `unlock` makes the server's lock itself when there is none, before its first await, so every unlock shares one either way; nothing else reads `server.unlocking`. (`remove:` one of the two, start's or unlock's, if the owner likes.)
- `moolakata.runtime.x_start__mutmut_32`: equivalent: `server.ready` is read only as a truth value (app.py's health and state, ui/unlock.py), so None reads as False.
- `moolakata.runtime.x_start__mutmut_36`: equivalent: unread text: the scheme is used only in the "listening on" log line (notes 4).
- `moolakata.runtime.x_start__mutmut_38`: equivalent: unread text, as start 36.
- `moolakata.runtime.x_start__mutmut_39`: equivalent: unread text, as start 36.
- `moolakata.runtime.x_start__mutmut_41`: equivalent: unread text, as start 36.
- `moolakata.runtime.x_start__mutmut_42`: equivalent: unread text, as start 36.

Proof: `pguerrant/MoolaKata:48242014335` (success): killed 20, survived 7. Every change counted killed shows killed; the 7 survived are the queued ones.

Doubts:
1. start 36 to 42 are queued as log text (notes 4), though the "listening on" line is what an admin reads to find the server's address, and in `tls` mode they would print `http://`. No requirement names the line; if the owner reads it as one, they are killable by asserting the line in `tls` mode.
