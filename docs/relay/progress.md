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

Proof: `pguerrant/MoolaKata:48265226725` (attempt 2; attempt 1 stopped in one stats job's setup on a 403 download, and the coordinator reran its failed jobs): killed 7 (every one counted killed), survived 6 (the standing and queued ones).

Doubts for the coordinator: none.

## Batch 22

`taxes/dependents.py` and `taxes/panels.py`, 37 survivors in 14 functions, from the re-run of the stale modules at 849031dd. Note 25: both modules are the same at 849031dd, MojoKata main 45edfe7c and the branch's head. Stale: rerun: none.

Files: `web/server/tests/test_tax_dependents_rules.py`; new `test_taxes_panels_reviews.py` and `test_taxes_panels_figures.py` (they import lane 23's helpers `db`, `_user`, `_acct`, `_book`, `_txn` from `test_taxpanels_savings.py` and `jane`, `short_sale` from `test_taxpanels_sales.py`, adding nothing to those files).

Counts: killed 22, standing 0, queued 12, bug 3, still left 0 (37).

Killed (scratch-copy trial: all 22 killed, each also with the xfail test left out; unchanged copy passes, broken copy fails):
- `listed` 85: a joint book's children and grandchildren are listed oldest first (bea, dan, Cal), not by name (S10.10.7).
- `form_8949` 27: another short sale in Alpha, read before Beta, flags Beta's short-sale loss (the short sales of every counted account, not the last read's).
- `_option_reviews` 46, 49: an option's own opening is the opening in its own account on the day bought; the same option opened that day in an account not counted, and a close of it that day in its own, are not, so its opening is never its match, in both row orders (`reverse_unordered_selects`, note 16a).
- `_option_reviews` 93, 94: shares bought back through a put assigned within 30 days of a loss are flagged `through-option` (only a call exercised was tested).
- `_option_reviews` 124: a put assigned the day a short opened (before two calls sold its shares and shorted 100 more) is not the option that opened it: the put written again near the cover is flagged `option`.
- `_option_reviews` 133: a call on XYZ assigned that day in another account is not the short's own option.
- `_short_reviews` 12: a spouse's account with no short sale leaves the book's short sales near the loss (form_8949 with the spouse's account).
- `_short_reviews` 30, 32: the review names the other short sale nearest the cover (7 days after, not 29 before).
- `_cover_reviews` 36, 48: two loss sales near a cover are two reviews, each carrying its own row.
- `_own_transfer_fee` 8, 9: a sale is a transfer's network fee only when its fitId marks it one; another sale naming a transfer, no sale and an unknown one are none (direct, hand-made rows), plus the shape line below (note 3).
- `roth_allowed` 13: 3,990.50 in the phase-out is raised to 4,000, never rounded to the nearest $10.
- `loans_panel` 41, 42: a purchase's points on a mortgage secured by its home with no value typed for PMI are read from its own loan's terms (the existing test stubs `terms_of`).
- `residences` 37: a home sold with no residence periods is passed over, never the end of the list, in both row orders.
- `_and` 9, 10, 14: "a, b, c, and d".

Queued:
- `x__in_order__mutmut_4`, `_5`, `_6`, `_7`: equivalent: anyone not a descendant is sorted only against others not descendants (the key before it parts them), so the four constants are the same in every key they meet.
- `x_form_8949__mutmut_132`: equivalent: a lot at exactly its basis adds 0 to its sale's loss, and a stored wash sale's sale always has a lot at a loss (`washes.py` takes only those), so no loss read differs.
- `x__own_transfer_fee__mutmut_3`: equivalent: `s.get(Transaction, None)` answers None, as the guard does.
- `x__own_transfer_fee__mutmut_14`: equivalent: differs only for a fitId equal to the tool's placeholder "XXXX" (note 13b).
- (beside killed `_own_transfer_fee` 8, 9) shape: every 8949 row it is asked about has its sale, and the only sales naming a transaction with a transfer are a fee's (bitcoin sync); others name an assignment or exercise, which has none.
- `x__option_reviews__mutmut_134`: equivalent: the sale's own trade is of its instrument, and a sell that day of another stock is reached only through an option on another underlying, which `options_on([inst.id])` never offers (an adjusted contract on XYZ delivering only another stock is the one exception, and adjustment moves the underlying with the deliverable).
- `x_retirement__mutmut_205`: equivalent: `amounts` is empty there (only the HSA branch, exclusive of it, adds), so `=` and `+=` give the same list.
- `x_retirement__mutmut_309`, `xǁIssueǁ__post_init____mutmut_7`: remove: the `if amounts else note` / `if w.amounts else shown`: the API's `SaidText` sends a Said naming no amount as its text, and the export's `plain()` writes it the same, so a Said with no amounts is never seen apart from the str.
- `x_deductions__mutmut_85`: equivalent: every amount's transaction is one of the year's counted rows (`by_id`; a loan payment counted only in the year, from its own account's rows) or None, so receipt links of other transactions are never asked about.

Bug:
- `x__option_reviews__mutmut_117`, `x__option_reviews__mutmut_119`: bug: a short sale's loss covered through a call exercised is flagged `through-option` with its own cover as the replacement (S3.8.2, S3.8.5.4, S3.8.5.5: the cover closes it, and the option whose end made it is the trade itself). Shown in the real flow too (a call assigned with none held, then a call bought and exercised: the panel's review names the cover's own day). Because the through-option check finds the cover first, the `Transaction.id == r.saleId` half of the short branch is never reached, which is why these survive. Test `test_a_short_covered_through_a_call_exercised_is_not_its_own_replacement` (xfail strict, its reason citing #854 from batch 23) in `test_taxes_panels_reviews.py`; once fixed, it also pins the `made` clause (the call bought within 30 days stays the trade's own).
- `x_roth_allowed__mutmut_1`: bug: a limit not a multiple of $10 is raised past itself (7,505 allows 7,510 at and just inside the phase-out's start); IRS worksheet 2-2 never allows more than the limit, as the change (`<=`) does at the start (#855; moved from `equivalent:` in batch 23). Test `test_a_roth_iras_amount_allowed_never_exceeds_its_limit` (xfail strict) in `test_taxes_panels_figures.py`, written in batch 23.

Proof: `pguerrant/MoolaKata:48275426299`: killed 22 (every one counted killed), survived 15 (the queued and bug ones).

Doubts for the coordinator:
- (Settled: `bug:`, #855.) `roth_allowed` 1 as `equivalent:` holds for every shipped limit; an admin's correction to a limit not a multiple of $10 would differ, and there IRS worksheet 2-2 (line 3: zero or less, the full amount) agrees with the change (`<=`), not the code (which raises the whole limit to the next $10, past it). If the owner wants that pinned, it is a `bug:` with an xfail at `limit=7505`.
- Lane 23's existing `test_a_short_sales_review_names_the_nearest_other_and_only_a_loss_is_flagged` has its nearest other short sale also the earliest, which is why `_short_reviews` 30 and 32 survived; mine adds the case where they differ.
- The two API tests (`form_8949` 27, `_short_reviews` 12) take about 1.5 s each on the shared machine, as lane 23's panel tests do; everything else writes rows straight into the store.

## Batch 23

`taxes/panels.py`, 9 survivors in 3 functions, from the re-run of the stale modules at 849031dd. Note 25: the module is the same at 849031dd, MojoKata main 45edfe7c and the branch's head. Stale: rerun: none.

Files: new `web/server/tests/test_taxes_panels_issues.py`; `test_taxes_panels_reviews.py`, `test_taxes_panels_figures.py`. Outside the counts, from the coordinator: the short-cover xfail's reason cites #854; `test_a_roth_iras_amount_allowed_never_exceeds_its_limit` (xfail strict, #855) in `test_taxes_panels_figures.py`, with batch 22's `roth_allowed` 1 moved to `bug:` there (batch 22's counts now queued 12, bug 3).

Counts: killed 7, standing 0, queued 2, bug 0, still left 0 (9).

Killed (scratch-copy trial: all 7 killed; unchanged copy passes, broken copy fails):
- `issues` 75, 76, 77: an option still held whose expiry falls in the book's year, its first and last days included, and before today is listed `option-unresolved`; one expiring today, or the year before or after, is not (direct `issues`, rows written into the store, clock fixed at Dec 31 and Jan 5).
- `_marriage_days` 12, 14, 26, 27: the days in the year a marriage between the two users began, Jan 1 and Dec 31 included (Ann and Bob married again on Dec 31); Bob's marriage to Cat (Bob its person1) adds no day (direct test of the helper, notes 2 and 3), plus the line below.

Queued:
- `x_issues__mutmut_274`: equivalent: a transfer-in with no transferId reads `s.get(Transaction, None)`, which answers None (with an SAWarning nothing reads), and `oa is not None` passes it over, so no issue differs.
- `x_differs_from_filed__mutmut_21`: equivalent: `off` is non-empty there (returned above when empty), so the sum is a Decimal either way.
- (beside killed `_marriage_days` 12, 14, 26, 27) equivalent through `spouse_accounts`: it tries the year's first and last days anyway, and any day a confirmed marriage of the two holds in the year is the first or its own start, so a start on Jan 1 or Dec 31, or another marriage's day added, never changes who is a spouse; only the helper's own answer differs.

Proof: `pguerrant/MoolaKata:48285219898`: killed 7 (every one counted killed), survived 2 (the queued ones).

Doubts for the coordinator:
- `_marriage_days` 12, 14, 26, 27 are counted killed by a direct test of the helper's docstring rule (notes 2, 3); through its one caller no answer differs, so the line beside them is `equivalent:` rather than `remove:` or `shape:`: nothing in it is removable without the helper stating less than its docstring.
- `issues` 77 pins that an option expiring today is not yet listed (it may still be exercised that day); if the owner wants it listed on its expiry day, the test's first case becomes an xfail.

## Batch 24

`ui/transactions.py`, 6 survivors in 3 functions (the staged 6 of the fresh run, dongryphon 47448452646, at 849031dd). Note 25: `shape`, `_picks_dropped` and `_live_lots` are the same at 849031dd, MojoKata main 45edfe7c and the branch's head (#800 changed only `_txn_create`, `_txn_update` and the new `_stays_given`). Stale: rerun: none.

Files: new `web/server/tests/test_transactions_picks.py` (imports `donate`, `org` from `test_giving.py` and `lots_on`, `save_picks`, `trade` from `test_taxpanels.py`, adding nothing to them).

Counts: killed 2, standing 1, queued 3, bug 0, still left 0 (6).

Killed (scratch-copy trial: both killed; unchanged copy passes, broken copy fails):
- `shape` 46: a gift of shares from a lot (S9.6) takes the lot by a pick of its own, but its transfer-out lists no picks; only a sale does (real flow: buy, sell with picks, donate from a lot).
- `shape` 43: a sale's picks are listed in the order made (by id), the later lot picked first, in both row orders (`reverse_unordered_selects`, note 16a).

Standing:
- `x_shape__mutmut_47`: standing: filter (`LotPick.deleted`; every caller of `shape` passes the reader's user session, `db.read(user=)` / `db.tx(user=)` or a save's `ctx.s`; LotPick is a child view of live rows, as batch 19's `_picks_dropped` 8).

Queued:
- `x__picks_dropped__mutmut_10`: equivalent: LotPick has one foreign key to Lot, so the join's inferred on-clause is the one written (as batch 19's `_picks_dropped` 12).
- `x__live_lots__mutmut_4`, `x__live_lots__mutmut_6`: equivalent: every record table is stored by id (`sqlite_with_rowid=False`), and SQLite's sort leaves a tie in the order scanned (`reverse_unordered_selects` doesn't touch a query with ORDER BY), so a trade's lots of one day come by id with or without `Lot.id` (tried with four same-day lots stored in an unscoped and read in a user session, both pragma settings: unchanged). `order_by(x, None)` drops the None. `test_a_trades_live_lots_come_oldest_first_then_in_the_order_made` pins the order the code states (note 16a) all the same.

Proof: `pguerrant/MoolaKata:48291834453`: killed 2 (every one counted killed), survived 1 (`shape` 47, standing: filter), not run 3 (`_picks_dropped` 10, `_live_lots` 4, 6: none counted killed, so nothing waits on them).

Doubts for the coordinator:
- `shape` 46 pins that a gift's transfer-out lists no picks, as the code states (`picks` is "a sale's lots, picked"; the dialog edits a sale's picks, and a gift's lot is the gift's). If the owner wants a gift's lot shown on its transaction, the test's `("transfer-out", [])` becomes an xfail.
- `_live_lots` 4, 6 are `equivalent:` only because of how SQLite stores and sorts records; the code states the tie-break, so I kept the test that pins the order even though it kills neither.

## Batch 25

`ui/transactions.py`, 12 survivors in 5 functions (the 12 the rest round left unrun on memory, run alone at 1 worker, dongryphon 47482382740, all survived). Note 25: `shape`, `_fixed_by_action`, `_live_lots`, `_parts_add_up` and `_within_loan` are the same at 849031dd, MojoKata main 45edfe7c (fetched now, still main's head) and the branch's head (#800 added only an import line and lines in `_txn_create`, `_txn_update` and the new `_stays_given`, so the batch's lines sit 1 to 4 lower). Stale: rerun: none.

Files: new `web/server/tests/test_transactions_splits.py` (imports `in_both_orders` from `test_transactions_picks.py`, adding nothing to it); `test_transactions_refusals.py`.

Counts: killed 3, standing 4, queued 5, bug 0, still left 0 (12).

Killed (scratch-copy trial: all 3 killed, each by its own test alone; unchanged copy passes, broken copy fails):
- `shape` 24: a split's parts are listed in the order made (by id), each under its own transaction, in both row orders (`reverse_unordered_selects`, note 16a: `order_by(None)` drops the ORDER BY, so the pragma turns the parts round).
- `_within_loan` 8, 13: second guard (note 22), tested with a hand-made row: terms are saved only for a loan account (`_loan_account`) and an account keeps its type (`type-fixed`), so a checking account never has a Loan row; given one by hand, money dated before its start is still kept, since the account's type is asked first.

Standing:
- `x_shape__mutmut_28`: standing: filter (`Split.deleted`; every caller of `shape` passes the reader's user session, as batch 24's `shape` 47; Split is a child view of live rows).
- `x_shape__mutmut_77`: standing: filter (`Lot.deleted`, the same sessions; Lot is a child view of live rows).
- `x__live_lots__mutmut_10`: standing: filter (`Lot.deleted`; its callers `_write_lots`, `_change`, `_basis_moved_in` and `_txn_delete` all pass the save's `ctx.s`).
- `x__parts_add_up__mutmut_7`: standing: filter (`Split.deleted`, the save's `ctx.s`).

Queued:
- `x_shape__mutmut_27`: equivalent: without `transactionId IN ids_` the read also takes other transactions' live parts, but the answer looks parts up only by its own rows' ids (`splits.get(t.id, [])`), so no answer differs (tried: the splits test passes on it).
- `x_shape__mutmut_104`, `x_shape__mutmut_106`: equivalent: `other_acct.get(id, None)` and `.get(id)` give None where `""` was given, and `accounts.get(None)` answers None as `accounts.get("")` does (no account's id is either).
- `x_shape__mutmut_107`: equivalent: differs only for an account id equal to the tool's placeholder "XXXX" (note 13b).
- `x__fixed_by_action__mutmut_11`: equivalent: `s.get(Transaction, None)` answers None (with an SAWarning nothing reads), as the guard does.

Proof: `pguerrant/MoolaKata:48301292033`, the 3 killed names only (the 9 standing and queued ones need none: the round's records show them surviving, note 20; leaving `shape`'s others out kept the job small after their memory stop): killed 3 (every one counted killed). No memory stop, so nothing is pending.

Doubts for the coordinator:
- `_within_loan` 8, 13 counted killed as a second guard (note 22) with no `remove:` line beside them: `is_loan(a.type)` restates that only a loan account has terms, and `a is not None` that a save's own account is always read.
- `shape` 27 is `equivalent:` though it reads every live part the reader sees on each listing; if the owner counts reading more than answered as a fault (cost, not output), it is `remove:`-like cleanup the code already has right, so nothing to change.
