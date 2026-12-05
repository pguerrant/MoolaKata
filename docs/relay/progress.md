# Relay progress: settling mutation survivors, lane 17

Batches 55 to 70 of area core (docs/relay/batch-N.txt; the area's batches are numbered across lanes 14 to 17): `moolakata/said.py`, `moolakata/sandbox.py`, `moolakata/settings.py`, `moolakata/sharing.py`, `moolakata/static.py`, `moolakata/tags.py`, `moolakata/tasks.py`, `moolakata/timezones.py`, `moolakata/tokens.py`, `moolakata/user_zones.py`, `moolakata/valuation.py`, `moolakata/washes.py`; whole functions of about 40 survivors, a function with more a batch of its own, 526 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed), leaving out the stale core's `contract.py`. Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on pguerrant/MoolaKata.

## Batch 55

Files: `web/server/tests/test_said.py` (2 tests), `web/server/tests/test_sandbox.py` (new: no
test file of sandbox's own existed; `test_reading.py`, where its process tests live, is
another area's).

Counts (36): killed 31, standing 0, queued 5, bug 0, still left 0.

Killed: `Said.plain` 16, 18, 39 (a half rounds away from zero to the dollar; a plus before
every amount above zero, $1 and $0.01 included, none before zero); `_libc` all 9 (the library
the system names for "c", `libc.so.6` where it names none; a refused prctl raises EINVAL);
`_filter` all 15 (every refused and every signal call judged on both machines, with the
process's id equal to a refused call's number, and another architecture's plain read; the
judge refuses a load or return carrying jump offsets); `landlock_abi` 4, 17, 20, 21 (the
kernel's answer -1, 0, 1, 4 gives 0, 0, 1, 4; off Linux 0).

Stubs at an outside boundary: `ctypes.CDLL` and `ctypes.util.find_library` (the C library
loader) in the `_libc` and `landlock_abi` tests; `sandbox.sys` (the platform) in the off-Linux
test.

Queued:
- `moolakata.said.xǁSaidǁplain__mutmut_5`: equivalent: `m[0]` is `{{` or `}}`, whose two characters are the same.
- `moolakata.said.xǁSaidǁplain__mutmut_11`: equivalent: differs only for the tool's placeholder "XXXX" as a format, which holds neither "0" nor "+" (notes 13b).
- `moolakata.said.xǁSaidǁplain__mutmut_20`: equivalent: `Decimal(2)` has the same exponent as `Decimal(1)`, so `quantize` gives the same value.
- `moolakata.sandbox.x_landlock_abi__mutmut_7`: equivalent: `None` passed as a C vararg is a null pointer, the same zero word as `c_size_t(0)` to the kernel.
- `moolakata.sandbox.x_landlock_abi__mutmut_19`: equivalent: `v >= 0` returns `int(0)` for 0, the same 0 as the else branch.

Proof: `pguerrant/MoolaKata:47342399050`, killed 31, survived 5 (the five queued above); every
killed one as counted. Its said.py job (6 changes) ran about an hour: said is reached by many
tests.

Doubts:
- The ten `_filter` changes that put jump offsets on a load or a return (34, 35, 46, 47, 57,
  58, 78, 79, 144, 145) are killed by the test's judge refusing such an instruction as
  malformed. The kernel's checker ignores those fields, so no call is judged differently; if
  you'd rather count them `equivalent:`, drop the judge's `(jt, jf) == (0, 0)` assertion.
- `test_sandbox.py`'s `judged` repeats `test_reading.py`'s `_judged` (stricter); left apart so
  this lane doesn't touch another area's file. One could replace the other later.
- `_prctl`'s errno (pinned: EINVAL for a refused option) is dropped by every caller, which
  catch OSError and return False; no removal proposed, as it is the error's reason.
- The file is `test_sandbox.py` (the brief's `test_<module>.py`), sandbox having none.

Ruling (coordinator): the ten `_filter` changes that set jump offsets on a load or a return
(34, 35, 46, 47, 57, 58, 78, 79, 144, 145) are `equivalent:`, the kernel ignoring those fields,
so no output can differ. The judge's `(jt, jf) == (0, 0)` assertion is dropped from
`test_sandbox.py`. Counts (36) as ruled: killed 21, standing 0, queued 15, bug 0, still left 0.
Queued besides the five above:
- `moolakata.sandbox.x__filter__mutmut_34`, `_35`, `_46`, `_47`, `_57`, `_58`, `_78`, `_79`, `_144`, `_145`: equivalent: a jump offset on a load or a return instruction, which the kernel ignores.

## Batch 56

Files: `web/server/tests/test_settings.py` (3 tests and a `refusal` helper).

Counts (36): killed 36, standing 0, queued 0, bug 0, still left 0.

Killed: `_int` 6, 11 to 15 (a whole number takes both ends of its range; past either end it is
refused "between lo and hi" with "lo or more." or "hi or less."); `_minutes` 1 to 30 (a timing
takes both ends and its steps, refuses a bool, float, text or None as "a duration in whole
minutes", and names the end or step it missed as durations, S16.6's 15 minutes to a day in
steps of 15 minutes; with no step, any whole minute).

Why they survived: every setting's check is built when `settings` is imported, before a
mutant is chosen, so tests through `coerce` run checks made from the unchanged factories (only
`_optional_int`, which builds its `_int` per call, reached `_int` at all). The new tests build
their own checks by calling `_int` and `_minutes` directly (notes item 2).

Proof: `pguerrant/MoolaKata:47358900526`, killed 36; every one as counted.

Doubts:
- The same import-time building hides the other factories' checks (`_text`, `_optional_int`'s
  callers aside) from mutants run through `coerce`; later settings batches may want the same
  direct-call approach.

## Batch 57

Before it: merged MojoKata main (eaa698f9, with #802) into the branch (notes item 17), merge
commit 1f03d541.

Files: `web/server/tests/test_settings.py` (7 tests, 9 cases).

Counts (36): killed 30, standing 0, queued 6, bug 0, still left 0.

Killed: `_text` 1, 9 to 12 (a text is kept trimmed up to its length, a blank refused "cannot
be empty"); `_optional_text` 1 to 4 (blank or None is none, else a text); `_optional_int` 1 to
8 (None or a whole number in its range, each end named); `_choice` 1 to 7 (each option taken,
anything else refused naming them all); `_url` 2, 17 (an address left blank is none; only
trailing slashes go, `https://money.example.lan/TAX//` keeps its `TAX`); `avatar` 32 to 34, 56
(initials of one to three letters; a colour's hex digits in either case). As in batch 56, the
factories (`_text`, `_optional_text`, `_optional_int`, `_choice`) are called directly, their
checks being built at import; `_url` and `avatar` are reached through `coerce`.

Queued:
- `moolakata.settings.x__domains__mutmut_13`: equivalent: the domain is lowercased before the strip, so no `X` is left for `lstrip("XX@XX")` to take.
- `moolakata.settings.x__ranges__mutmut_15`: equivalent: `ipaddress` reads `strict` only as `if strict:`, where None and False are the same.
- `moolakata.settings.x_avatar__mutmut_21`: equivalent: missing initials as None become "" on the next line (not a str), the same as the default "".
- `moolakata.settings.x_avatar__mutmut_23`: equivalent: `v.get("initials")` gives None, which the next line makes "", as 21.
- `moolakata.settings.x_avatar__mutmut_26`: equivalent: missing initials as "XXXX" are refused "one to three letters", as "" is (notes 13b: the placeholder).
- `moolakata.settings.x_avatar__mutmut_30`: equivalent: initials that aren't text become "XXXX" in place of "", both refused "one to three letters" (notes 13b).

Proof: `pguerrant/MoolaKata:47375657273`, killed 30, survived 6 (the six queued above); every
killed one as counted.

Doubts:
- A blank text setting's words at its field read "Must be cannot be empty." (`Invalid("cannot be
  empty")` through `Must be …`); an older test in the file already pins them, and the new one
  pins them too, to kill 10 to 12. The UI refuses a blank itself ("Required."), so a person
  rarely sees it; worth a wording fix (and its tests) in the area PR?
- `_text`'s `allow_empty` is never passed by any caller: a `remove:` candidate for the area PR
  (no survivor of this batch needs it queued, 1 and 9 being killed through the default).
- The batch's test commit (3eb0bc1c) went in with its subject line only: the `H1.29 (#644), lane
  17 batch 57` and `Co-Authored-By` lines were left off by mistake. Not amended (the brief
  forbids it); the squash's message is written at the PR.

## Batch 58

Files: `web/server/tests/test_settings.py` (5 tests, a `make_user` import and `dt`),
`web/server/src/moolakata/settings.py` (a `# pragma: no mutate start`/`end` around `_d`, its
reason above it; nothing else).

Counts (40): killed 18, standing 12, queued 10, bug 0, still left 0.

Killed: `row_of` 5, `saved` 8, 9 (a setting reads its own live row; another key's saved row, or
its own deleted one, is none of it); `section` 7, 10, 11, 13 to 17, 19, 22, 24 (a section is
every key of it, the saved ones as saved and a deleted one at its default, read for a member's
request too: with no reason the read is woven with the member's access and finds no Setting);
`put` 22, 26, 32 (who saved it, on a new row and a changed one, notes 13a); `time_of` 11
(`06:45` is 6:45). Tests build rows with `settings.put` in the `unscoped` fixture's session;
no stubs.

Standing (import-time: `_d` runs only while the module is imported; what it built is tested by
`test_every_setting_is_held_by_its_key_in_its_section_with_a_default_its_check_keeps`, and `_d`
is marked):
- `moolakata.settings.x__d__mutmut_1` to `_12`: standing: import-time.

Queued:
- `moolakata.settings.x_get__mutmut_14`, `_15`: equivalent: unread text, an `unscoped=` reason (notes 4).
- `moolakata.settings.x_section__mutmut_20`, `_21`: equivalent: unread text, an `unscoped=` reason (notes 4).
- `moolakata.settings.x_saved__mutmut_13`, `_14`: equivalent: unread text, an `unscoped=` reason (notes 4).
- `moolakata.settings.x_section__mutmut_12`: equivalent: the result is built from the section's keys alone, so other sections' rows read as well change nothing.
- `moolakata.settings.x_put__mutmut_13`, `_15`, `_16`: equivalent: the stored text is only ever read through `json.loads` (and the UI's save compares parsed values), so its key order can't show; `None`, absent and `False` are the same `sort_keys`.

Proof: `pguerrant/MoolaKata:47387606551` (run succeeded): killed 18, survived 8 (the eight
queued `section` 12, 20, 21, `saved` 13, 14, `put` 13, 15, 16), not run 2 (`get` 14, 15, queued
above), missing 12 (the `_d` changes, no longer made under the mark); every killed one as
counted. The helper exits 1 for the uncaught ones.

Doubts:
- `get` 14 and 15 came back "not run" (no test mapped to the reason's line, though `get` is
  reached everywhere); they are queued as unread text either way.
- The `_d` mark is a `start`/`end` pair (the change on the signature's `internal` default is on
  its own line); checked with mutmut's own `get_ignored_lines`: lines 236 to 241.
- The `put` `sort_keys` changes: the UI's save (`ui/settings.py`) writes `sort_keys=True` too;
  if stored text should be canonical, that's a rule for the area PR to name, else the argument
  could go (`remove:`).

## Batch 59

Files: `web/server/tests/test_sharing_records.py` (new, 6 tests: `test_sharing.py` is lane 22's,
notes item 15).

Counts (40): killed 33, standing 0, queued 7, bug 0, still left 0.

Killed: `share_entity` 6, 13 to 15 and `item` 22, 29 to 31, 41, 48 to 50 (an unknown kind, a
missing item and a deleted one are each 404 `not-found` "Not found", the words a user sees);
`new_share` 1, 7, 8, 14, 15 (a seed's share names its maker, notes 13a, and carries receipts
only when asked); `grants` 8 (a grant taken away is gone from the item's grants);
`portfolio_accounts` 3, 7 to 9 (a portfolio's accounts are its live members, not one taken out,
one deleted or another portfolio's, by name in both `reverse_unordered_selects` orders);
`drop_annotations` 4, 6, 11, 12 (taking John's share away deletes his live tags on the account
at that moment as his, keeps Jane's tag, and leaves his tag removed earlier with its own time
and remover; the clock fixed through `clock._fixed`); `remove_link_shares` 7, 9, 14, 17 to 20
(a link's users' shares are deleted by whoever ended it and counted, 2; a local user's share
stays; a link with no users takes 0). Records built through the API and real rows (`Link`,
linked `User`, `mark_deleted`); no stubs.

Queued:
- `moolakata.sharing.x_portfolio_accounts__mutmut_11`: equivalent: SQLAlchemy infers the join's ON from PortfolioAccounts' one foreign key to Account, the same `accountId = Account.id` (compiled and compared).
- `moolakata.sharing.x_portfolio_accounts__mutmut_13`: equivalent: as 11, the ON left out is inferred the same.
- `moolakata.sharing.x_drop_annotations__mutmut_2`: equivalent: SQLAlchemy 2.1 skips the strategy check for `synchronize_session=None` and runs no synchronization, as for False.
- `moolakata.sharing.x_link_live__mutmut_10`: remove: a link is deleted only by `link-again` (links/lifecycle.py), which ends it first, so a deleted link is never active or paused; the `deletedAt` filter restates the state check.
- `moolakata.sharing.x_link_live__mutmut_4`: equivalent: unread text, an `unscoped=` reason (notes 4).
- `moolakata.sharing.x_link_live__mutmut_13`: equivalent: unread text, an `unscoped=` reason (notes 4).
- `moolakata.sharing.x_link_live__mutmut_14`: equivalent: unread text, an `unscoped=` reason (notes 4).

For the area PR (notes 3; killed above, not counted again):
- remove: `remove_link_shares`'s count is never read (its one caller, `links/manage.py`
  `end_users`, drops it), and its `by` is never passed (an ended link's shares are deleted by
  no one); both are pinned by the direct test.

Proof: `pguerrant/MoolaKata:47402299874` (run succeeded): killed 33, survived 7 (the seven
queued above); every killed one as counted.

Doubts:
- `link_live` 10 is queued `remove:` rather than killed with a hand-made deleted-but-active
  `Link` row, a shape the lifecycle can't make; if you'd rather pin "a deleted link is not
  live" as a rule, a direct row test kills it.
- `new_share`'s test calls it without a session (it only builds the entity); the
  `include_receipts` default of False is the rule pinned (a seed shares no receipts unless
  told).

Ruling (coordinator, notes item 22): a second guard is kept and tested directly, so
`link_live` 10 is killed by
`test_a_deleted_link_is_not_live_though_its_state_says_active` in
`test_sharing_records.py` (a hand-made deleted `Link` still `active` is not live; an active
one is), no longer queued `remove:`. Counts (40) as ruled: killed 34, standing 0, queued 6,
bug 0, still left 0. Proved with batch 60's proof (its name added to `batch-60.names` for that
run).

## Batch 60

Files: `web/server/tests/test_static.py` (2 tests, a `page_csp` import);
`docs/relay/batch-60.names` (batch 59's `moolakata.sharing.x_link_live__mutmut_10` added for
this proof, per the ruling above).

Counts (15): killed 9, standing 0, queued 6, bug 0, still left 0.

Killed: `page_csp` 1 to 3 (the page's policy is S17.3.3's strict one, pinned whole with its
nonce); `Static.page` 25 to 30 (the dev server's page says `mk-dev` "1", any other ""; a
hand-written template in `tmp_path`). No stubs.

Queued:
- `moolakata.static.xǁStaticǁpage__mutmut_2`: mark: the nonce's size (18 bytes) is a value no requirement names (notes 14); None gives 32 bytes, as unguessable.
- `moolakata.static.xǁStaticǁpage__mutmut_3`: mark: the nonce's size, 19 bytes in place of 18 (notes 14).
- `moolakata.static.xǁStaticǁpage__mutmut_42`: equivalent: header names are case-insensitive and Starlette lowercases them as it builds the response (`init_headers`), so the same `cache-control` is sent.
- `moolakata.static.xǁStaticǁpage__mutmut_43`: equivalent: as 42, `CACHE-CONTROL` sent as `cache-control`.
- `moolakata.static.xǁStaticǁpage__mutmut_47`: equivalent: as 42, for `content-security-policy`.
- `moolakata.static.xǁStaticǁpage__mutmut_48`: equivalent: as 42, `CONTENT-SECURITY-POLICY`.

Proof: `pguerrant/MoolaKata:47408390645` (run succeeded): killed 10 (the nine above and batch
59's `link_live` 10, as its ruling counts it), survived 6 (the six queued above); every killed
one as counted.

Doubts:
- The nonce's size: S17.3.3 names a nonce but no size. If the owner wants a floor (CSP's
  advice is at least 128 bits; 18 bytes is 144), that is a rule to name, and a test of the
  nonce's length would then kill 2 and 3 rather than mark them.
- The header-name case changes (42, 43, 47, 48) are `equivalent:` by Starlette's lowercasing,
  not by a mark: no test can see them through a response.

## Batch 61

Files: `web/server/tests/test_static.py` (2 new tests; `test_an_old_version_is_not_found`
replaced by a whole-answer test of the same request).

Counts (48): killed 42, standing 0, queued 6, bug 0, still left 0.

Killed: `Static.file` 4, 5, 9, 13 to 16, 19 (a file of another version is 404 `old-version`
"The app was upgraded; reload the page.", sent `no-store`, compared without case as RFC 9111
§5.2 says); 31, 32 (an empty or `.` part is not found even where it leads to a served file);
35, 36, 41 to 45, 54, 55, 60 to 64, 76, 77, 82 to 86, 95, 102 to 104, 110, 117 to 119 (every
other refusal is the same 404 `not-found` "Not found" with no headers: outside the served
folders, vendor's own files, the kit's tests and pages, missing, of no served type); 51, 52
(an unpacked vendor file, three parts, is served); 120 (the dev server reads a file afresh on
each request). A hand-made `ui` folder in `tmp_path` and the `bare_client`; no stubs.

Queued:
- `moolakata.static.xǁStaticǁfile__mutmut_17`: equivalent: header names are case-insensitive and Starlette lowercases them as it builds the response, so the same `cache-control` is sent (as batch 60's 42).
- `moolakata.static.xǁStaticǁfile__mutmut_18`: equivalent: as 17, `CACHE-CONTROL`.
- `moolakata.static.xǁStaticǁfile__mutmut_20`: equivalent: cache directives compare without case (RFC 9111 §5.2), so `NO-STORE` is `no-store` to every cache (notes 18: not killed by a test stricter than the real judge).
- `moolakata.static.xǁStaticǁfile__mutmut_71`: equivalent: a two-part `kit/tests` or `kit/pages` is a folder or a file with no suffix, refused later as not found with the same problem, so `>= 2` answers the same.
- `moolakata.static.xǁStaticǁfile__mutmut_140`: equivalent: as 17, for the served file's `cache-control`.
- `moolakata.static.xǁStaticǁfile__mutmut_141`: equivalent: as 17, `CACHE-CONTROL`.

Proof: `pguerrant/MoolaKata:47416644966` (run succeeded): killed 42, survived 6 (the six queued
above); every killed one as counted.

Doubts:
- The static files' problem words ("Not found", "The app was upgraded; reload the page.") are
  pinned as a refusal's text, as batch 59's were, though no screen reads them (the module
  loader and the help pane throw their own error); only a person opening the address sees
  them. If you rule them unread text (notes 4), the text-only changes (13 to 15, 43 to 45,
  62 to 64, 84 to 86, 102 to 104, 117 to 119) become `equivalent:` and the `None` ones stay
  killed (S13.8.3: every problem has a `detail`).
- The `no-store` on the old-version answer is no requirement's word (S17.3.5 names `no-store`
  only for `index.html`); it is pinned as the code's stated rule (the address names a version
  the server may serve again). If it is a choice, it could be named in S17.3.5.

## Batch 62

Files: `web/server/tests/test_static.py` (1 new test; `test_an_installation_without_the_demo_says_so`
now asserts the problem's code and errors too, a `DEMO_CSP` import),
`web/server/tests/test_tags_records.py` (new, 6 tests and a `world` fixture: no `test_tags.py`
existed, and `test_tag_uses.py` is S12.18.12's, `ui/tags.py`'s, notes item 15).

Counts (35): killed 23, standing 0, queued 12, bug 0, still left 0.

Killed: `Static.demo_page` 3, 9, 10 (no demo is 404 `not-found` "The demo is not part of this
installation.", the words a person opening `/demo` sees: batch 61's ruling); 15, 18, 20 (the
demo is sent as `text/html; charset=utf-8` whatever its file is named: a suffixless `demo` file
in `tmp_path`); 22, 25 (`no-cache`); `clean` 8 (a 40-character tag is kept); `named` 5, 7 (by
name only the owner's live tag); `owned` 1 to 3, 10, 11 (another's or a deleted tag is refused
"Tags of your own." at `tagIds` unless told); `of` 11, 13 (an item's tags are the owner's on
that item); `set_on` 9 (another's tags on the item stay his), 40, 42 (what one change takes
off is deleted at the instant what it puts on is made, by its owner); `add_on` 6, 7 (a tag is
already on only when that tag is on that item). Records: Jane's account and two transactions
through the API, tags and links through `tags` in an unscoped session (the owner filters
restating the scoping, tested unscoped). Stub at an outside boundary: `clock.now` (the time
source) made to move on at every reading in the `set_on` test.

Queued:
- `moolakata.static.xǁStaticǁdemo_page__mutmut_21`: equivalent: a media type and its charset compare without case (RFC 9110 §8.3.1, §8.3.2), so `TEXT/HTML; CHARSET=UTF-8` is the same type to every browser (notes 18).
- `moolakata.static.xǁStaticǁdemo_page__mutmut_23`: equivalent: header names are case-insensitive and Starlette lowercases them as it builds the response, so the same `cache-control` is sent (as batch 60's 42).
- `moolakata.static.xǁStaticǁdemo_page__mutmut_24`: equivalent: as 23, `CACHE-CONTROL`.
- `moolakata.static.xǁStaticǁdemo_page__mutmut_26`: equivalent: cache directives compare without case (RFC 9111 §5.2), so `NO-CACHE` is `no-cache` to every cache (as batch 61's 20).
- `moolakata.static.xǁStaticǁdemo_page__mutmut_28`: equivalent: as 23, for `content-security-policy`.
- `moolakata.static.xǁStaticǁdemo_page__mutmut_29`: equivalent: as 23, `CONTENT-SECURITY-POLICY`.
- `moolakata.tags.x_owned__mutmut_9`: equivalent: without the ids filter every live tag of the owner is read, but the answer is built from the ids asked alone, so the same tags or the same refusal come back.
- `moolakata.tags.x_of__mutmut_16`: equivalent: SQLAlchemy infers the join's ON from each link table's one foreign key to Tag, the same `Tag.id = <link>.tagId` (compiled and compared for all three kinds).
- `moolakata.tags.x_of__mutmut_18`: equivalent: as 16.
- `moolakata.tags.x_set_on__mutmut_11`: equivalent: as `of` 16.
- `moolakata.tags.x_set_on__mutmut_13`: equivalent: as `of` 16.
- `moolakata.tags.x_set_on__mutmut_15`: equivalent: `select(entity, None)` selects a NULL in place of the Tag, whose join still filters by owner; the loop drops that second column (`for row, _`).

For the area PR (notes 3; killed above, not counted again):
- remove: `demo_page`'s `media_type` is what Starlette guesses from the installed demo's name
  (`MoolaKata-mock.html`: `text/html`, charset added), so 15 and 18 can't differ through the
  one caller; the direct test pins it for a file of any name. Kept as the stated rule unless
  you'd rather drop the argument.

Proof: `pguerrant/MoolaKata:47422782542` (run succeeded): killed 23, survived 10, not run 2
(`of` 16, 18, queued above: no test mapped to the join's line in the run's map); every killed
one as counted.

Doubts:
- `set_on` 40 and 42 are killed by "one change, one instant" (the dropped link's `deletedAt`
  equals the new link's `createdAt`), the code taking `now` once for both; with a real clock
  the two readings differ by microseconds only. If that is no rule, they are `equivalent:`.
- The demo's `no-cache` is no requirement's word (S13.7.7 names only its CSP); pinned as the
  code's stated rule (the mockup changes with a release under one address), as batch 61's
  `no-store`.

## Batch 63

Files: `web/server/tests/test_tags_records.py` (1 new test),
`web/server/tests/test_tasks_schedules_and_limits.py` (new, 6 tests and a `tokyo` fixture: the
tasks' tests are in `test_core.py`, which no lane adds to, notes item 15).

Counts (34): killed 23 (one of them local, below), standing 0, queued 11, bug 0, still left 0.

Killed: `dropped_with` all 13 (a tag deleted comes off its live links by its owner at the one
instant of its own deletion; another tag on the item stays; a link taken off earlier keeps its
`deletedAt` and `deletedById`: notes 13a and 24); `Daily.next_due` 5, 28 (Chicago's day, not
the machine's, and the result in UTC, with the machine's `TZ` set to Asia/Tokyo), 9 (never run,
due at the latest time of day at or before start); `TaskContext.wait_for` 2 and
`ProviderLimits.acquire` 5 (a wait of half a second ends with `Stopping` once the server stops);
`ProviderLimits.delay` 4, 6 (a provider with no limits is called at once); `Tasks.__init__` 16
(every run shares the tasks' limits: a second run's hourly call ends with `Later`);
`Tasks.register` 5, 9 (a task registered with its last run shows it and is due from it). Records
through the tags world of batch 62; a fake monotonic clock passed to `ProviderLimits` (its own
parameter); `clock.now` (the time source) made to move on at every reading in the tags test. No
other stubs.

Proof pending: memory (notes 23; killed in a scratch-copy trial, its job stopped at 12 GB, every
test reaching `Tasks.__init__`):
- `moolakata.tasks.xǁTasksǁ__init____mutmut_16`

Queued:
- `moolakata.tasks.xǁLaterǁ__init____mutmut_1`: equivalent: unread text: the exception's `args` show only in its repr in a log line; every catcher reads `.provider` and `.seconds`, and a run's error is the type's name alone.
- `moolakata.tasks.xǁLaterǁ__init____mutmut_2`: equivalent: unread text, as 1.
- `moolakata.tasks.xǁLaterǁ__init____mutmut_3`: equivalent: unread text, as 1 (no `Later` is pickled or copied, which would need both args).
- `moolakata.tasks.xǁLaterǁ__init____mutmut_4`: equivalent: unread text, as 3.
- `moolakata.tasks.xǁProviderLimitsǁacquire__mutmut_16`: mark: tuning value (the 60-second slice a limits wait re-checks in; a stop ends the wait at once either way), notes 14.
- `moolakata.tasks.xǁTasksǁ__init____mutmut_1`: mark: tuning value (the pool's four workers; S13.4 names no number), notes 14.
- `moolakata.tasks.xǁTasksǁ__init____mutmut_5`: mark: tuning value (the pool's size: Python's default in place of `workers`); no caller passes `workers`, so `remove:` the parameter is the other way.
- `moolakata.tasks.xǁTasksǁ__init____mutmut_6`: equivalent: unread text: the worker threads' name prefix; no log format or other code reads a thread's name.
- `moolakata.tasks.xǁTasksǁ__init____mutmut_8`: equivalent: unread text, as 6.
- `moolakata.tasks.xǁTasksǁ__init____mutmut_9`: equivalent: unread text, as 6.
- `moolakata.tasks.xǁTasksǁ__init____mutmut_10`: equivalent: unread text, as 6.

Proof: `pguerrant/MoolaKata:47438379166` (run failed on one job's memory stop, the
`Tasks.__init__` part, `mutate core.n-2`, 12 GB): killed 22, survived 5 (the five queued above
that it ran), not run 7 (`Tasks.__init__` 1, 5, 6, 8, 9, 10, queued above, and 16, killed locally);
every other killed one as counted.

Doubts:
- `Daily.next_due` 9 is killed by the never-run due time (the latest at or before start), which
  only Settings' "next run" shows before the first tick: either way the task runs at start. If
  that value is no rule, it is `equivalent:`.
- `Daily.next_due` 28 is pinned as "the server's times are UTC whatever the machine's zone"
  (the same instant either way; the offset shows in the API's `nextRun`).

## Batch 64

Files: `web/server/tests/test_tasks_runs.py` (new, 6 tests: runs, status and stop; no file of
lane 17's own fitted, notes item 15), `web/server/tests/test_tasks_schedules_and_limits.py`
(1 new test: a tick's due time).

Counts (29): killed 28, standing 0, queued 1, bug 0, still left 0.

Killed: `Tasks.status` 13, 14 (the next run is the earlier of the schedule's and the one a run
asked for; with no schedule, the one asked for), 22-25, 32-35 (already killed by batch 63's
"registered with its last run" test, which asserts the whole status); `run_now` 4 (a task not
registered gives False: Backup Now and Refresh Prices refuse on it), 7, 8 (before the tasks
start, a run asked for waits for the first tick); `_launch` 1 (a launched run shows
`running` True), 20 (a run's `check` raises `Stopping` once the server stops, recorded "stopped
when the server stopped"), 21 (already killed by batch 63's shared-limits test); `tick` 2 (a
tick starts a task due past one still running), 10, 11, 13, 14, 15, 19 (a scheduled task is
due at its instant, `<=`, counted from its last run, or from start when never run; a task with
no schedule runs only when asked); `stop` 2-6 (S13.6: stopping returns while a run is still
going, and a run waiting for a worker never starts). No stubs; the stop test joins the pool's
workers (`tasks._pool.shutdown(wait=True)`) after the stop, the only way to know nothing is
left to run.

Queued:
- `moolakata.tasks.xǁTasksǁstop__mutmut_1`: equivalent: `shutdown(wait=None)` is read as falsy, the same as `wait=False`.

Proof: `pguerrant/MoolaKata:47450069105`, killed 28, survived 1 (the one queued above); every
killed one as counted. A scratch-copy trial showed the same before the proof.

Doubts:
- `stop` 3 and 5 (`wait=True`) are killed by "stopping doesn't wait on a run still going",
  read from S13.6 (the server stops after up to 5 seconds for requests; `stop` runs on the
  event loop, so a wait there would hold it). If waiting for a running backup to end is
  wanted instead, those two are a `bug:`/walk question, not killed.
- The stop test reaches `tasks._pool` (private) to join the worker; there is no public join.

## Batch 65

Files: `web/server/tests/test_timezones.py` (4 new tests, one of them the bug's xfail),
`web/server/tests/test_tokens_found_and_revoked.py` (new, 6 tests: `test_tokens.py` is lane
27's, notes item 26), `web/server/tests/test_user_zones_entries.py` (new, 1 test in both row
orders: no file of lane 17's own fitted, notes item 15).

Counts (33): killed 19, standing 0, queued 13, bug 1, still left 0.

Killed: `zone_from` 12, 52 (a TZ or /etc/timezone naming no zone is passed over, to the next
name or UTC); `_zone` 1 (a UTC name is UTC without reading its file, which in a container holds
the host's zone: the test puts a folder whose `Etc/UTC` holds Los Angeles first on the zone
library's search path, restored after); `_offsets_of` 3 (data that is no zone file has no
offsets: notes 22, the caller's guard is repeated by `zones_of`'s own `[]`, tested directly);
`make` 20-23 (a token made without an id gets a `Token_` id, whose tail its `mkt_` text carries
and is found by); `revoke_all` 6, 7, 11 (a password change revokes its user's live tokens alone,
each deleted at that moment by its user, notes 13a; one revoked earlier keeps its `deletedAt`
and `deletedById` and isn't counted); `tell_made` 22-24 (the email's whole body, words the user
reads); `find` 10, 13 (text with a second dot is no token, None rather than an error), 32 (a
token is dead from its expiry's instant on, `<=`, notes 9: `test_tokens.py`'s instant test
reads the list's `expired`, not `find`); `chosen` 4 (a hand-made token with `items` "" reads no
items, notes 22); `user_zones.entries` 3 (live entries oldest first, rows written newest first,
in both `reverse_unordered_selects` orders). Records through `make_user`, `tokens.make` and
unscoped sessions, the email through the API; `clock.fix` for the instants. No stubs.

Queued:
- `moolakata.timezones.x_zone_from__mutmut_10`: equivalent: placeholder text (notes 13b): with no TZ, "XXXX" names no zone and is passed over as "" is.
- `moolakata.timezones.x_zone_from__mutmut_11`: equivalent: placeholder text (notes 13b): stripping leading "X"s too differs only for a TZ starting with "X", and no zone's name does.
- `moolakata.timezones.x_zone_from__mutmut_17`: equivalent: placeholder text (notes 13b), as 10, with no /etc/timezone.
- `moolakata.timezones.x_zone_from__mutmut_18`: equivalent: `named` None is passed over as "" is (`if name and ...`).
- `moolakata.timezones.x_zone_from__mutmut_19`: equivalent: placeholder text (notes 13b), as 10, with no link.
- `moolakata.timezones.x_zone_from__mutmut_29`: equivalent: with one `zoneinfo/` every split gives the same; with more, the piece it takes ends in "/" and the original's holds `zoneinfo/`, and no zone's name does either, so both are passed over.
- `moolakata.timezones.x_zone_from__mutmut_33`: equivalent: as 29.
- `moolakata.timezones.x_zone_from__mutmut_36`: equivalent: unreadable data as None is skipped as b"" is (`if data and ...`).
- `moolakata.timezones.x_zone_from__mutmut_37`: equivalent: placeholder text (notes 13b): b"XXXX" is no zone file, so it has no offsets and is skipped as b"" is.
- `moolakata.tokens.x_make__mutmut_2`: equivalent: `token_urlsafe(None)` takes `secrets.DEFAULT_ENTROPY`, 32 bytes, the same as 32.
- `moolakata.tokens.x_make__mutmut_3`: mark: tuning value (the secret's 32 random bytes; S10.9.1 says only "its random secret"), notes 14; or name its size in S10.9.1 and pin it.
- `moolakata.tokens.x_make__mutmut_26`: remove: `make`'s `items if scope == "chosen" else []`: its one caller (`ui/tokens._made`) refuses items on a token for everything at `items` (S10.9.1, R3.11) before calling, so `make` never gets any to drop (notes 7, 13c).
- `moolakata.tokens.x_find__mutmut_11`: equivalent: no id (Crockford base-32 after its prefix) or secret (URL-safe base-64) holds a dot, so text with a second dot finds no token whichever dot is split at.

Bug:
- `moolakata.timezones.x_zone_from__mutmut_30`: bug: a link's zone name is read after the first `zoneinfo/` in its target, not the last, so a tzdata tree under a folder itself named zoneinfo names nothing (an alias like US/Pacific comes back as America/Los_Angeles; with its file unreadable, UTC). Test: `test_timezones.py::test_a_links_name_is_what_follows_the_last_zoneinfo_folder` (xfail strict; it XPASSes under the change, so the proof shows 30 killed).

For the area PR (notes 3; killed above, not counted again):
- remove: `make`'s `token_id or ids.new_id("Token")` default: the one caller always passes the
  draft's record id (`_token_create`), so 20-23 differ only through the direct test.

Proof: `pguerrant/MoolaKata:47456985785` (run succeeded): killed 20, survived 13; the 19
counted killed show killed, the 20th is the bug's 30 (its xfail test), and the 13 survivors are
the 13 queued. A scratch-copy trial showed the same before the proof.

Doubts:
- `zone_from` 30 as a bug is a corner (tzdata under a path with a second `zoneinfo/` folder); if
  that shape is ruled impossible, it is `shape:` and the xfail test goes.
- `_zone` 1's test changes the zone library's search path for its own duration (process-wide,
  restored in `finally`, the `Etc/UTC` cache entry cleared both sides); safe under xdist's
  process workers, but it would not be beside threads.

Filed: `zone_from` 30 is MojoKata/MoolaKata#821 (the xfail reason cites it).

## Batch 66

Files: `web/server/tests/test_user_zones_change.py` (new, 4 tests: no file of lane 17's own
fitted, notes item 15; `test_bitcoin_dates.py`, where `change`'s API tests live, is bitcoin's).

Counts (28): killed 26, standing 0, queued 2, bug 0, still left 0.

Killed: `change` 10 (a first change from 1 January 1900 is the user's one entry, none kept for
the time zone before); 24 (an entry from the correction's very date is replaced too); 7, 25,
26, 28 (each replaced entry deleted by its user, at the change's one moment, with a clock that
moves on at every reading: notes 13a, 24); 52-56, 60-72 (the Activity row whole: S10.8's
`profile.updated`, the user's doing about themselves, theirs, naming `timeZone`); 77, 85 (a
correction to Tokyo from Dec 31 dates again coins received at 01:00 UTC that day, after
Tokyo's 00:00 but before the server's, Chicago's, and returns 1). Records through `make_user`,
the save API (`create` of `UsrTz`) and `sync.record`; the moving-clock and redating tests call
`user_zones.change` in an unscoped session (the only way to read its count and to move the
clock inside one change). No stubs.

Queued:
- `moolakata.user_zones.x_change__mutmut_44`: equivalent: `s.expire(u, None)` expires every attribute in place of `timeZone`; the one caller (`ui/profile._zone_create`) passes a user fresh from `s.get` with nothing pending, so the reload gives the same values.
- `moolakata.user_zones.x_change__mutmut_46`: equivalent: as 44 (`s.expire(u)` is every attribute).

Proof: `pguerrant/MoolaKata:47464329987` (run succeeded): killed 26, survived 2 (the two
queued above); every killed one as counted. A scratch-copy trial showed the same before the
proof.

Doubts:
- Notes 24 (one save, one instant): `change` reads the clock once for the entries it replaces,
  but the new entry's `createdAt` and the Activity row's `at` are later readings (their
  defaults). No survivor here turns on that, so no xfail was written; if the ruling covers
  them, it is a bug for an issue (the test would assert all three equal under a moving clock).

## Batch 67

Files: `web/server/tests/test_user_zones_change.py` (3 tests, with helpers), `web/server/tests/test_valuation_edges.py` (2 tests).

Counts (38): killed 29, standing 0, queued 9, bug 0, still left 0.

Killed: `_redate` 26, 28, 29, 32, 38, 42, 44, 46, 72-74 (a correction from Dec 31 to Tokyo, for
a user with a history entry, dates again from 15:00 UTC Dec 30, the very instant included, to
Tokyo's day, not the server's, and returns 3 for three dated again; a hand-typed one and one on
the same day in both each lie between ones dated again, so a stop at either fails in either row
order); 8, 9, 10, 12, 57 (her user's live wallet records alone: Bob's send and its fee's rows,
the same txid, keep their date; so do her deleted record, a hand-made row with a moment in her
checking account, and one typed in her wallet with no fitId: notes 22, second guards tested with
hand-made rows); 59, 67-69 (a fee moved to Jan 1, with bitcoin's price on Dec 31 alone, waits at
0 and its sale keeps no price, notes 16d; its deleted cash row stays as it was); `price_ahead` all
8 (a read over three ledgers asks `_tiers` once, for the one owner whose accounts hold anything,
on the day asked or from it to the last, and its later asks account by account ask nothing more;
the owner holding nothing comes first); `positions` 1 (a read gives the same positions for an
account and day when asked again, another day worked out on its own). Records through
`make_user`, the API (wallets) and `sync.record`, the rest hand-made in unscoped sessions; the
correction by `user_zones.change` in an unscoped session (to read its count). One pass-through
wrapper: `valuation._tiers`, counting the asks (it still answers), as lane 21 batch 6 did.

Queued:
- `moolakata.user_zones.x__redate__mutmut_14`: equivalent: `Transaction.accountId` is Transaction's one foreign key to Account, so the join SQLAlchemy infers is the one written.
- `moolakata.user_zones.x__redate__mutmut_16`: equivalent: as 14.
- `moolakata.user_zones.x__redate__mutmut_25`: equivalent: SQLite's LIKE ignores ASCII case (no `case_sensitive_like` is set), so `BTC:%` matches what `btc:%` does.
- `moolakata.valuation.x_prices__mutmut_8`: equivalent: `read_once`'s key names only this store of prices; no other read uses "prices", so any key (None here) keeps the same (as lane 1's `contract_of` 3).
- `moolakata.valuation.x_prices__mutmut_11`: equivalent: as 8 ("XXpricesXX").
- `moolakata.valuation.x_prices__mutmut_12`: equivalent: as 8 ("PRICES").
- `moolakata.valuation.x_positions__mutmut_3`: equivalent: as prices 8, for "positions" (None).
- `moolakata.valuation.x_positions__mutmut_6`: equivalent: as 3 ("XXpositionsXX").
- `moolakata.valuation.x_positions__mutmut_7`: equivalent: as 3 ("POSITIONS").

Proof: `pguerrant/MoolaKata:47469882747` (run failed on one job's memory stop: `mutate core.n-2`,
valuation.py, peak 12.0 GB): killed 29, survived 3, not run 6. The 29 counted killed all show
killed; the 3 survivors are `_redate` 14, 16, 25 (queued); the 6 not run are the queued key-name
changes of `prices` and `positions` (`read_once`'s key, reached by every valuation test), which
need no proof as they are queued (notes 20, 28). A scratch-copy trial showed the same 29 killed
and 9 surviving before the proof.

Doubts:
- `price_ahead`'s 8 and `positions` 1 change no value, only how often prices are asked or
  positions worked out; killed by pinning the docstrings' rules (asks once per owner; a read
  works a ledger's positions out once a day), as lane 21's doubt 1 on `price_ahead` 6, 9. If
  that is ruled no rule, they are `equivalent:` (or `mark:`), and both tests go.

## Batch 68

Files: `web/server/tests/test_valuation_edges.py` (9 tests, 2 helpers).

Counts (30): killed 21, standing 0, queued 9, bug 0, still left 0.

Killed: `parts` 46, 57, 59, 67, 70, 75 (a brokerage account's parts on a day: its cash named as
the account, then the option as "option" and the stock as "security", each by its instrument,
at its value, every one with the account's type); 6, 10, 15, 18 (a loan's one part owes what it
owed on the day asked, Jan 10, not after Feb 15's payment, with the account's type); 34, 37 (an
item's part is worth nothing the day before it was acquired, though its cost today);
`account_value` 4 (an account of no parts, a physical-asset account with no items, is worth a
`Decimal` 0, notes 9); `intrinsic` 37, 38, 41 (an option's intrinsic value is stale by the
prices on the day asked, not today's, and by the owner's own: her typed price over a weeks-old
close leaves it fresh); 26, 27 (an adjusted contract's is stale by its deliverable's prices, not
its named underlying's); `old_statement` 6, 10 (named by the day given: a quarterly plan's Mar 31
value is none on Jul 29, Mar 31 from Jul 30, though stale today on both); `price_points` 12 (a
read keeps each owner's range of points apart: a later range, or another owner, is worked out
on its own, a typed price counting for its owner alone). Rows hand-made in unscoped sessions,
and through the API (`_traded`, loan terms, an item) where lots or terms must be replayed. No
stubs.

Queued:
- `moolakata.valuation.x_price_points__mutmut_3`: equivalent: `read_once`'s key names only this store of points; no other read uses "points", so any key (None here) keeps the same (as batch 67's `prices` 8).
- `moolakata.valuation.x_price_points__mutmut_6`: equivalent: as 3 ("XXpointsXX").
- `moolakata.valuation.x_price_points__mutmut_7`: equivalent: as 3 ("POINTS").
- `moolakata.valuation.x_price_points__mutmut_31`: remove: `book.get(i, [])`'s default: `_points` answers every id it is asked for (an empty list for one with no price) and every id not yet kept is asked, so each id asked is in `book`; `book[i]` says the same.
- `moolakata.valuation.x_price_points__mutmut_33`: remove: as 31.
- `moolakata.valuation.x_series__mutmut_82`: equivalent: a trade on `first` adds a second `(first, positions on first)` beside the one `held` starts with: the same positions, so every day reads the same.
- `moolakata.valuation.x_series__mutmut_84`: equivalent: as 82, for a snapshot on `first`.
- `moolakata.washes.x_recompute__mutmut_5`: equivalent: unread text (notes 4): the server session's reason ("XX...XX").
- `moolakata.washes.x_recompute__mutmut_6`: equivalent: unread text (notes 4), as 5 (upper case).

For the area PR (notes 3; killed above, not counted again):
- remove: `old_statement`'s `today`: both callers (`alerts`, `ui/dashboard` via `figures.today`)
  pass `clock.today()`, which `prices` takes for a missing day, so 6 and 10 differ only
  through the direct test.

Proof: `pguerrant/MoolaKata:47477270376` (run succeeded) on the 21 counted killed alone: killed
21. The 9 queued were left out of its names (note 20; and `price_points`' key changes are
reached by every series test, the kind that stopped batch 67's valuation job on memory, note
28): the round's records show them surviving, and a scratch-copy trial showed the 7 of
valuation.py surviving beside the same 21 killed.

Doubts:
- `price_points` 31, 33 as `remove:` rather than `equivalent:`: the default can't be reached
  (`_points` answers every id asked), so `book[i]` would say it; if the owner prefers the
  default kept as a guard, they are `equivalent:`.
- `parts` and `account_value` are reached by `ui/dashboard.py` (stale, notes 15); the tests
  call `valuation` directly and settle nothing of the dashboard's.

## Batch 69

Files: `web/server/tests/test_washes_recompute.py` (new, 5 tests: no file of lane 17's own
fitted, notes item 15; the wash-sale tests elsewhere are ledger's, taxes' or people's).

Counts (17): killed 9, standing 0, queued 8, bug 0, still left 0.

Killed: `_recompute` 15, 16, 21 (a household's wash sales are its own: Jane's trades leave
unrelated Bob's stored wash sale as it was, once, and a buy in an account deleted since, its
trades kept, replaces nothing; the count returned is of those stored, 0 for a user without
accounts, 1 for Bob's alone); 60, 61 (a reinvestment within 30 days replaces a loss as a buy
does, S3.8.1: 2 of 10 disallow $100 of $500); 90 (a loss sale in an IRA is no wash sale, its
buy back in a brokerage account keeps the $1,550 paid); 85, 88 (`raw=True`: a marriage removed,
the spouse worked out first, while the other's wash sale on their buy is still stored, sells
those shares, moved since to another of their accounts, with no part of it: $150 disallowed,
not $650; the two are worked out in id order, so the test picks "first" by id); `_same` 3 (two
rounds differing in the lot alone differ; one with no lot sorts beside one with, either order).
Records through `make_user`, the API (trades, accounts, the marriage and its removal); hand-made
in unscoped sessions: the share transfer pair (as `test_ledger_imports.py` makes one) and the
account marked deleted with its trades kept (notes 22, a second guard). `washes.recompute` is
called directly in an unscoped session to read its count. No stubs.

Queued:
- `moolakata.washes.x__recompute__mutmut_33`: equivalent: a buy that names an option transaction names the assignment or exercise in its own account (`options` makes the stock trade there), so ids of other accounts' ends never match a household buy.
- `moolakata.washes.x__recompute__mutmut_34`: equivalent: every buy naming an option transaction names an assignment or exercise (an expiry makes no stock trade; `option-adjust` and bitcoin fees are no buys of a stock or fund), so the kind filter keeps the same ids for every buy read.
- `moolakata.washes.x__recompute__mutmut_52`: equivalent: buys of other instruments are kept, but losses are looked up only for stocks and funds (`d.instrumentId in classes`), so only the rounds' bound grows.
- `moolakata.washes.x__recompute__mutmut_123`: equivalent: the bound of rounds, buys + 2, is what the comment shows a chain of deferrals needs at most; + 3 differs only for a household that settles in exactly one more round, which that bound rules out (one that never settles raises either way).
- `moolakata.washes.x__recompute__mutmut_147`: equivalent: unread text (notes 4): the fault's message, a server error no user reads.
- `moolakata.washes.x__recompute__mutmut_148`: equivalent: unread text, as 147 ("XX...XX").
- `moolakata.washes.x__recompute__mutmut_149`: equivalent: unread text, as 147 (upper case).
- `moolakata.washes.x__same__mutmut_4`: equivalent: differs only for a lot whose id is the placeholder "XXXX" beside one with no lot (notes 13b).

For the area PR (notes 3; killed above, not counted again):
- remove: `recompute`'s count: every caller (`ui/accounts`, `ui/people`, `ui/wallets`,
  `ui/transactions`, `ui/options`, `repos/ledger`) calls it as a statement, so 21 (and the
  count in 15) differ only through the direct test.

Proof: `pguerrant/MoolaKata:47483303124` (run succeeded) on the 9 counted killed alone: killed
9. The 8 queued were left out of its names (note 20): the round's records show them surviving,
and a scratch-copy trial showed the same 9 killed and 8 surviving before the proof.

Doubts:
- A possible bug outside this batch's survivors (no change here shows it, so no xfail was
  written): a wash sale's deferred loss is lost on shares moved in kind to another account and
  sold there at a loss. `_recompute` loads ledgers `raw`, so a transfer in's carried lots
  (`repos/ledger._carried_in`, fixed at load) never take the wash sales the rounds find. Probe
  (one user, not committed): $500 loss in A, buy back 10 in A (washed, basis $2,050), moved to
  B, sold there at $1,400 and bought back: the B sale's wash disallows $150, not $650; Positions
  shows the B sale's realized -$500 and the replacement's cost $1,600 (S3.8.3/S3.8.4 would make
  it $0 and $2,100). The married test above holds either way (after the removal $150 is right).
- `_same` 3 is killed by a direct test of the helper's rule; whether two rounds can differ in
  the lot alone through `_recompute` I didn't settle. If not, it is also a `remove:` note for
  `lotId` in the key (the `or ""` keeping None sortable would then go too).

Filed: batch 69's doubt 1 is MojoKata/MoolaKata#834; its probe is `test_washes_recompute.py::test_a_deferred_loss_follows_its_shares_moved_in_kind_to_another_account` (xfail strict, citing #834).

## Batch 70

Files: `web/server/tests/test_washes_recompute.py` (10 new tests, a `_trade` helper returning the
trade's id and a `_two_losses` world; `Lot` imported).

Counts (31): killed 25, standing 0, queued 6, bug 0, still left 0.

Killed: `_round` 20 (shares the sale itself sold never replace it, what is still held of their
buy does: 5 of 10, $300 of $600, S3.8.2); 15, 104 (a buy whose two parts, split by an earlier
wash sale, the sale sold whole replaces none of it, and the buy after it does, nearest first: the
oldest lot's 6 shares, $360, then 4 of the buy's rest, $40 of $60); 41, 42, 44, 83, 84 (another
buy on the sold lot's day in the same account replaces it: 5 of 10, $250, a `hifo` account so the
sale takes the $200 lot); 53, 55 (shares moved in with typed lots, none bought, sold at a loss:
saved, no wash sale); 60, 68, 103 (one share bought back on the 30th day after is washed, $50;
one bought 31 days before is not), 65 (the 30th day); 69 (a buy another loss used up leaves the
next nearest: May 28's replaces May 20's loss, June 15's June 1's); 77 (a former spouse's buy
nearer the sale, after the marriage ended, is passed over for the seller's own, S10.10.4); 78, 81
(the rest of the sold lot's own buy, nearer, never replaces it; a later buy does); 85, 86, 87 (a
buy without a lot of its own is the sold lot, by its day and account: notes 22, a hand-made shape,
its `Lot` row deleted in an unscoped session, since every trade saved makes its lots);
`for_accounts` 7, 8, 16, 17 (a tax book's wash sales are its sales' from its first day to its
last, both included: `for_accounts` called directly over `_two_losses`). Records through
`make_user` and the API (trades, accounts, the marriage with its `toDate`); no stubs.

Queued:
- `moolakata.washes.x__round__mutmut_6`: equivalent: a ledger's own sale's wash sale with its replacement elsewhere only sets that sale's `adjustment`, which `_round` never reads (it reads `raw_gain`, before it); another account's sale and replacement change nothing in this ledger's replay (its settle event finds no pending part), so the losses found are the same.
- `moolakata.washes.x__round__mutmut_10`: equivalent: `lot_txn.get(None)` is None, no Lot id being None, as the `else None` gives.
- `moolakata.washes.x__round__mutmut_12`: equivalent: entries keyed with a None sale or buy are never looked up: a loss always has its sale, and every buy its id.
- `moolakata.washes.x__round__mutmut_43`: equivalent: as 10, for `own`.
- `moolakata.washes.x__round__mutmut_59`: equivalent: with no shares left the loop goes on, but every later buy's `take` is min(0, ...) and is passed over, so the same rows come out.
- `moolakata.washes.x__round__mutmut_67`: equivalent: a buy with no shares left goes on to `take`, min(…, 0, …), which `take <= 0` passes over (a buy's shares left never go below 0: what it covered is at most what it bought).

Proof: `pguerrant/MoolaKata:47487775373` (run succeeded) on the 25 counted killed: killed 25. The
6 queued were left out of its names (note 20): the round's records show them surviving, and a
scratch-copy trial showed the same 25 killed and 6 surviving before the proof.

Doubts:
- `_round` 85, 86, 87 are killed through a hand-made buy without a lot (its `Lot` row deleted):
  every trade the API, an import, the seed or a transfer saves makes its lots, so the
  `own is None and …` branch ("the shares that were sold") may be unreachable; kept as a second
  guard (notes 22). If the shape is ruled impossible, the branch is a `remove:` for the area PR
  and the test goes.
- The test of shares moved in (53, 55) passes through the API's whole save; under the change the
  save fails on `sorted(None)`, so the test sees a failed save rather than a wrong figure.

Lane 17 totals (batches 55 to 70, 526 survivors): killed 393 (one of them local, below),
standing 12, queued 120, bug 1 (#821), still left 0. Filed from doubts: #834 (xfail test in
`test_washes_recompute.py`).

Proof pending: memory (notes 23, 28):
- `moolakata.tasks.xǁTasksǁ__init____mutmut_16` (batch 63)
