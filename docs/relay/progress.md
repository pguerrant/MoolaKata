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
