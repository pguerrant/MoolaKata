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

## Batch 5

Files: `web/server/tests/test_taxes_panels_reviews.py`, `test_taxes_panels_figures.py`,
`test_transactions_closed_account.py`, `test_wallets.py`, `test_linked_households.py`,
`test_taxbooks.py`, `test_transactions_refusals.py`. Commit 92358254.

Counts (38): killed 9, killed (local) 0, standing 13, queued 14, bug 1, still left 1.

Killed (proof below): `taxes.panels.x__cover_reviews__mutmut_5` (of two covers as near a loss,
the earlier, then the one made first), `x_residences__mutmut_43` (the existing test's home
never lived in now sorts first by name: `Barn`, so the one lived in after it must still be
listed), `ui.accounts.x__account_update__mutmut_60` (an edit leaving the closing day as it was
isn't checked against it: a later transaction written straight in), `_70` (a save of an
account as it was moves nothing, a checking account's or a wallet's),
`x__closed_after_its_transactions__mutmut_27` (each account closed in one save is checked),
`ui.linked.x__chosen__mutmut_9`, `_10`, `x__colours__mutmut_9` (read unscoped, a user's
colours are their own live choices), `ui.transactions.x__check_reimbursable__mutmut_44` (owedBy without paid-back spending is refused beside its
other refusal).

