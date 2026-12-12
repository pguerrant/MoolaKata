# Lane 30 progress (gifts)

## Batch 1

Files: `web/server/tests/test_gifts.py`.

Counts: killed 15, standing 0, queued 22, bug 0, still left 0 (37).

Killed: `former_of` 13; `_in_order` 15, 26; `wedding_of` 6; `date_in` 15, 43, 64; `next_date` 12;
`receivers_of_gifts` 10, 11; `direct_label` 24, 28, 31, 32, 33.

Queued:
- `x_former_of__mutmut_15`, `_17`: equivalent: `.join(Person)` with no on-clause takes the one foreign key, GiftPlanReceiver.personId → Person.id: the same join.
- `x_former_of__mutmut_31`, `_32`: equivalent: unread text (the `unscoped=` reason).
- `x__in_order__mutmut_18`, `_19`: equivalent: unread text (the `unscoped=` reason).
- `x__in_order__mutmut_30`: equivalent: every row's first key is the same constant when not a couple, so the order differs only against `key.get`'s fallback, which is never used (below).
- `x__in_order__mutmut_37`, `_39`, `_40`, `_41`: remove: `key.get(p, (True, "", p))`'s fallback: every receiver id is a Person row (foreign key) and the read is unscoped, so `key[p]` always holds (41 is also the XXXX placeholder).
- `x_marriage_of__mutmut_2`, `_4`: equivalent: `live_relationships(s, None)` reads every live relationship, and the loop keeps only the pair's own: the same answer.
- `x_date_in__mutmut_38`: equivalent: `receivers[:3]` of a list of exactly two (the `len == 2` beside it) is `[:2]`.
- `x_next_date__mutmut_14`: equivalent: only a custom plan has a year (the save refuses one on another kind); for any other kind a year in the row gives the same None, since its date in the year is already None or found.
- `x_next_date__mutmut_18`: equivalent: a custom plan begun this year has a date this year or next, found by the loop, so `year == today.year` never reaches the line.
- `x_next_date__mutmut_19`: equivalent: a custom plan's date (`date_in`'s last branch) reads no session.
- `x_occasion_label__mutmut_9`: remove: `gp.name or ""`: a custom plan's name is required at Save (note 7).
- `x__and__mutmut_4`: equivalent: joining at most one name uses no separator.
- `x_named__mutmut_19`, `_20`: equivalent: unread text (the `unscoped=` reason).
- `x_direct_label__mutmut_21`: remove: `g.occasionName or ""`: a custom occasion's name is required at Save (occasion-invalid; note 7).

Proof: `pguerrant/MoolaKata:48891898157`: killed 15, survived 22 (the 22 queued), as counted.

Tests: the past-plan and wedding-date tests through the API; `date_in` 15 and `direct_label` 24/28/31-33 are second guards (note 22), tested with hand-made rows (a birthday month without its day; a stored holiday not shipped).

Doubts: none.

## Batch 2

Files: `web/server/tests/test_gifts.py`.

Counts: killed 24, standing 1, queued 7, bug 0, still left 0 (32).

Killed: `title` 2, 4, 5, 7, 8, 10, 11, 13; `upcoming` 6, 41, 43, 80, 88; `spending` 30, 34, 53, 55,
56, 57, 58, 75, 90, 159, 165.

