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
