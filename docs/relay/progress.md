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
