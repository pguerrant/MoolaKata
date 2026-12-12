# Lane 33 progress (links, ledger, taxes, prices, bitcoin; H1.29 closing run)

## Batch 1

Files: `web/server/tests/test_bitcoin_sync.py`, `test_bitcoin_transfers.py`, `test_lot_rules.py`,
`test_ledger.py`, `test_changes_apply.py`. Commit ebed57fb.

Counts (41): killed 13, killed (local) 1, standing 0, queued 27, bug 0, still left 0.

Killed (proof below): `bitcoin.sync.x__fee__mutmut_7`, `_8` (a direct test of `_fee`: a fee is
valued at its own day's price for its wallet's owner), `x_revalue_fees__mutmut_13` (a fee once
valued keeps its value when its day's close changes), `bitcoin.transfers.x_propose__mutmut_29`
(a line of no instrument, a quantity on it, is never a pair: hand-made rows, note 22),
`_86` (the oldest sends pair first), `x_pending__mutmut_10` (read unscoped, the pairs waiting
are the owner's own), `ledger.lots.x__option__mutmut_28` (an open is against only contracts
held the other way: a direct test with half a contract), `links.changes.x_apply__mutmut_1`
(an apply holds its own copy's lock, seen at the `apply.opened` checkpoint),
`x__apply__mutmut_8` (a locked copy applies nothing; the "no tests" line now run),
`_245`, `_246`, `_247`, `_249` (an inbox file gone before the apply ends is no fault).

Killed (local), proof pending: memory: `ledger.reconcile.x_mismatch__mutmut_1` (every-test
function; a loan's mismatch is its servicer's balance against the schedule's, in
`test_ledger.py`; the scratch trial showed it killed).

Queued:
- `moolakata.bitcoin.sync.x__fee__mutmut_7`, `_8`: remove: (beside their kill, note 3) `record`
  values every fee left at 0 with `revalue_fees` in the same save, so `_fee`'s own price is
  never seen through `record`: `_fee` could leave the value to it.
- `moolakata.ledger.lots.x__option__mutmut_28`: shape: (beside its kill) only a fraction of a
  contract held the same way tells `< 1` from `< 0`; a fractional option move is refused
  (note 16f), so through a save no such lot exists.
- `moolakata.bitcoin.sync.x_revalue_fees__mutmut_19`: equivalent: SQLite's LIKE ignores ASCII
  case (no `case_sensitive_like`), so `BTCFEE:%` matches what `btcfee:%` does.
- `moolakata.bitcoin.transfers.x_propose__mutmut_30`: equivalent: `outs` and `ins` take only
  the two transfer kinds, so the query's kind filter only narrows what is read.
- `moolakata.bitcoin.transfers.x_propose__mutmut_57`: equivalent: a pair turned down is unique
  on (outId, inId), so another owner's row naming the owner's own pair can't exist beside the
  pair it would hold back (the right code's proposal would break the unique key).
- `moolakata.bitcoin.wallet.x_extend__mutmut_66`, `_67`: equivalent: `mine` only saves deriving
  an address again; a key's rows hold exactly the addresses `address(chain, i)` derives, so a
  query finding none (`WHERE NULL`) gives the same addresses.
- `moolakata.ledger.balances.x_opening__mutmut_27`, `x_balance_on__mutmut_5`,
  `x_daily__mutmut_18`, `moolakata.ledger.holdingcheck.x_compare__mutmut_66`,
  `moolakata.ledger.lots.x__disallow__mutmut_22`, `x__option__mutmut_23`: equivalent: `sum`
  starting at `0` in place of `Decimal(0)`: an empty sum is only ever added to, subtracted from
  or compared with a Decimal (or unused), and `0 + Decimal(x)` is `Decimal(x)` with its
  exponent, so no result's value or type differs.
- `moolakata.ledger.lots.x__option__mutmut_13`, `_18`, `_26`: equivalent: `way` is read only
  for the sign of `x.quantity * way`; 2, -2 and `/` keep it.
- `moolakata.ledger.lots.x__option__mutmut_27`: equivalent: `<= 0` adds lots of 0 contracts,
  which add nothing to the sum.
- `moolakata.ledger.lots.x__corporate__mutmut_1`, `_2`: remove: the `method` default is never
  read: `_corporate`'s one caller passes the account's method.
- `moolakata.ledger.performance.x_twr__mutmut_4`: equivalent: `invested` is read only as true
  or false; None and False are both false.
- `moolakata.ledger.transfers.x_best__mutmut_5`: equivalent: two candidates as close return
  none, so their order among themselves (the tie-break `oldest`) is never seen.
- `moolakata.links.changes.x__apply__mutmut_3`: equivalent: `for_person=None` is false as
  False is.
- `moolakata.links.changes.x__apply__mutmut_236`: equivalent: SQL keywords in lower case
  (`or replace`); SQLite reads them alike.
- `moolakata.links.changes.x__apply_one__mutmut_5`: equivalent: `gone` is empty there, so
  `gone = list(...)` is `gone += list(...)`.
- `moolakata.links.changes.x__thumbnail__mutmut_3`: mark: `THUMBNAIL_MOST` is a tuning bound
  no requirement names (its own pragma says so); `<=` for `<` differs only on it (note 14).
- `moolakata.links.client.x__json__mutmut_4`, `_5`, `_6`, `_7`: equivalent: unread text: the
  ValueError's words are caught at once and replaced by the LinkError's own.

Proof: `pguerrant/MoolaKata:48901610335` (success): the 13 names proved, killed 13. Left out of the proof: the every-test `mismatch_1` (note 38), and the queued.

Doubts: none.

## Batch 2

Files: `web/server/tests/test_link_client.py`, `test_copies.py`, `test_sealed.py`,
`test_gate.py`, `test_link_manage.py`, `test_link_receive.py`, `test_link_serve.py`.
Commits b71b84d9, and c6edc6e9 after the first proof.

Counts (37): killed 24, killed (local) 0, standing 0, queued 13, bug 0, still left 0.

Killed (proof below): `links.client.x_send_file__mutmut_110` (a delivered receipt's refusal
that isn't JSON names the peer's address), `links.copy.xǁCopiesǁapplying__mutmut_1` (each copy
its own apply lock), `links.gate.xǁGateǁ_protocol__mutmut_9`, `_14`–`_17` (a call naming no
protocol is told the header, in its protocol's words), `xǁGateǁadmit__mutmut_86`, `_92`, `_93`
(a body of another type is told every type the route takes), `xǁGateǁroute__mutmut_17` (a
route made at the test's own time to take a file post takes it, and refuses JSON naming the
type: the routers' own routes are made at import, before a run's change is in place, so
the first proof showed it surviving; proved again with a new test), `_53` (a route's file its work
took away is no fault), `links.manage.x__checked__mutmut_132` (an email of one character is
kept), `x_apply_directory__mutmut_117`, `_119`, `x_end_users__mutmut_23`, `_25` (users gone or
ended go at one moment: a clock moving on at every reading, note 24),
`links.receive.x_place_arrived__mutmut_63` (a receipt no record names yet holds back none after
it), `links.sealed.x_random_name__mutmut_1` (a sealed file's name is hex and its suffix alone),
`links.serve.x_shared_items__mutmut_50` (the existing second-guard test's deleted item now
shared first, so the item after it shows; it stubs `sharing.item`, the first guard, as before),
`x__plans_read__mutmut_9`, `_26`, `_67` (a gift plan crosses to this link's readers alone (a
local user named a reader who also gives the plan included: the first proof showed `_9`
surviving with a local reader alone, whom the access view already left out), one
passed over holds back none after it, and one with no giver here is owned by "?"), `_10` (a
reader taken off is never sent: `access.perms`, the first guard, stubbed to let every reader
read, as the existing `sharing.item` stand-in does).

Queued:
- `moolakata.links.serve.x__plans_read__mutmut_9`: shape: (beside its kill) a reader is a
  linked server's user; no save names a local user one, so the `userId` filter only matters
  for a row no save makes.
- `moolakata.links.client.x_send_file__mutmut_102`, `_103`: equivalent: unread text: `_refused`
  puts the address and path only in its log line.
- `moolakata.links.copy.xǁCopiesǁ_made__mutmut_24`: equivalent: `truncate=None` is false as
  False is.
- `moolakata.links.gate.xǁGateǁ_protocol__mutmut_6`: equivalent: `Scheme.lower` lowers the
  whole header name, so `"PROTOCOL"` names the same header.
- `moolakata.links.gate.x_media__mutmut_7`: equivalent: both callers pass HTTP headers
  (Starlette's, httpx's), read without case.
- `moolakata.links.gate.x_media__mutmut_8`: equivalent: a body with no type reads as `xxxx` in
  place of `""`; no caller tells the two apart (neither is a type any route takes).
- `moolakata.links.manage.x__rest_of_exchange__mutmut_138`, `_139`, `_140`: equivalent: `took`
  is read only as true or false, and any part taken leaves it true under each.
- `moolakata.links.manage.x_resume_due__mutmut_19`: equivalent: `pausedUntil <= now` is already
  false (NULL) for a link with no pause end.
- `moolakata.links.manage.x_exchange_all__mutmut_31`: equivalent ("no tests"): `return` for
  `break` as the loop's last statement, with nothing after the loop.
- `moolakata.links.receive.x_owner_name__mutmut_1`: remove: the `"?"` default is never read:
  `owner_name(it)`'s items have passed `_shape`, which refuses an item without an owner's name
  by the same `one_line` test (link protocol §4.4, GH #890).
- `moolakata.links.serve.x_shared_items__mutmut_52`: remove ("no tests"): every share kind
  (`SHARE_ENTITIES`) is one `KINDS` names, and `sharing.item` refuses any other first, so
  `g.kind not in KINDS` is never true.

Proof: `pguerrant/MoolaKata:48905828237` (success): 24 names, killed 22, survived `route_17` and
`_plans_read_9`; with the follow-up tests (c6edc6e9), both killed in `pguerrant/MoolaKata:48916272420`
(success, proved with batches 5 and 6).

Doubts:
- `shared_items_52` is a guard behind `sharing.item`'s like the deleted-item one, but unlike it
  no stand-in reaches it (a share's kind is its table's, and every table's kind is in `KINDS`),
  so it is queued `remove:` rather than tested (note 22).

## Batch 3

Files: `web/server/tests/test_link_serve.py`. Commit ca0a078e.

Counts (26): killed 18, killed (local) 0, standing 0, queued 8, bug 0, still left 0.

Killed (proof below): `links.serve.x__paths__mutmut_68`, `_75`, `_82`, `_101`, `_109`, `_120`,
`_121`, `_129`, `_225` (a portfolio's holdings, returns and value over time, a budget's month,
trends over 12 months, cash flow and recurring, and a gift plan's years each travel as this
server answers them: compared with the owner's own answers), `x__without_documents__mutmut_1`
to `_5` (a direct test: a gift's documents stay home, any other document passes as it is),
`x_sealed_receipt__mutmut_40`, `_41` (the receipt is sealed aside in `links-out` as a `.mkr`,
the passing sweep's), `_74` (hashed as it is read, never whole: `serve`'s `open` stubbed to
tell its reads, the file system the boundary), `x_stream_file__mutmut_7` (a sealed file streams
in pieces, then is gone).

Queued:
- `moolakata.links.serve.x__paths__mutmut_86`, `_93`, `_94`: equivalent: `portfolio_series`
  never reads `metric` (its one allowed value is `value`).
- `moolakata.links.serve.x__paths__mutmut_108`, `_128`: equivalent: `month` left out is its
  default, None, the value passed.
- `moolakata.links.serve.x_work_out__mutmut_27`, `_38`: remove ("no tests"): neither a kind's
  list nor any document a shared item's viewer is sent refuses them (each reads through the
  share or reader row that made the item theirs), so the two `except Problem` branches are
  never reached; nothing found in reason reaches them without a stand-in for the routes.
- `moolakata.links.serve.x_document_files__mutmut_15`: equivalent: a document with no file
  finds no receipt (`s.get(Receipt, None)` is None) and is passed over by the next guard; the
  existing test's 1098 with no file is that row.

Proof: `pguerrant/MoolaKata:48910015981` (success): 18 names, killed 18.

Doubts:
- `_without_documents` gives every item of a list without Include receipts a `documents: []`,
  a gift plan's years rows too, which have none: harmless, but the years document then
  differs from this server's own answer by that key (the new documents test ticks Include
  receipts on its plan for that reason).

## Batch 4

Files: `web/server/tests/test_link_serve.py`, `test_prices.py`, `test_filed_years.py`,
`test_tax_dependents_rules.py`. Commit 8d7ed2d9.

Counts (42): killed 21, killed (local) 2, standing 0, queued 19, bug 0, still left 0.

Killed (proof below): `links.serve.x__records__mutmut_16`, `_18`, `_23`, `_25`, `_26`, `_83`, `_88`,
`_89`, `_97` (a day larger than a part is cut into pieces each as full as a part allows: up to
a part exactly, or short of it where one more record would pass it by a byte), `_86`, `_87` (a
record too large for the piece starts the next), `_73`, `_76`, `_77` (a day filling a part
exactly with the older days goes in their piece), `_65` (a day larger than a part with days on
both sides ends the older days' piece), `_36`, `_37` (pieces are made to a quarter of a part,
then to their last day's end; a day ending exactly at a quarter ends its piece),
`prices.refresh.x_priced_seen__mutmut_38`, `_40` (read unscoped, a viewer's spot metals are
those of their own live items), `taxes.dependents.x_carry_over__mutmut_41` (the copy's one
moment), `x_left_out__mutmut_38` (named oldest first, not by name).

Killed (local), proof pending: memory (every-test functions; the scratch trial showed each
killed): `taxes.closed.x_closing_books__mutmut_15` (a state return's amendment, or a deleted
federal one, opens no year: two cases added to the closing-books test),
`x__moves_gains__mutmut_20` (a direct test: a trade taken out of the store moves gains).

Queued:
- `moolakata.taxes.closed.x__moves_gains__mutmut_20`: remove: (beside its kill) no save takes a
  gains input out of the store (each is marked deleted, which moves gains by `deletedAt`), so
  `obj in s.deleted` is never true through a save.
- `moolakata.links.serve.x__records__mutmut_14`: equivalent: a list of exactly a quarter of a
  part cut anyway comes back as one piece equal to the document (its records alone are
  under a quarter, so the first piece takes them all, with no `append`).
- `moolakata.links.serve.x__records__mutmut_24`: equivalent: `APPEND` is as long as `append`,
  so the room a piece's records may take is the same.
- `moolakata.links.serve.x__records__mutmut_82`: equivalent: the cut of a day larger than a
  part reaches the day's first record only if the whole day fits, which sent it the other way;
  at `start == day` the next record would already pass the room.
- `moolakata.links.signing.x_verify_request__mutmut_44`, `_45`: mark: `NONCE_LEAST` and
  `NONCE_MOST` are tuning bounds no requirement names (their own pragma says so); `<` for
  `<=` differs only on them (note 14).
- `moolakata.prices.quotes.x_shut_days__mutmut_10`, `_12`: equivalent: SQLAlchemy joins
  `Instrument` on Quote's one foreign key to it, the condition written out.
- `moolakata.prices.refresh.x_held__mutmut_10`, `_17`, `_18`: equivalent: the filters only
  narrow the accounts loaded; an account with no live trade of an instrument and no holding
  has no open lot, so the set is the same.
- `moolakata.prices.refresh.x_store__mutmut_12`: equivalent: `have` is looked up only by the
  closes' own days, so loading the instrument's other days changes nothing.
- `moolakata.prices.refresh.x_refresh__mutmut_97`: equivalent: `proxy` is read only as true or
  false; `""` and None are both false.
- `moolakata.taxes.books.x_names__mutmut_14`, `_15`, `_16`,
  `x_in_couple_order__mutmut_28`, `_29`: equivalent: unread text (an `unscoped` reason, note 4).
- `moolakata.taxes.closed.x_check__mutmut_10`: equivalent: `expire=None` is false as False is.
- `moolakata.taxes.dependents.x_carry_over__mutmut_51`: equivalent: `by` names who removed an
  account row, and a new book's copy has none to remove.

Proof: `pguerrant/MoolaKata:48913221334` (success): 21 names, killed 21. Left out: the
every-test `closing_books_15` and `_moves_gains_20` (note 38).

Doubts: none.
