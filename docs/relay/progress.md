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