Standing (filter: a filter the access view also applies; each read only in the user's own
session, `db.read(user=…)` or the save's `db.tx(user=…)`, whose views read live records only):
- `moolakata.ui.accounts.x_imports_of__mutmut_10` (`Import.deleted`; `row`, from the account
  list and the account's view) — every-test function.
- `moolakata.ui.accounts.x__reconciliation_row__mutmut_16` (`Transaction.deleted`; the
  reconcile view and the save's reconciliation ops).
- `moolakata.ui.accounts.x__finish__mutmut_32` (`Transaction.deleted`; the save).
- `moolakata.ui.accounts.x__closed_after_its_transactions__mutmut_6` (`Transaction.deleted`; the
  save's check).
- `moolakata.ui.links.x__out__mutmut_10` (`User.deleted`; Settings › Linked Servers, an admin's
  session, whose User view reads no deleted user, `_user`'s `NOT effectiveDeleted`).
- `moolakata.ui.rules.x__uncategorised__mutmut_19` (`Transaction.deleted`; the rules' list and
  Apply rules).
- `moolakata.ui.taxes.x__filing_update__mutmut_64` (`Filing.deleted`; the save).
- `moolakata.ui.transactions.x_shape__mutmut_55`, `_75`, `_111` (`Split`, `LotPick`, `Lot`
  deleted; `shape` answers only routes read in the reader's session) — every-test function.
- `moolakata.ui.transactions.x__picks_dropped__mutmut_11`, `_12` (`Lot`, `LotPick` deleted; the
  save).
- `moolakata.ui.transactions.x__live_lots__mutmut_10` (`Lot.deleted`; the save's `_change`,
  `_write_lots`, `_basis_moved_in`).

Queued:
- `moolakata.ui.accounts.x__account_update__mutmut_60`: shape: (beside its kill) a closed
  account with a live transaction after it closed can't be saved (`closed-before-transaction`,
  `date-after-closing`) nor imported (left out), so through a save the edit's check passes
  either way.
- `moolakata.taxes.panels.x__option_reviews__mutmut_119`: equivalent: with no sale,
  `Transaction.id != None` is SQL's `IS NOT NULL`, true of every row.
- `moolakata.taxes.panels.x_roth_allowed__mutmut_1`: equivalent: at a MAGI on the phase-out's
  start the cut is the whole limit, raised to the next $10 and held to the limit: the limit.
- `moolakata.taxes.panels.x_issues__mutmut_278`: equivalent: a transfer in with no other half
  finds none (`s.get(Transaction, None)` is None) and is passed over.
- `moolakata.ui.accounts.x__check__mutmut_180`: equivalent: `has` is empty for a wallet there,
  so `=` is `|=` (every-test function).
- `moolakata.ui.accounts.x__account_update__mutmut_81`, `_86`: equivalent: the write's own
  stamp (`mapping._touch`) counts `updatedAt` set to None as a change, so the version moves and
  the stamp is set to the moment as with `now`, a stopped clock's included (the new
  stopped-clock test passes under both).
- `moolakata.ui.prices.x_apply_egress__mutmut_23`: equivalent: `XXXX` names no host, as `""`
  doesn't.
- `moolakata.ui.rules.x__out__mutmut_3`: equivalent: a rule with no account finds none
  (`s.get(Account, None)` is None).
- `moolakata.ui.taxes.x__filing_update__mutmut_65`: equivalent: `min` passes over NULLs.
- `moolakata.ui.taxes.x__dep_create__mutmut_30`: equivalent: `by` names who removed an account
  row, and a new dependent has none to remove.
- `moolakata.ui.transactions.x_shape__mutmut_54`, `_74`: equivalent: the rows read are kept by
  their own transaction's id and looked up only for the rows shaped (every-test function).
- `moolakata.ui.transactions.x__picks_dropped__mutmut_14`, `_16`: equivalent: SQLAlchemy joins
  `Lot` on LotPick's one foreign key to it, the condition written out.

Still left:
- `moolakata.ui.taxes.x__from_last_year__mutmut_42` (`continue` → `break`): the existing
  `test_taxbooks.py::test_a_joint_book_copies_each_filers_last_year_once_their_live_rows_only`
  (the test map's, and the round's catcher) kills it in the scratch trial every time, a shared
  account being first in the second book copied, but it survived the closing run and this
  batch's proof (`48916272420`) with that test in the job's files; the cause wasn't found.

Bug:
- `moolakata.ui.taxes.x__make_book__mutmut_105`: bug: a new book made from last year is
  stamped twice in its one save: `_from_last_year`, in the same save, sets `copyPending`, and
  that write's stamp (`mapping._touch`) reads the clock afresh, so `updatedAt` is a later
  instant than `createdAt` (#841 item 1: one save, one instant). Test:
  `test_taxbooks.py::test_a_new_book_is_made_and_stamped_in_one_moment` (xfail strict). The
  change survives because the second stamp overwrites the first.

Proof: `pguerrant/MoolaKata:48916272420` (success, with batch 6 and batch 2's two): 10 names of
this batch, killed 9, survived `from_last_year_42` (still left).

Doubts:
- The bug's cause looks to be `store/mapping.py`'s `_touch` reading `_now()` itself rather
  than the save's moment: if so it touches every record a save writes twice, not only tax
  books (store area, not this lane's).
- `from_last_year_42` above: a local pass/fail that CI doesn't reproduce; worth a look with the
  job's own log (`mutation-taxes`, `ui/taxes.py`) before the area PR.

## Batch 6

Files: `web/server/tests/test_bitcoin_transfers.py`, `test_transactions_closed_account.py`,
`test_transactions_guards.py`, `test_transactions_splits.py`,
`test_transactions_transfer_lots.py`. Commit e8392f8a.

Counts (34): killed 15, killed (local) 2, standing 4, queued 13, bug 0, still left 0.

Killed (proof below): `ui.transactions.x_delete_txn__mutmut_121`, `_122` (a pair's send
deleted frees its receipt to pair again at once), `x__stays_given__mutmut_3` (money in given
in a budget may come down to exactly 1.00), `_32` (each given transaction of one save stays
money in), `x__txn_update__mutmut_116` (a move out's count is checked only when its kind,
count or day changes: its memo edited after what it moved was deleted saves), `_117`, `_118`
(contracts moved in turned to moved out are held to what the account holds),
`x__split_create__mutmut_10`, `_12`–`_15`, `_18`, `_21`, `_29` (a save's parts keep the order
they were sent in, the opposite of their ids').

Killed (local), proof pending: memory (every-test functions; the scratch trial showed each
killed): `ui.transactions.x__parts_add_up__mutmut_27` (spending paid back whole may be split
into parts not marked themselves; one marked beside it is refused),
`x__within_open__mutmut_21` (each transaction of one save is held to its account's closing).

Standing (filter: read only in the save's own session, `db.tx(user=…)`, whose views read live
records only):
- `moolakata.ui.transactions.x_delete_txn__mutmut_83` (`Transaction.deleted`, an assignment's
  legs).
- `moolakata.ui.transactions.x__parts_add_up__mutmut_11` (`Split.deleted`) — every-test function.
- `moolakata.ui.transactions.x__lots_of__mutmut_10` (`Lot.deleted`; `_txn_current`, the save's).
- `moolakata.ui.transactions.x__picks_fit__mutmut_11` (`LotPick.deleted`).

Queued:
- `moolakata.ui.transactions.x_delete_txn__mutmut_35`: equivalent: an action already deleted is
  the one `_action_delete` marked before deleting its transactions, by the same person in the
  same save; marking it again only reads the clock again, as each mark of the save already
  does (see batch 5's bug).
- `moolakata.ui.transactions.x_delete_txn__mutmut_117`: equivalent: every pair that matches is
  proposed when its side is made or comes to match (`_match`, the wallet's read), so proposing
  again after deleting another kind of trade finds none.
- `moolakata.ui.transactions.x__deductible_fits__mutmut_26`: equivalent: `not_of_kind` refuses
  any value sent but None, `""` and `[]`, so `False` is refused as `True` is (every-test).
- `moolakata.ui.transactions.x__txn_create__mutmut_44`: remove: an adjustment's memo is
  required (refused blank), so `t.memo or ""` never reads its `""` (every-test function).
- `moolakata.ui.transactions.x__stays_given__mutmut_6`: equivalent: `expire=None` is false as
  False is.
- `moolakata.ui.transactions.x__stays_given__mutmut_9`, `_13`: equivalent: expiring the save's
  records after the check only reads them again inside the same transaction (the reserves'
  and the guards' tests pass under both in the scratch trial).
- `moolakata.ui.transactions.x__stays_given__mutmut_10`, `_11`, `_12`: equivalent: unread text
  (an `as_server` reason, note 4).
- `moolakata.ui.transactions.x__split_create__mutmut_19`, `_22`: equivalent: a part's position
  is read only for its order among the transaction's parts, which positions 1, 2, … or 0, 2, …
  keep; the API never shows it.
- `moolakata.ui.wallets.x_current__mutmut_3`: equivalent: an account of another type has no
  wallet keys (they are refused at `walletKeys` for it), so `keys_of` finds none (every-test).

Proof: `pguerrant/MoolaKata:48916272420` (success, with batch 5): 15 names of this batch,
killed 15. Left out: the every-test `_parts_add_up_27`, `_within_open_21` (note 38).

Doubts: none.

## Proof pending: memory

Every-test functions, counted killed (local) from the scratch trial and left out of the proofs
(notes 28, 38): `moolakata.ledger.reconcile.x_mismatch__mutmut_1` (batch 1),
`moolakata.taxes.closed.x_closing_books__mutmut_15`, `x__moves_gains__mutmut_20` (batch 4),
`moolakata.ui.transactions.x__parts_add_up__mutmut_27`, `x__within_open__mutmut_21` (batch 6).