Standing:
- `x_spending__mutmut_76`: standing: filter: a deleted account's 529 is already out of the user's session (EducationPlan is seen through its account, and a deleted account isn't); `test_a_deleted_529s_contributions_are_no_gift` states the rule.

Queued:
- `x_upcoming__mutmut_22`: equivalent: the loop keeps only `g.planId == x.id`, so reading every gift first gives the same.
- `x_upcoming__mutmut_52`, `_53`: equivalent: an idea has no year, refused by the database too (`ck_Gift_year`), so `g.occasionYear == year` already leaves it out: no row can tell the status check apart.
- `x_spending__mutmut_46`: equivalent: `plans.get(None)` is None.
- `x_spending__mutmut_66`: equivalent: `money` is empty and `_cash_given` names each person once, so `+=` and `=` agree.
- `x_spending__mutmut_78`, `_80`: equivalent: `.join(Account)` takes the one foreign key, EducationPlan.accountId → Account.id.

Also (counted killed above): `x_upcoming__mutmut_6` is killed by a direct test (a linked reader has no upcoming occasions, S7.7.3); remove: `x.gives` in `upcoming`: its callers (alerts, the badge, `/gifts/upcoming`) are local users, who read only plans they give in (note 3).

Tests: records made a second apart where the order they are read in matters (Gift and EducationPlan sort by createdAt, then id).

Proof: `pguerrant/MoolaKata:48898677432`, one run for batches 2 to 7 (their names together): this batch's 24 killed and 8 survived (the standing and queued ones), as counted.

Doubts: batches 2 to 7 were proved in one run, their names together, in place of six runs one after another; each name's outcome is its own.

## Batch 3

Files: `web/server/tests/test_gifts.py`.

Counts: killed 37, standing 0, queued 6, bug 0, still left 0 (43).

Killed: `delete_person` 15, 21-30, 32, 34, 35, 36, 48, 89, 90, 94, 95, 101, 103; `_said` 4, 6;
`_paid` 11, 12, 37; `_gift_out` 25, 28, 34, 36, 38, 94, 99, 101; `_record` 21, 26.

Queued:
- `x_delete_person__mutmut_77`, `_78`: equivalent: unread text (the `unscoped=` reason).
- `x__gift_out__mutmut_17`: equivalent: `plans.get(None)` is None.
- `x__gift_out__mutmut_89`, `_90`: remove: `maker.displayName if maker else ""`: a gift's owner is always a user every reader reads (a linked reader's copy names *Jane* too); User rows are never removed.
- `x__gift_for__mutmut_3`: remove: `if gift_id else []`: `_gift_for` is called with a saved gift's id only.

Tests: the stamps test pins who-columns, version and updatedAt (notes 13a, 24) with a clock that moves on at each reading; `_said` is tested directly (note 2); `_record` 21/26 by the stored entry's owner (note 43).

Proof: `pguerrant/MoolaKata:48898677432`, one run for batches 2 to 7 (their names together): this batch's 37 killed and 6 survived (the standing and queued ones), as counted.

Doubts: none.

## Batch 4

Files: `web/server/tests/test_gifts.py`.

Counts: killed 11, standing 0, queued 12, bug 0, still left 0 (23).

Killed: `_married` 2; `_link_receives` 15, 16; `_occasion_ok` 16, 18, 19, 20, 27, 31, 32, 33.

Queued:
- `x__married__mutmut_9`, `_11`, `_12`: equivalent: every live relationship (or both receivers') read, then only a spouse relationship of exactly the pair counts: the same answer.
- `x__link_receives__mutmut_4`: equivalent: the giver's session reads the linked server's users' rows alike, scoped or not (`test_a_plan_never_goes_to_a_server_one_of_its_receivers_is_a_user_of` and this batch's test pass with the scoped read).
- `x__link_receives__mutmut_21`, `_22`: equivalent: unread text (the `unscoped=` reason).
- `x__title_of__mutmut_3`, `_6`, `_10`: mark: `as_server(..., False)`, `expire=False`: the read changes nothing the user's session holds, so expiring it after shows nothing (as `people/owners.py` and `projections` mark theirs, `# pragma: no mutate`).
- `x__title_of__mutmut_7`, `_8`, `_9`: equivalent: unread text (the `as_server` reason).

Proof: `pguerrant/MoolaKata:48898677432`, one run for batches 2 to 7 (their names together): this batch's 11 killed and 12 survived (the standing and queued ones), as counted.

Doubts: none.

## Batch 5

Files: `web/server/tests/test_gifts.py`.

Counts: killed 51, standing 0, queued 6, bug 0, still left 0 (57).

Killed: `_check_gift` 8, 16-18, 23, 31-33, 38, 46-48, 51, 52, 56, 64-66, 84, 93-95, 105, 133, 140,
141, 147, 152-154, 161, 169-171, 193, 198, 199, 205, 241, 253, 279, 281, 292, 301-303, 307, 311,
349, 351, 357.

