# Lane 28 progress

Split off lane 23 on Dec 8 (its head 49a851e4): batches 19 to 25 (`ui/transactions.py`, `taxes/dependents.py`, `taxes/panels.py`). Lane 23's own batches and progress stay on `h1-29-lane-23`.

## Batch 19

`ui/transactions.py`, 37 survivors in 14 functions. Note 25: every batch function's code is the same at 849031dd and MojoKata main 45edfe7c (only `_txn_create`, `_txn_update` and the new `_stays_given` changed, none of them in this batch). Stale: rerun: none.

Files: new `web/server/tests/test_transactions_guards.py`, `test_transactions_refusals.py`, `test_transactions_reinvestments.py`, `test_transactions_share_pairs.py`.

Counts: killed 18, standing 4, queued 14, bug 1, still left 0 (37).

Killed (scratch-copy trial: all 18 killed; unchanged copy passes, broken copy fails):
- `_change` 224, 227–233: the income row follows amount, date and dividend type each changed alone; a memo change leaves it alone (no question about its own reconciled period).
- `_instrument` 23: the 32-character limit counts the symbol as kept, in capitals (`"ß" * 17` refused, `* 16` kept as `"SS" * 16`).
- `_within_loan` 29: 50 cents in before a loan's start is refused in a payment's words.
- Second guards (note 22), tested directly: `_make` 6, 10 (the save's `may_create` asks for write first; `_make` refuses a reader itself, 403 share-read-only); `_match` 1 (callers never hand it a deleted row; it never pairs one); `_set_left_out` 71, 72, 73 (`was` is read from live rows; asked anyway, it never flips a leave-out already as asked).
- `_picks_dropped` 29, 31: a sale with no method of its own is named by its account's (hand-made sale, lotMethod NULL), plus the shape line below (note 3).

Standing:
- `x__picks_dropped__mutmut_7`, `x__picks_dropped__mutmut_8`: standing: filter (`Lot.deleted`, `LotPick.deleted` in the save's user session; Lot and LotPick are child views of live rows).
- `x_delete_txn__mutmut_74`: standing: filter (`Transaction.deleted`, save's user session; delete_txn's callers are all saves).
- `x__lots_of__mutmut_7`: standing: filter (`Lot.deleted`, save's user session).

Queued:
- `x__check__mutmut_163`: equivalent: a quantity of 0 is refused as trade-incomplete by `not body.quantity` above, so `<= 0` never sees it.
- `x__write_lots__mutmut_18`, `x__write_lots__mutmut_21`: equivalent: `zip(strict=None)` and `zip()` are `strict=False`.
- `x__picks_dropped__mutmut_12`: equivalent: LotPick has one foreign key to Lot, so the join's inferred on-clause is the one written.
- `x__make__mutmut_132`, `x__make__mutmut_134`: equivalent: a new transaction has no tag links, so `set_on`'s owner (reading current links) and `by` (taking links off) touch nothing.
- `x__change__mutmut_88`, `x_delete_txn__mutmut_36`, `x_delete_txn__mutmut_85`, `x__reconciled__mutmut_3`, `x__txn_current__mutmut_3`: equivalent: `s.get(X, None)` answers None, as the guard does.
- `x__set_left_out__mutmut_38`: equivalent: the caller always reads the transaction's account (write to make it, read to change it), so the viewer filter of `budgets.members` never drops it.
- `x__parts_add_up__mutmut_21`: equivalent: parts are non-empty there, so the sum is a Decimal either way.
- `x__within_loan__mutmut_28`: equivalent: an amount of 0 returned above, so `>= 0` never sees it.
- (beside killed `_picks_dropped` 29, 31) shape: every sale carries its own lotMethod (made, changed to a sale, imported, a gift's), so `or account.lotMethod` and the Account read behind it are reached only by a hand-made row.

Bug:
- `x__match__mutmut_2`: bug: shares moved: the side left by a deleted proposed pair isn't proposed with another transfer that matches it (S1.7.1) until another shares transfer is made or a file imported; the change only shows it by proposing at any trade. Test `test_the_side_left_by_a_deleted_pair_is_proposed_with_another_that_matches` (xfail strict) in `test_transactions_share_pairs.py`.

Proof: `pguerrant/MoolaKata:48239375103`: killed 18 (every one counted killed), survived 14, not run 5 (`_write_lots` 21, `_picks_dropped` 12, 7, 8, `_match` 2: none counted killed, so nothing waits on them).

Doubts for the coordinator:
- `_match` 2 as `bug:`: the mutant's only visible difference is an earlier proposal of a pair S1.7.1 says is proposed, so I didn't pin the gap; the xfail states the right answer. If the owner reads "proposed" as "at the next transfer or import", it is `equivalent:` instead.
- `_match` 1 counted killed as a second guard (the save's editable refuses a deleted row first), no `remove:` line.

## Batch 20

`ui/transactions.py`, 40 survivors in 5 functions. Note 25: `_txn_delete`, `_income_of`, `_reinvestment_half` and `_reinvested` are the same at 849031dd and MojoKata main 45edfe7c (the branch has main merged); `_txn_update` changed (it now calls `options.moved` and `_stays_given`), so its 7 are stale.

Stale: rerun (7, counted neither way): `x__txn_update__mutmut_61`, `_87`, `_88`, `_89`, `_153`, `_154`, `_155`.

Files: `web/server/tests/test_transactions_reinvestments.py`, `test_transactions_guards.py`, `test_transactions_share_pairs.py` (batch 19's xfail reason now cites #848).

Counts: killed 24, standing 1, queued 8, bug 0, still left 0 (33; 40 with the 7 stale).

Killed (scratch-copy trial: all 24 killed; unchanged copy passes, broken copies fail):
- `_reinvested` 53, 54, 55, 56, 57, 64, 65, 66, 67, 68: the income row is made with the buy's payee, payeeRaw, memo and cleared mark, createdById its maker (note 13a).
- `_reinvested` 44, 45: a sweep's (class `cash`) reinvested income is interest.
- `_reinvested` 18, 19, 22, 30, 31, 32: a reinvestment of 0.01 in is refused at amount in its words; one of 0.00 is kept with a 0.00 dividend.
- `_reinvested` 13, 81, 17: with the income row in a finished reconciliation, changing the buy's amount, or retyping it as a buy, asks `reconciled-period` (`_reconciled` reads `ctx` only for a reconciled row, which is why these survived); confirmed, the row is deleted with deletedById the changer.
- Second guards (note 22), tested directly with hand-made rows in a user and an unscoped session: `_reinvestment_half` 7, 8 (an income row whose buy is deleted has no other half), 13 (a row naming a trade that is no reinvestment is not its half).

Standing:
- `x__income_of__mutmut_5`: standing: filter (`Transaction.deleted`, save's user session; `_income_of`'s callers, `_reinvested` and `_reinvestment_half` from `_txn_delete`, pass `ctx.s`).

Queued:
- `x__txn_delete__mutmut_22`: equivalent: `held` is read only for a lot not in `gone`, and on a delete `gone` is every live lot of the trade, the same lots the picks are joined on.
- `x__reinvested__mutmut_35`: equivalent: a reinvestment always has its instrument (trade-incomplete refuses one without), and `s.get(X, None)` answers None anyway.
- `x__reinvested__mutmut_58`, `_59`, `_60`, `_76`, `_77`, `_79`: remove: dead stores: a new income row's date, kind and amount are set again below, before its first flush, so the constructor's values are never written.

Proof: `pguerrant/MoolaKata:48256517836` (the 33 names less the 7 stale ones, whose names now point at other changes): killed 24 (every one counted killed), survived 8 (the queued ones), not run 1 (`_income_of` 5, standing: filter).

Doubts for the coordinator:
- `_reinvested` 18 pinned as the code states: a 0.00 reinvestment is kept (the comment refuses only "income below none"), though the words say "a negative amount". If the owner wants 0.00 refused, the test's second half becomes an xfail.
- Note 16c (a money market FUND's reinvested income is an ordinary dividend) is not what the code or S2.5 say: `_reinvested` makes class `money-market` (a fund: the importer gives that class only to a fund so named) interest, and lane 23's `test_accounts.py` pins SWVXX as interest. No survivor of this batch touches it; I pinned only `cash` (a sweep) as interest. If 16c stands, it needs its issue and an xfail in the area PR.

## Batch 21

`ui/transactions.py`, 13 survivors in 5 functions. Note 25: `_reinvested_with`, `_pick_checked`, `_picks_fit`, `_pick_create` and `lot_choices` are the same at 849031dd and MojoKata main 45edfe7c. Stale: rerun: none.

Files: `web/server/tests/test_transactions_guards.py`, `test_transactions_reinvestments.py`.

Counts: killed 7, standing 1, queued 5, bug 0, still left 0 (13).

Killed (scratch-copy trial: all 7 killed; unchanged copy passes, broken copy fails):
- `_reinvested_with` 8, 13, 17, 20, 23, 25: an income row whose reinvestment is deleted (made by hand) reads "This came with the reinvestment: change that, and this changes with it.", naming neither holding nor day; plus the shape line below (note 3).
- `_pick_checked` 13, second guard (note 22), tested directly: the save answers a pick of an unknown or gone lot with 404 not-found first; `_pick_checked` itself refuses it at lotId, lot-unknown, in its words.

Standing:
- `x__picks_fit__mutmut_7`: standing: filter (`LotPick.deleted`, save's user session; LotPick is a child view of live rows, as batch 19's `_picks_dropped` 8).

Queued:
- (beside killed `_reinvested_with`) shape: an income row lives only while its reinvestment does (deleting either deletes both, retyping drops the row) and a reinvestment always has its instrument, so `buy is not None` and `buy.instrumentId` are false only for a hand-made row.
- `x__picks_fit__mutmut_14`: equivalent: an empty sum is 0 either way and compares the same; a non-empty one is a Decimal either way.
- `x__picks_fit__mutmut_20`: remove: a sale always has its quantity (trade-incomplete refuses none or 0), so `or 0` is never reached.
- `x__pick_create__mutmut_15`: equivalent: LotPick's `createdAt` default is `clock.now()`, the same reading.
- `x_lot_choices__mutmut_13`: equivalent: `Lot.transactionId` is NOT NULL, and replay reads a lot only through its transaction (`lots_by_txn` over the transactions given), so keeping the lots of trades left out changes nothing.
- `x_lot_choices__mutmut_28`: equivalent: replay's `open` drops every lot of no shares (`lots.py`, `out.open = [lot for lot in out.open if lot.quantity]`), so no open lot has 0.

Walk test (coordinator, not a survivor): `test_a_money_market_funds_reinvested_income_is_an_ordinary_dividend` in `test_transactions_reinvestments.py`, `xfail(strict=True, reason="walk: a money market fund's reinvested income is an ordinary dividend (#842)")`, beside batch 20's sweep test; it fails today on `interest`. Batch 20's 0.00 ruling: kept, as pinned.

Proof: `pguerrant/MoolaKata:48265226725` FAILED as a run, not on outcomes: job "stats 12 of 12" stopped in `web/dev.sh setup` with `curl: (22) ... error: 403` (a pinned tool's download refused), so plan and mutate were skipped and all 13 names are missing. Per the brief I stopped: no second run. The 7 kills rest on the scratch-copy trial until a proof is rerun (same names, `docs/relay/batch-21.names`).

Doubts for the coordinator: the failed proof above (rerun once the download host answers).