Lane 8's lost test (508c71df) is restated for #869's check as
`test_a_gift_keeps_a_store_trimmed_blanks_as_none_and_a_thank_you_only_once_received`: its old
name's "a year only with an occasion" no longer holds (an idea's year is refused, not dropped:
R3.11, #755), so the name states what it pins now; it kills 349, 351 and 357.

Queued:
- `x__check_gift__mutmut_248`, `_249`, `_250`: remove: `maker.displayName if maker else 'its maker'`: a gift's owner is always a user (User rows are never removed).
- `x__check_gift__mutmut_273`: equivalent: a received gift is written only by its recorder (`_gift_update` sends any other receiver to `_thank_you`), so `g.ownerId` is the caller.
- `x__check_gift__mutmut_324`: equivalent: a gift within a plan that sends an occasion is refused (not-of-kind) before, so `body.occasion` is None there.
- `x__check_gift__mutmut_333`: remove: `(body.occasionName or "")` for a custom occasion: its name is required (occasion-invalid) before (note 7).

Tests: 307/311 need a purchase already categorised: linking an uncategorised one also writes it (Gifts), and the store's own write check refuses that for a read share, a second refusal behind this one.

Proof: `pguerrant/MoolaKata:48898677432`, one run for batches 2 to 7 (their names together): this batch's 51 killed and 6 survived (the standing and queued ones), as counted.

Doubts: none.

## Batch 6

Files: `web/server/tests/test_gifts.py`.

Counts: killed 28, standing 1, queued 5, bug 0, still left 0 (34).

Killed: `_plan_for_gift` 16, 27, 28, 29; `_check_receivers` 9, 17-19, 21, 25-27, 33, 34, 41, 49-51;
`_linked` 23, 29; `_gift_editable` 19, 31, 32, 37-41.

Standing:
- `x__gift_editable__mutmut_13`: standing: filter: the caller's session reads no gift it doesn't hold (GiftAccess), so `s.get` already gives None where `perms` is None.

Queued:
- `x__check_receivers__mutmut_3`: equivalent: only the recorder writes a received gift (others go to `_thank_you`), so `g.ownerId` is the caller.
- `x__gift_create__mutmut_23`, `_43`: equivalent: `_set_pairs`' `by` is read only to mark a row deleted, and a new gift has none to take off.
- `x__gift_create__mutmut_80`: equivalent: `s.get(GiftPlan, None)` is None.
- `x__receiver__mutmut_1`: equivalent: only a received gift's receivers read it (its recorder among them), so whoever reaches `_receiver` with a received gift is one.

Also (counted killed above): `x__gift_editable__mutmut_19` is killed by a direct test (a plan's linked reader changes none of its gifts); remove: the `not (perms.writable or _receiver(...))` part, reached only by a linked server's user, who saves nothing here (note 3).

Proof: `pguerrant/MoolaKata:48898677432`, one run for batches 2 to 7 (their names together): this batch's 28 killed and 6 survived (the standing and queued ones), as counted.

Doubts: none.

## Batch 7

Files: `web/server/tests/test_gifts.py`.

Counts: killed 38, standing 0, queued 9, bug 0, still left 0 (47).

Killed: `_thank_you` 15, 22-24, 40, 41, 45-54; `_gift_update` 67, 98, 99, 101, 116, 123-125, 128,
195-197, 201, 202, 209-216.

Queued:
- `x__thank_you__mutmut_2`: equivalent: `asked` is read only at `was`'s keys, so dumping every field of the body gives the same.
- `x__thank_you__mutmut_30`, `_31`: equivalent: unread text (the `as_server` reason).
- `x__gift_update__mutmut_139`, `_140`, `_141`: remove: `if k != "planId"`: GIFT_WORDS has no `planId`, so the filter drops nothing.
- `x__gift_update__mutmut_144`, `_151`: equivalent: `s.get(GiftPlan, None)` is None.
- `x__gift_delete__mutmut_4`: equivalent: `s.get(GiftPlan, None)` is None.

Tests: the stored entries are read whole (kind, actor, subject, owner, detail; note 43); `_gift_update` 67 (a receiver taken off by nobody) is killed by batch 1's received-gift test.

Proof: `pguerrant/MoolaKata:48898677432`, one run for batches 2 to 7 (their names together): this batch's 38 killed and 9 survived (the standing and queued ones), as counted.

Doubts: none.
