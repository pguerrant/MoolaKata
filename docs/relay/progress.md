# Relay progress: settling mutation survivors, lane 26

Batches 24 to 33 of area store (docs/relay/batch-N.txt; the area's batches are numbered across lanes 24 to 26): `moolakata/store/repos/rules.py`, `moolakata/store/repos/secrets.py`, `moolakata/store/rows.py`, `moolakata/store/schema_check.py`, `moolakata/store/scoping.py`, `moolakata/store/tables/_base.py`, `moolakata/store/tables/shares.py`, `moolakata/store/types.py`, `moolakata/store/views.py`; whole functions of about 40 survivors, a function with more a batch of its own, 492 survivors in all, from the H1.29 rest round's final records (committed at 5f75d441 on h1-29-rest). Branched from main 242f5840, where these modules' code is the same. Lanes 14 to 27 run side by side, each writing tests only to its own files (brief, *Test files*). One agent at a time; the coordinator checks each batch before the next starts. Proofs on dongryphon/MoolaKata.

## Batch 24

Files: `web/server/tests/test_rules.py` (3 tests: `test_a_users_rules_are_their_own_live_ones_by_position_then_age`, `test_a_rule_categorises_an_uncategorised_transaction_without_parts_in_its_account`, `test_a_rule_says_it_changed_a_transaction_only_when_it_did`, with helpers `_rows`, `_other_user`, `_both_row_orders`), `web/server/tests/test_store.py` (2 tests: `test_a_secret_is_its_record_types_its_records_and_its_fields_alone`, `test_a_record_by_its_keys_is_the_live_one_else_the_latest_deleted`). Real rows throughout, no stubs.

Counts: killed 30, standing 0, queued 4, bug 0, still left 0 (34).

Queued:
- `moolakata.store.repos.rules.xǁRulesǁ__init____mutmut_15`: equivalent: the `Category.id.in_(...)` narrows the categories read to those the rules name; `apply` only ever looks a rule's own category up in `_cats`, so with every live category read the answer is the same and only the read's size differs.
- `moolakata.store.repos.rules.xǁRulesǁrename__mutmut_6`: equivalent: `rename` builds its matcher from the rule's payee text alone (no account, direction or size), so `matches` never reads the account passed (`""` or None).
- `moolakata.store.repos.rules.xǁRulesǁrename__mutmut_15`: equivalent: the same matcher has no direction or size bounds, so the amount passed (0 or 1) is never read.
- `moolakata.store.repos.rules.xǁRulesǁrename__mutmut_16`: equivalent: the account passed is never read (as `_6`); also the tool's placeholder text "XXXX" (note 13b).

Proof: `dongryphon/MoolaKata:47451592001`: killed 30, survived 4 (the four queued).

Doubts:
1. `of_user`'s owner and deleted filters (`_9`, `_10`), `__init__`'s deleted-category filter (`_16`), `_split`'s and `_rule_tags`' filters are counted killed, not "standing: filter": `Rules` runs unscoped in the import (`repos/ledger.py`, `Rules(srv, ...)`) and in a receipt's reading, where no access view applies, so an unscoped test tells them apart (as lane 9 did for `Connector.deleted`).
2. `secrets.remove_5` and `_row_5` (the record type dropped) are killed with the same id under two record types, made by hand: ids carry their type's prefix, so no caller makes that shape. Counted killed under note 22 (a key part kept and tested directly), no `shape:` line queued; say if you want one.
3. `of_user`'s `createdAt` tiebreak and `by_key`'s deleted-at order are pinned under both SQLite row orders (`PRAGMA reverse_unordered_selects`, note 16a); the pragma is set back off in a `finally`.

## Batch 25

Files: `web/server/tests/test_schema_check.py` (3 tests: `test_s3s_rows_run_from_its_heading_to_the_next_whatever_they_name`, `test_the_counted_tables_are_the_first_sentence_of_s2s_counted_item`, `test_a_childs_or_a_shares_key_is_judged_by_that_key_alone`). Plain text and hand-made `MetaData` tables, no stubs; `_check_seen` called directly (note 2).

Counts: killed 22, standing 0, queued 17, bug 0, still left 0 (39).

Queued:
- `moolakata.store.schema_check.x_prefix_rows__mutmut_9`: equivalent: `split(sep)[0]` is the same piece as `split(sep, 1)[0]`, whatever the text.
- `moolakata.store.schema_check.x_prefix_rows__mutmut_22`: equivalent: `split(sep, 2)[0]` is the same piece as `split(sep, 1)[0]`.
- `moolakata.store.schema_check.x_prefix_rows__mutmut_37`: remove: the guard `m.group(1) != "Prefix"` is never false: the header row's `Prefix` is six letters and the pattern takes a prefix of at most five (`[A-Z][A-Za-z]{0,4}`), so the header never matches; the test pins that the header is never a row. (`_35`, the guard on the table column, is killed: a table named `Prefix` keeps its row.)
- `moolakata.store.schema_check.x_prefix_rows__mutmut_38`: remove: the same never-false guard (compared with `prefix`).
- `moolakata.store.schema_check.x_prefix_rows__mutmut_39`: remove: the same never-false guard (compared with `PREFIX`).
- `moolakata.store.schema_check.x_counted_tables__mutmut_9`: equivalent: `split(sep)[0]` is `split(sep, 1)[0]`.
- `moolakata.store.schema_check.x_counted_tables__mutmut_22`: equivalent: `split(sep, 2)[0]` is `split(sep, 1)[0]`.
- `moolakata.store.schema_check.x_counted_tables__mutmut_28`: equivalent: `split(sep)[0]` is `split(sep, 1)[0]`.
- `moolakata.store.schema_check.x_counted_tables__mutmut_41`: equivalent: `split(sep, 2)[0]` is `split(sep, 1)[0]`.
- `moolakata.store.schema_check.x_counted_tables__mutmut_54`: equivalent: `split(".")[0]` is `split(".", 1)[0]`.
- `moolakata.store.schema_check.x_counted_tables__mutmut_57`: equivalent: `split(".", 2)[0]` is `split(".", 1)[0]`.
- `moolakata.store.schema_check.x_check_metadata__mutmut_31`: remove: `.get("with_rowid", True)`'s default is never read: SQLAlchemy's SQLite dialect gives every table `with_rowid` (True unless `sqlite_with_rowid=False`), so the key is always there; the default can go.
- `moolakata.store.schema_check.x_check_metadata__mutmut_33`: remove: the same default never read (dropped).
- `moolakata.store.schema_check.x_check_metadata__mutmut_38`: remove: the same default never read (False).
- `moolakata.store.schema_check.x__check_soft_delete__mutmut_14`: equivalent: `"§4.4" in reason` is false for both `""` and `"XXXX"`, so a missing `exception` is named either way (also the tool's placeholder text, note 13b).
- `moolakata.store.schema_check.x__check_soft_delete__mutmut_42`: equivalent: a constraint without `sqltext` adds `"None"` to the set in place of `""`; the set is only asked for `DELETED_BY`, which is neither.
- `moolakata.store.schema_check.x__check_soft_delete__mutmut_48`: equivalent: as `_42`, with `"XXXX"` (also placeholder text, note 13b).

Proof: `dongryphon/MoolaKata:47460520723`: killed 22, survived 17 (the 17 queued). A scratch-copy trial of all 39 gave the same split beforehand.

Doubts:
1. The two parser tests use made-up schema.md text (the heading's words repeated inside §3 and §2, a `**Counted**` repeated inside its own sentence, an item with no full stop, a section ending at an unnumbered `## Appendix`) to tell apart `split`/`rsplit` and the maxsplit changes. They state how §2 and §3 are read, but no real schema.md has these shapes; say if you'd rather queue those 18 as `shape:` instead.
2. One behaviour the test does not pin, noted for the walk: a `**Counted**` mention *before* the Counted item in §2 would make `counted_tables` read the wrong item (it takes the first mention). Not a survivor here; schema.md has none today.

## Batch 26

Files: `web/server/tests/test_store.py` (5 tests: `test_seens_shorthands_make_each_kind_with_its_parts_and_defaults`, `test_a_joins_tables_may_be_missing_only_on_an_outer_joins_optional_side`, `test_a_statement_holds_a_select_inside_it_only_with_a_subquery`, `test_a_users_read_guards_every_table_of_a_join_whatever_comes_before_it`, `test_a_change_the_users_access_doesnt_allow_is_refused_by_name`). Real rows and the real metadata tables, no stubs; `_froms` and `_nested` called directly (note 2).

Counts: killed 32, standing 0, queued 7, bug 0, still left 0 (39).

Queued:
- `moolakata.store.schema_check.x_check_database__mutmut_5`: equivalent: SQLite reads keywords in any case; the quoted `'view'` is unchanged, so the same rows come back.
- `moolakata.store.schema_check.x_check_database__mutmut_39`: equivalent: the same, for `'table'`.
- `moolakata.store.scoping.x_scope_server__mutmut_3`: equivalent: unread text: the ValueError for a server session with no reason is a programmer's error, never shown to a user.
- `moolakata.store.scoping.x_criteria__mutmut_15`: equivalent: `correlate_except(None)` correlates every FROM, as `correlate_except(view)` does in effect: the view is a fresh alias no outer query holds, so it is never correlated either way (the woven SQL of plain, joined, self-joined, IN, EXISTS and scalar-subquery reads is the same, compared on a scratch copy).
- `moolakata.store.scoping.x__woven__mutmut_9`: equivalent: walking a statement with no select inside gives the same statement (same woven SQL for those shapes); `_nested` only spares that walk.
- `moolakata.store.scoping.x__guarded_anywhere__mutmut_4`: equivalent: only whether `criteria` finds anything is read, and it finds the same tables for any user value (None here).
- `moolakata.store.scoping.x__guarded_anywhere__mutmut_7`: equivalent: as `_4` (`"XX?XX"`; also the tool's placeholder text, note 13b).

Proof: `dongryphon/MoolaKata:47464167730`: killed 32, survived 5, not run 2 (`criteria_15`, `_woven_9`, both queued). A scratch-copy trial of all 39 gave the same split beforehand.

Doubts:
1. Found while writing the `_froms` test, not a survivor: a join nested on the right (`A LEFT JOIN (B JOIN C)`, SQLAlchemy's `FromGrouping`) is not walked by `_froms`, and `_base` of the grouping is None, so `criteria` skips B and C. A scoped read of `select(Account.name).select_from(outerjoin(Instrument, join(Account, User, ...), true()))` as Jane returned Bart's account too (checked on the branch, test not kept). No app query is known to build that shape; schema.md §7.6 says every select is guarded "joined ... nested to any depth". Likely a `bug:` for the coordinator to file; no test written since it isn't this batch's survivor.
2. `_nested_2`/`_3` are killed by a direct test of its rule (whether a statement holds a select), though through `_woven` every answer is the same without it (as `_woven_9` shows): it only spares a copy of each plain read. No `remove:` queued; say if you want one.
3. `Seen.root`/`child`/`rule` (23) are killed, not standing as import-time code: the shorthands are plain functions a test can call, so a direct test reaches each change in force; no mark added.
4. Doubt 1 is filed as #825: `test_store.py`'s `test_a_users_read_guards_a_join_nested_on_a_joins_right_side` states it, `xfail(strict=True, reason="#825: ...")`.

## Batch 27

Files: `web/server/tests/test_store.py` (batch 26's `test_seens_shorthands_make_each_kind_with_its_parts_and_defaults` extended with `shares`, `per_user`, `relation`, `household`, `admin` and `server`; 2 new tests: `test_a_soft_deleting_tables_deleted_is_virtual_from_its_time_and_who_needs_the_time`, `test_a_fields_counter_is_its_declaration_else_the_rows_version_and_none_without_one`). Hand-made `MetaData` tables built with `soft_delete`, `versioned` and `counter_of`, the soft-delete one created in an in-memory SQLite and judged by SQLite itself (`PRAGMA table_xinfo`, `foreign_key_list`, `sqlite_master`, a refused insert); no stubs.

Counts: killed 34, standing 0, queued 4, bug 0, still left 0 (38).

Queued:
- `moolakata.store.tables._base.x_soft_delete__mutmut_10`: equivalent: `Computed(..., persisted=None)` drops the `VIRTUAL` keyword, and SQLite makes a generated column virtual by default: the same table (`table_xinfo` hidden 2), note 18.
- `moolakata.store.tables._base.x_soft_delete__mutmut_12`: equivalent: as `_10` (`persisted` left out is None).
- `moolakata.store.tables._base.x_soft_delete__mutmut_22`: equivalent: a column with a `ForeignKey` and no type takes its target's (`User.id`, TEXT); SQLite gets the same `"deletedById" TEXT`.
- `moolakata.store.tables._base.x_soft_delete__mutmut_25`: equivalent: as `_22` (type left out).

Proof: `dongryphon/MoolaKata:47471196766`: killed 34, survived 4 (the four queued). A scratch-copy trial of all 38 gave the same split beforehand.

Doubts:
1. As batch 26's doubt 3: the shorthands, `soft_delete` and `versioned` run at import (table declarations), yet each is a plain function a test calls, so a direct test kills its changes in force; no `# pragma: no mutate` added, nothing counted standing.
2. `soft_delete_38`/`_39` (the CHECK's name) are killed by pinning `ck_<Table>_deleted_by`: schema.md names no constraint, but every revision creates the CHECK under that name (`op.f("ck_<Table>_deleted_by")`), so a declaration under another name would drift from the database the revisions build. Say if you'd rather queue them `equivalent:`.

## Batch 28

Files: `web/server/tests/test_store.py` (1 test: `test_a_record_table_has_its_prefixed_id_its_counters_from_1_its_times_and_no_rowid`). `record` (with `_kept` inside it) called at test time on a fresh `MetaData` swapped in for `_base.metadata` (as `test_effective_views_follow_what_records_belong_to` does), with a second counter (`versionBackEnd`); the table created in an in-memory SQLite and judged by SQLite itself (`PRAGMA table_xinfo`, `sqlite_master`, a refused `rowid`, refused ids); no stubs.

Counts: killed 29, standing 0, queued 7, bug 0, still left 0 (36).

Queued:
- `moolakata.store.tables._base.x__kept__mutmut_3`: equivalent: `nullable=None` writes `NOT NULL` as `False` does (SQLAlchemy tests the flag for falsiness), Alembic's comparison sees no difference from a NOT NULL column, and nothing in the app reads a kept column's flag (schema_check reads only a child's or per-user table's key).
- `moolakata.store.tables._base.x__kept__mutmut_16`: equivalent: as `_3`, for a counter.
- `moolakata.store.tables._base.x__kept__mutmut_27`: equivalent: as `_3`, for `createdAt`.
- `moolakata.store.tables._base.x__kept__mutmut_37`: equivalent: as `_3`, for `updatedAt`.
- `moolakata.store.tables._base.x_record__mutmut_10`: equivalent: `sqlite_with_rowid=None` writes `WITHOUT ROWID` as `False` does (the dialect tests it for falsiness), and `check_metadata`'s `.get("with_rowid", True)` reads None as not-rowid too.
- `moolakata.store.tables._base.x_record__mutmut_32`: remove: `soft_delete(table)` never reads its parameter (its columns and CHECK are the same for every table; the CHECK's name comes from the naming convention), so the name passed can go.
- `moolakata.store.tables._base.x_record__mutmut_21`: remove: `record`'s `**kw` is passed by no caller (every `record(...)` in `src/` gives only `seen` and `counters`), so dropping it changes no table.

Proof: `dongryphon/MoolaKata:47475236416`: killed 29, survived 7 (the seven queued). A scratch-copy trial of all 36 gave the same split beforehand.

Doubts:
1. As batch 27's doubt 2: `record_37`/`_38` (the id CHECK's name) are killed by pinning `ck_Thing_id`: every revision creates it under `op.f("ck_<Table>_id")`.
2. As batch 26's doubt 3: `record` and `_kept` run at import (table declarations), yet `record` is a plain function a test calls, so a direct test kills its changes in force; no `# pragma: no mutate`, nothing counted standing.
3. The four `nullable=None` and the `with_rowid=None` changes are queued `equivalent:` under note 18 (the real judges, SQLite's DDL and Alembic's comparison, see no difference; checked on a scratch copy and with `compare_metadata`), not killed by asserting `column.nullable is False`, which no reader asks.

## Batch 29

Files: `web/server/tests/test_store.py` (1 test: `test_a_pairs_table_is_its_keys_its_soft_deletes_and_createdat_seen_as_a_relation`). `pairs` called at test time on a fresh `MetaData` swapped in for `_base.metadata` (as batch 28), the table created in an in-memory SQLite and judged by SQLite itself (`PRAGMA table_xinfo` with each column's type, NOT NULL, key place and generated flag; `deleted` read back; a refused insert without `createdAt`); its `info` compared whole; no stubs.

Counts: killed 24, standing 0, queued 3, bug 0, still left 0 (27).

Queued:
- `moolakata.store.tables._base.x_pairs__mutmut_12`: remove: `soft_delete(table)` never reads its parameter (as batch 28's `record_32`), so `pairs`' name passed to it can go.
- `moolakata.store.tables._base.x_pairs__mutmut_15`: equivalent: `nullable=None` writes `NOT NULL` as `False` does, and Alembic's comparison sees no difference (as batch 28's `_kept_3`, note 18).
- `moolakata.store.tables._base.x_pairs__mutmut_11`: remove: `pairs`' `**kw` is passed by no caller (all ten `pairs(...)` in `src/` give only columns, a key and indexes), so dropping it changes no table (as batch 28's `record_21`).

Proof: `dongryphon/MoolaKata:47478740627`: killed 24, survived 3 (the three queued). A scratch-copy trial of all 27 gave the same split beforehand, with the change swapped in after import so it ran only in the test, as under mutmut (in place, eight of the changes broke the app's own tables at import, which would have shown them killed for the wrong reason).

Doubts:
1. As batch 28's doubt 2: `pairs` runs at import (table declarations), yet it is a plain function a test calls, so a direct test kills its changes in force; no `# pragma: no mutate`, nothing counted standing.

## Batch 30

Files: `web/server/tests/test_store.py` (1 test: `test_an_exception_table_is_its_own_columns_and_with_a_prefix_a_records_id_and_times`). `exception` called through `_base` at test time on a fresh `MetaData` swapped in for `_base.metadata` (as batches 28 and 29): one table with a prefix, `not_figures` and a `createdAt` of its own (nullable, so the table's own declaration is seen to win), one with neither; each `info` compared whole, the tables created in an in-memory SQLite and judged by SQLite (`PRAGMA table_xinfo` as a name-keyed map, the CHECK's name and text, good and bad ids, `rowid` present only without a prefix). No stubs.

Counts: killed 54, standing 0, queued 3, bug 0, still left 0 (57).

Queued:
- `moolakata.store.tables._base.x_exception__mutmut_25`: equivalent: `cols.insert(1, ...)` puts `id` second, not first; column order is no rule (the revisions' comparison, `_clauses` in `test_store.py`, reads a table's columns in whatever order they're written), and the key, CHECK and rowid are the same.
- `moolakata.store.tables._base.x_exception__mutmut_50`: equivalent: `sqlite_with_rowid=None` writes `WITHOUT ROWID` as `False` does (as batch 28's `record_10`, note 18).
- `moolakata.store.tables._base.x_exception__mutmut_52`: equivalent: `kw.setdefault("sqlite_with_rowid")` sets None, the same as `_50`.

Proof: `dongryphon/MoolaKata:47482468210`: killed 54, survived 3 (the three queued). A scratch-copy trial of all 57 (the change swapped into `_base.exception` after import, as under mutmut; the unchanged function passed and a deliberately broken one failed first) gave the same split beforehand.

Doubts:
1. As batch 28's doubt 2: `exception` runs at import (table declarations), yet it is a plain function a test calls, so a direct test kills its changes in force; no `# pragma: no mutate`, nothing counted standing.
2. `_25` is queued `equivalent:` rather than killed by pinning `id` as the first column: say if you'd rather pin the order (every revision writes `id` first, but nothing compares the order).
3. No `exception(...)` in `src/` passes `**kw`; unlike `record_21`/`pairs_11`, the `**kw` here carries `exception`'s own `sqlite_with_rowid` default, so its changes (`_49`, `_51`, `_53`–`_55`, `_63`) are killed, and no `remove:` is queued for it.

## Batch 31

Files: `web/server/tests/test_store.py` (2 tests: `test_a_unique_index_ignores_deleted_records_under_the_name_the_revisions_give_it`, `test_who_may_make_a_record_is_its_tables_declaration_else_its_kinds_default`). `unique_live` called at test time on a hand-made soft-deleting table in a fresh `MetaData` (two indexes: one named for its two columns, one given a name), created in an in-memory SQLite and judged by SQLite (`PRAGMA index_list` unique and partial, `index_info` columns, a live duplicate refused by each index, a deleted row's values free again); `creates_of` called on tables declaring each kind of `Seen`. No stubs.

Counts: killed 31, standing 0, queued 4, bug 0, still left 0 (35).

Queued:
- `moolakata.store.tables._base.x_unique_live__mutmut_14`: equivalent: `text("not deleted")`: SQLite reads keywords in any case, so the same partial index (as batch 26's `check_database_5`, note 18).
- `moolakata.store.tables._base.x_unique_live__mutmut_15`: equivalent: `text("NOT DELETED")`: SQLite reads identifiers in any case too, so `DELETED` is the `deleted` column: the same index.
- `moolakata.store.tables._base.x_creates_of__mutmut_20`: shape: `how.key or ""` differs only for a child with no key, which no table declares (`Seen.child` takes the key, and `schema_check` refuses a child whose key is no NOT NULL foreign key); making the key required for a child lets the `or ""` go.
- `moolakata.store.tables._base.x_creates_of__mutmut_45`: equivalent: without its `"relation"` entry a relation takes the default, the same `"code"`.

Killed, with a line for the owner (note 3):
- `creates_of`'s default (`_6`, `_8`, `_48`, `_49`) is killed by a direct test (a rule or household `Seen` declared without `creates` is made by its own code), but no table reaches it: `Seen.rule` defaults `creates` to `"code"` and `Seen.household` requires one, and the relation has its own entry. shape: making `creates` required for those kinds (or dropping the relation's entry, or the default) leaves one of the two.

Proof: `pguerrant/MoolaKata:48238528193`: killed 31, survived 2, not run 2 (`creates_of_20`, `_45`, both queued; the four queued in all). A scratch-copy trial of all 35 (the change swapped into `_base` after import, as under mutmut; the unchanged functions passed and a deliberately broken one failed first) gave the same split beforehand.

Doubts:
1. As batches 27 and 28: the index name `ux_<Table>_<columns>` is pinned (`_1`, `_4`, `_8`, `_10` killed) since every revision creates the index under that name (`test_0078_...` reads `ux_User_username` back from a migrated database); with no name SQLAlchemy would name it `ix_<Table>_<columns>` from `NAMING`, drifting from the revisions.
2. As batch 28's doubt 2: `unique_live` runs at import (table declarations), yet it is a plain function a test calls, so a direct test kills its changes in force; no `# pragma: no mutate`, nothing counted standing.

## Batch 32

Files: `web/server/tests/test_store.py` (1 test: `test_a_share_table_grants_its_item_to_one_user_or_group_once_at_a_class`). `shares._share_table` called at test time on a hand-made shareable `Thing` (`Seen.root("thing", "ThShr")`) in a fresh `MetaData` swapped in for `_base.metadata` (as batches 28 to 30); its `info` compared whole, the table created in an in-memory SQLite and judged by SQLite (`PRAGMA table_xinfo` of the share's own columns as a name-keyed map, `foreign_key_list` with each `on_delete`, `index_list`/`index_info` of every created index, the CHECK's name), then grants written: both grantees and neither refused at `ck_ThingShare_one_grantee`, a second live grant of an item to a user or a group refused, another item or another user taken, `includeReceipts` 0 when not given. No stubs. Note 36: no test of this lane states behaviour a walk decision (#838–#842, #755) changes.

Counts: killed 153, standing 0, queued 20, bug 0, still left 0 (173).

Queued:
- `moolakata.store.tables.shares.x__share_table__mutmut_31`: equivalent: a column with a `ForeignKey` and no type takes its target's (every id is TEXT); SQLite gets the same `"targetId" TEXT` (as batch 27's `soft_delete_22`, note 18).
- `moolakata.store.tables.shares.x__share_table__mutmut_35`: equivalent: as `_31` (type left out).
- `moolakata.store.tables.shares.x__share_table__mutmut_49`: equivalent: as `_31`, for `userId`.
- `moolakata.store.tables.shares.x__share_table__mutmut_52`: equivalent: as `_31`, for `userId` (left out).
- `moolakata.store.tables.shares.x__share_table__mutmut_67`: equivalent: as `_31`, for `groupId`.
- `moolakata.store.tables.shares.x__share_table__mutmut_70`: equivalent: as `_31`, for `groupId` (left out).
- `moolakata.store.tables.shares.x__share_table__mutmut_85`: equivalent: as `_31`, for `accessClassId`.
- `moolakata.store.tables.shares.x__share_table__mutmut_89`: equivalent: as `_31`, for `accessClassId` (left out).
- `moolakata.store.tables.shares.x__share_table__mutmut_101`: equivalent: as `_31`, for `createdById`.
- `moolakata.store.tables.shares.x__share_table__mutmut_104`: equivalent: as `_31`, for `createdById` (left out).
- `moolakata.store.tables.shares.x__share_table__mutmut_33`: equivalent: `nullable=None` writes `NOT NULL` as `False` does, and Alembic's comparison sees no difference (as batch 28's `_kept_3`, note 18).
- `moolakata.store.tables.shares.x__share_table__mutmut_87`: equivalent: as `_33`, for `accessClassId`.
- `moolakata.store.tables.shares.x__share_table__mutmut_115`: equivalent: as `_33`, for `includeReceipts`.
- `moolakata.store.tables.shares.x__share_table__mutmut_46`: equivalent: `ondelete="cascade"`: SQLite reads the action in any case (`foreign_key_list` gives `CASCADE`), note 18.
- `moolakata.store.tables.shares.x__share_table__mutmut_65`: equivalent: as `_46`, for `userId`.
- `moolakata.store.tables.shares.x__share_table__mutmut_83`: equivalent: as `_46`, for `groupId`.
- `moolakata.store.tables.shares.x__share_table__mutmut_132`: equivalent: the one-grantee CHECK in lower case: SQLite reads keywords and column names in any case, so the same check (as batch 31's `unique_live_14`).
- `moolakata.store.tables.shares.x__share_table__mutmut_133`: equivalent: as `_132`, in upper case.
- `moolakata.store.tables.shares.x__share_table__mutmut_136`: equivalent: `Index(None, "userId")` takes `NAMING`'s `ix_<Table>_<column>`, the same name `ix_ThingShare_userId`.
- `moolakata.store.tables.shares.x__share_table__mutmut_143`: equivalent: as `_136`, for `groupId`.

Proof: `pguerrant/MoolaKata:48252038784`: killed 153, survived 20 (the 20 queued). A scratch-copy trial of all 173 (the change swapped into `shares._share_table` after import, as under mutmut; the unchanged function passed and a deliberately broken one failed first) gave the same split beforehand.

Doubts:
1. `_share_table` runs at import (the `SHARES` registry), yet it is a plain function a test calls, so a direct test kills its changes in force; no `# pragma: no mutate`, nothing counted standing (as batch 28's doubt 2).
2. The two plain indexes (`ix_<Table>Share_userId`, `_groupId`) are pinned by name and column, as the unique ones are, since every revision creates them; they serve speed, not a rule, so if you'd rather treat them as tuning (note 14), the changes that only drop or empty one (`_15`, `_16`, `_27`, `_28`, `_137`, `_139`, `_144`, `_146`) would move to `mark:`. The rest of the index changes fail at the table's creation anyway.

## Batch 33

Files: `web/server/tests/test_store.py` (1 test: `test_a_moment_is_stored_in_utc_whatever_the_servers_time_zone`). `UtcTimestamp().process_bind_param` with the process's `TZ` set to America/Chicago (`time.tzset`, set back in a `finally`), as `test_price_sources.py`'s `chicago` fixture does. No stubs.

Counts: killed 1, standing 0, queued 13, bug 0, still left 0 (14).

Queued:
- `moolakata.store.types.xǁCentsǁprocess_bind_param__mutmut_3`: equivalent: unread text: the TypeError for a float bound as money is a programmer's error, never shown to a user (note 4); `test_store_edges.py`'s `match=` finds the words inside the changed text either way.
- `moolakata.store.types.xǁDecǁprocess_bind_param__mutmut_3`: equivalent: unread text, as `Cents_3`, for a float bound as a quantity.
- `moolakata.store.types.xǁUtcTimestampǁprocess_bind_param__mutmut_6`: equivalent: unread text, as `Cents_3`, for a naive moment.
- `moolakata.store.views.x_view_table__mutmut_3`: equivalent: no reader asks the type of the view table's keys: each compares them with the table's own key or an id (`live`, `_deleted`, `kept_with`, tag counts), which binds and reads the same text with or without `Text`.
- `moolakata.store.views.x_view_table__mutmut_6`: equivalent: as `_3` (type left out).
- `moolakata.store.views.x_view_table__mutmut_4`: equivalent: no reader asks the view table's primary key: each joins on its key columns by name, and nothing maps it.
- `moolakata.store.views.x_view_table__mutmut_7`: equivalent: as `_4` (`primary_key` left out).
- `moolakata.store.views.x_view_table__mutmut_8`: equivalent: as `_4` (`primary_key=False`).
- `moolakata.store.views.x_view_table__mutmut_20`: equivalent: `effectiveDeleted` is only ever compared with `false()`, never read back, and SQLite gives the same rows for that comparison with or without `Boolean` (the view's value is 0 or 1).
- `moolakata.store.views.x_view_sql__mutmut_14`: equivalent: `COALESCE(T."DELETEDAT", …)`: SQLite reads function names, aliases and quoted column names in any case, so the same view (as batch 26's `check_database_5`, note 18).
- `moolakata.store.views.x_view_sql__mutmut_22`: equivalent: as `_14` (`t."deletedat"`).
- `moolakata.store.views.x_view_sql__mutmut_23`: equivalent: as `_14` (`T."DELETEDAT"`).
- `moolakata.store.views.x_drop_all_sql__mutmut_4`: equivalent: the query in lower case: SQLite reads keywords in any case and `LIKE` ignores ASCII case (no `case_sensitive_like` anywhere), so the same views are dropped.

Proof: `pguerrant/MoolaKata:48256535271` (concluded failure): killed 1 (`UtcTimestamp_9`), survived 3 (the three types messages, queued), not run 10: the views job (`mutate store.n-2`) stopped on memory before any change ("12.0 GB past the 12 GB limit", 0/131 run; `views.py` is reached by every test, note 28). All 10 views changes are queued, none counted killed, so they need no proof (note 20: the round's records show them surviving); nothing is pending for memory. A scratch-copy trial of `UtcTimestamp_9` (the method swapped in after import; the unchanged method passed and a deliberately broken one failed first) killed it beforehand.

Doubts:
1. The view table's key types, primary key and `Boolean` (`view_table_3`, `_4`, `_6`–`_8`, `_20`) are queued `equivalent:` since no reader asks them (as batch 28's doubt 3, nullable flags no reader asks), not killed by a direct test asserting the declaration. If you'd rather pin them as the view's shape ("the table's keys plus the two effective columns", its docstring), a test of `view_table` on a fresh table would kill all six.

Lane 26's last batch: batches 24 to 33 are all settled.

## Batch 41

Store's re-run `repos/ledger.py` (note 42: from the fresh runs pguerrant 47450032123 + 48238275503 at 242f5840, not the round's records); `add_left_out`, 36 survivors. The branch's `repos/ledger.py` is the same as 242f5840 (note 25). Proofs on pguerrant/MoolaKata.

Files: `web/server/tests/test_repos_ledger_add_left_out.py` (new; 1 test: `test_rows_added_from_those_left_out_are_the_files_rows_by_who_added_them`, with the helper `_loan_with_rows_left_out` and its own `frozen` fixture). Jane, her checking and her mortgage made through the routes; the import and its two kept rows (`ledger.left_out`, the module's own builder: a payment with the file's id and a memo, a draw with neither) written straight in the database, unscoped, in place of an OFX upload, which starts the reader's process and would make the test slow; Add Them through its route (`POST /ui/api/imports/{id}/left-out`); the result read back from the database and the Activity route. No stubs. About 0.9 s warm.

Counts: killed 33, standing 0, queued 3, bug 0, still left 0 (36).

Queued:
- `moolakata.store.repos.ledger.x_add_left_out__mutmut_2`: equivalent: unread text: the `as_server` reason (note 4).
- `moolakata.store.repos.ledger.x_add_left_out__mutmut_3`: equivalent: unread text, as `_2`.
- `moolakata.store.repos.ledger.x_add_left_out__mutmut_97`: equivalent: `if rules else ()` only spares the loop when the person has no rules; `Rules.apply` then finds no rule (`first` is None) and changes nothing, so every row comes out the same.

Killed (33): the row-unknown refusal's words "One of the 2 rows left out." (`_33`); a row on the start day fits (`_42`, `<=`); the row added keeps the file's id and memo (`_61`, `_63`, `_67`, `_69`); made by who added it (`_73`, `createdById`, note 13a) and the kept row let go by them (`_82`, `deletedById`); the import counts them on top of what it added, 2 + 2 = 4 (`_83`); the payment linked to its other half in the owner's checking (`_87`); the Activity entry's kind, actor, subject, owner and whole detail (`_101`–`_105`, `_109`–`_126`), and its text on the account's Activity, "Jane imported 2 new transactions into Home".

Proof: `pguerrant/MoolaKata:48341163380`: killed 33, survived 3 (the three queued). A scratch-copy trial of all 36 (the unchanged module passed and a deliberately broken one failed first) gave the same split beforehand.

Doubts:
1. The Activity detail's `matched`, `changed` and `format` (`_119`–`_126`: their keys and the 0s) are pinned with the whole detail as `_apply_import` writes the same shape, so the entry says what the import did (S10.8), and counted killed, as other lanes pinned Activity detail whole. No screen reads them today (`ui/activity.render` reads only `added`); if you'd rather queue them `equivalent:` ("unread detail"), that moves 8 from killed to queued.
2. The import and its kept rows are made in the database rather than by uploading a file (as `test_loans_routes.py` does), to keep the test under a second; the rows are built by `ledger.left_out`, the function the import itself uses.

## Batch 42

Store's re-run `repos/ledger.py` (note 42); `_add_row`, 40 survivors. The branch's `repos/ledger.py` is the same as 242f5840 (note 25). Note 43 confirms batch 41's Activity detail pinned whole.

Files: `web/server/tests/test_repos_ledger_add_row.py` (new; 3 tests: `test_a_files_trade_row_is_kept_as_it_reads_with_its_lot`, `test_a_reward_is_a_lot_worth_its_coins_that_day_else_one_without_a_basis`, `test_a_deposit_to_a_retirement_account_is_a_contribution_of_its_year`, with helpers `_account`, `_instrument`, `_fields`, `_lot`). `_add_row` called directly (note 2) on real records made in the `unscoped` session (a brokerage on `hifo`, a crypto exchange, an IRA and a checking, each with an import; VTI and BTC instruments): every field of each transaction it makes and every lot. No stubs.

Counts: killed 40, standing 0, queued 0, bug 0, still left 0 (40).

Killed (40): the payee shown with its spaces made single and the file's own kept (`_7`, `_27`, `_46`); memo, price, dividend type, split ratio (`_9`, `_29`, `_12`, `_32`, `_14`, `_34`, `_15`, `_35`); fees as the file gives them, 0 for a trade it gives none (buy, sell, reinvest, reward), none for a dividend, split or deposit (`_13`, `_33`, `_49`–`_53`, `_55`); `createdById` (`_19`, note 13a); a sale's lot method the account's, a buy's none (`_57`); a retirement deposit's contribution year, none for a withdrawal or a checking deposit (`_21`, `_41`, `_59`, `_61`–`_64`); a lot for each buy, reinvestment and reward (`_70`–`_73`, `_76`, `_77`); a reward's basis its coins' value to the cent, missing without a price (`_79`–`_83`, `_85`).

Proof: `pguerrant/MoolaKata:48347456077`: killed 40. A scratch-copy trial of all 40 (with batch 41's test too; the unchanged module passed, a deliberately broken one failed, and every changed module compiled) gave the same beforehand.

Doubts:
1. Plain fields like the payee and memo survived the run, so no test the run gave `_add_row` read them (why not, unchecked: the import tests mostly upload a file through a job). Settled by a direct call, which reaches every change in this process, not as `process:`.

## Batch 43

Store's re-run `repos/ledger.py` (note 42); `_held_one_way` (8), `_stock_legs` (6), `_settle` (26), 40 survivors. The branch's `repos/ledger.py` is the same as 242f5840 (note 25).

Files (new, one per function, note 42):
- `web/server/tests/test_repos_ledger_held_one_way.py` (4 tests: `test_a_files_buy_to_open_meeting_its_contract_held_short_refuses_the_file`, `test_a_files_sell_to_open_meeting_its_contract_held_long_refuses_the_file`, `test_a_file_is_refused_only_for_what_it_leaves_meeting_the_other_way`, `test_an_option_the_file_names_that_is_no_contract_isnt_held_one_way`): files imported through `ledger.apply_import` (a `ParsedFile`, as `test_ledger_imports.py` does); the refusal's whole text; the account's earlier conflict written with `ledger._add_row` on a hand-made import.
- `web/server/tests/test_repos_ledger_stock_legs.py` (1 test: `test_an_options_end_takes_the_stock_trade_it_names_else_one_of_its_shares_that_day`): `_stock_legs` called directly (note 2) on real contracts (`options.contract`).
- `web/server/tests/test_repos_ledger_settle.py` (3 tests: `test_an_options_end_is_settled_with_the_brokers_stock_trade_its_cash_fees_and_id`, `test_an_exercise_the_file_doesnt_describe_is_a_warning_and_its_trade_kept_as_the_files`, and the bug's xfail `test_an_options_end_the_account_doesnt_hold_is_named_as_people_read_its_contract`): files imported through `apply_import`; every field of each end and stock trade made, the lot's basis, the contracts left.

No stubs. Note 36: no test of this lane states behaviour a walk decision changes.

Counts: killed 28, standing 0, queued 11, bug 1, still left 0 (40).

Queued:
- `moolakata.store.repos.ledger.x__held_one_way__mutmut_19`: equivalent: `was` worked out when nothing meets the other way leaves `new` empty either way; only the work differs.
- `moolakata.store.repos.ledger.x__stock_legs__mutmut_19`: equivalent: `by_fit.get(None)` (or `get("")`) is None: `by_fit` holds only rows with an id.
- `moolakata.store.repos.ledger.x__stock_legs__mutmut_23`: equivalent: `instruments.get(None)` is None: a file's securities are keyed by their own non-empty keys.
- `moolakata.store.repos.ledger.x__settle__mutmut_3`: equivalent: as `_stock_legs_23`.
- `moolakata.store.repos.ledger.x__settle__mutmut_19`: remove: the Problem raised in `_settle` is caught at once and only its detail read; its status and code nothing reads (note 39's pattern: the warning's words in place of the raise).
- `moolakata.store.repos.ledger.x__settle__mutmut_20`: remove: as `_19` (the code).
- `moolakata.store.repos.ledger.x__settle__mutmut_25`: remove: as `_19` (the status).
- `moolakata.store.repos.ledger.x__settle__mutmut_26`: remove: as `_19` (the code).
- `moolakata.store.repos.ledger.x__settle__mutmut_27`: remove: as `_19` (the code).
- `moolakata.store.repos.ledger.x__settle__mutmut_104`: equivalent: `or diff` only adds a sale with a difference, and a sale makes no lot (`options.settle` makes one for a buy alone), so the lot read is None; a buy with no difference takes 0 off its basis.
- `moolakata.store.repos.ledger.x__settle__mutmut_113`: remove: `options.settle` always makes a buy's lot, with a basis (`cash - extra_part`), so neither half of the guard is ever false.

Bug:
- `moolakata.store.repos.ledger.x__settle__mutmut_54`: bug: an option's end that can't be settled is named in the import's warning by its stored symbol, `AAPL 18DEC26 250 C expired on …`, not as the server's words name a contract (S2.1, `options.shown`; the warning beside it, "its stock trade was imported before", uses `shown`). Test `test_repos_ledger_settle.py::test_an_options_end_the_account_doesnt_hold_is_named_as_people_read_its_contract` (xfail strict); it kills `_54` once fixed.

Killed (28): the refusal's words "bought"/"sold" by the trade's kind (`held_one_way_35`, `_37`, `_38`, `_40`, `_41`); a file refused only for what it leaves meeting the other way, not a conflict the account had before (`_18`); only a contract held one way (`_3`); a RELFITID naming no stock trade takes nothing (`stock_legs_2`), a fallback trade that day only (`_51`), one end each (`_53`), none found none (`_48`); the exercise's warning words (`settle_16`, `_17`); the end and stock trade made by who imported it (`_33`), the file's contracts, not all held (`_38`, `_45`); the kept trade of an unsettled end by who imported it, on its instrument, with its lot (`_67`, `_70`, `_77`); a sale's broker trade taken too (`_89`, `_90`); an end without a broker trade at the strike (`_91`); the broker trade's fees, 0 for none (`_97`–`_100`, `_102`), and its import (`_103`).

Proof: `pguerrant/MoolaKata:48360085722`: killed 28, survived 12 (the 11 queued and the bug's `_54`). A scratch-copy trial of all 40 (the unchanged module passed and a deliberately broken one failed first) gave the same split beforehand.

Doubts:
1. `held_one_way_3` is killed by a test that an option the file names without an OCC ticker (no contract, kept by its name, as `test_ledger_imports.py` pins) is taken when traded to open both ways: S3.2 says a *contract* is held one way, and the code's filter says so. If such an option should be held one way too, that test becomes a bug's xfail and `_3` its bug.
2. `held_one_way_18` is killed with a conflict the account already holds, written with `_add_row` (as rows kept from before the rule); whether such rows can arise today (a deleted close leaving a later open meeting the other way) is unchecked. If not, a `shape:` line goes beside it (note 3).
3. An assignment or exercise settled without a broker trade in the file makes its stock trade with no `importId` (only the end gets one; with a broker trade, `_settle` sets it). The test reads it through `optionTransactionId` and doesn't pin that; say if the trade should carry the import.

Rulings on batch 43 (coordinator, Dec 9):
- The bug `x__settle__mutmut_54` is #873; its xfail's reason now cites it (committed with batch 44).
- Doubt 1 stands: S3.2 holds a contract one way.
- Doubt 2: a save does make the held conflict `held_one_way_18`'s test writes: buy to open 1, sell to close it, sell to open 1, then delete the sale to close through the save (`DELETE` op on the `Txn`): answered 200, and the sale to open now meets the contract held long (Positions shows it closing the long). `ui/transactions.delete_txn` runs no held-one-way check (S3.2 names a trade's save, a move and a file, not a delete). So no `shape:` line; the kill stands. Whether such a delete should be refused is the coordinator's (see batch 44's doubts).
- Doubt 3: MoolaKata has no undoing of an import today (no route, no save kind, no requirement text found for it: the Import table is soft-deleting but nothing deletes one). The test states the ruling in the terms the code has, an import's transactions (`ledger.txns_made`): `test_repos_ledger_settle.py::test_the_stock_trade_an_imports_settling_makes_is_the_imports`, xfail(strict=True): an exercise the file settles without the broker's stock trade makes that trade with no `importId`, so it is not the import's; with the broker's trade it is. Bug for the coordinator to file.

## Batch 44

Store's re-run `repos/ledger.py` (note 42); `txns_made` (5), `_typed_half` (9), `_loose_key` (2), `_payee` (2), `search_instruments` (8), 28 survivors. The branch's `repos/ledger.py` is the same as 242f5840 (note 25).

Files (new, one per function, note 42; and batch 43's rulings):
- `web/server/tests/test_repos_ledger_txns_made.py` (1 test: `test_an_imports_transactions_are_its_rows_still_there`): two imports through `ledger.apply_import`, a row typed by hand, one imported row deleted; `txns_made` of each import.
- `web/server/tests/test_repos_ledger_typed_half.py` (3 tests: `test_a_files_row_is_the_closest_typed_half_of_its_amount_within_the_days`, `test_a_typed_half_exactly_the_days_away_is_the_files_row`, `test_two_typed_halves_as_close_are_neither_and_none_is_none`): `_typed_half` called directly (note 2) on transient `Transaction` records and a parsed `Row`.
- `web/server/tests/test_repos_ledger_loose_key.py` (2 tests, one parametrized: `test_a_row_without_an_id_is_the_one_there_whatever_its_payees_case`, `test_a_row_without_an_id_with_another_payee_is_another_row`; and the bug's xfail `test_a_payee_written_with_ss_for_its_sharp_s_is_the_same_payee`): CSV rows without ids imported twice through `apply_import`.
- `web/server/tests/test_repos_ledger_search_instruments.py` (1 test: `test_an_instrument_is_found_by_its_symbol_or_name_in_symbol_order`; and the bug's xfail `test_a_name_with_a_letter_past_a_to_z_is_found_as_it_is_written`): `search_instruments` called directly in the `unscoped` session on instruments made there (one deleted by hand), each search read with `PRAGMA reverse_unordered_selects` off and on (note 16a).
- `web/server/tests/test_repos_ledger_settle.py`: #873 in the `_54` bug's xfail reason; batch 43 doubt 3's xfail (above), outside this batch's counts.

`_payee`'s two are killed by batch 42's `test_a_files_trade_row_is_kept_as_it_reads_with_its_lot` (its payee `"  VANGUARD   TOTAL "` kept as `VANGUARD TOTAL`), which the fresh run didn't have. No stubs.

Counts: killed 21, standing 0, queued 5, bug 2, still left 0 (28).

Queued:
- `moolakata.store.repos.ledger.x__typed_half__mutmut_20`: equivalent: `near[:3]` in place of `near[:2]` only adds a third gap, which nothing reads (`gap[0]`, `gap[1]`, `len(gap) > 1` are the same).
- `moolakata.store.repos.ledger.x__loose_key__mutmut_4`: equivalent: `payee or "XXXX"` differs only for a payee that is the tool's placeholder text against none (note 13b); a blank and a missing payee still meet.
- `moolakata.store.repos.ledger.x_search_instruments__mutmut_1`: mark: the default of 20 found is a tuning value no requirement names (note 14); the route takes the default.
- `moolakata.store.repos.ledger.x_search_instruments__mutmut_6`: mark: as `_1`, the bound itself (no limit at all).
- `moolakata.store.repos.ledger.x_search_instruments__mutmut_21`: equivalent: SQLite's `upper()` and `lower()` change only the letters A to Z, which `LIKE` matches in either case already, so `upper(name)`, `lower(name)` (and `name` itself) match a query the same; the `func.upper` does nothing under SQLite.

Bug (each also shows killed in the proof: the change makes its xfail pass, which strict counts a failure):
- `moolakata.store.repos.ledger.x__loose_key__mutmut_2`: bug: a file's row without an id is matched to the row there by its payee `lower()`ed, so a payee written with SS for its ß (`Bäckerei Hauptstraße`, `BÄCKEREI HAUPTSTRASSE`) is another payee and the row is added a second time; `casefold()` matches them. Test `test_repos_ledger_loose_key.py::test_a_payee_written_with_ss_for_its_sharp_s_is_the_same_payee` (xfail strict). The plain tests don't tell `upper()` from `lower()` (checked by a trial), so the xfail is what catches `_2`.
- `moolakata.store.repos.ledger.x_search_instruments__mutmut_3`: bug: the query is upper-cased in Python (`SOCIÉTÉ`) but SQLite's `upper()` leaves a name's letters past A to Z (`SOCIéTé`) and `LIKE` folds only A to Z, so `Société Générale` isn't found by `Société` typed as written. Test `test_repos_ledger_search_instruments.py::test_a_name_with_a_letter_past_a_to_z_is_found_as_it_is_written` (xfail strict); as `_2`, the xfail is what catches `_3`.

Killed (21): an import's transactions are its own (`txns_made_3`, `_5`, `_8`) and still there (`_4`, `_9`); a typed half is of the row's amount in cents (`typed_half_8`), up to the days away exactly (`_13`), the nearer of two (`_5`, `_7`, `_14`), none when two are as close (`_26`, `_27`, `_28`); the payee's spaces made single, none for none (`payee_1`, `_4`); an instrument found by its name (`search_instruments_15`, `_17`, `_20`), only those matching (`_11`), in symbol order (`_7`), never a deleted one (`_10`).

Killed, with a line for the owner (note 3):
- `txns_made` (all 5): remove: its one caller (`_apply_import`) asks, of an import just made, whether it made a row with an instrument, to work out wash sales; `any(t.instrumentId for t in added)` says that without the query, and no row of a new import is deleted yet.
- `x_search_instruments__mutmut_10`: shape: no code deletes an instrument (the table is soft-deleting, the deleted filter is its only one: a scoped read shows a deleted instrument, checked), so the filter guards a row no save makes.

Proof: `pguerrant/MoolaKata:48373686827`: killed 23, survived 5 (the five queued; the 23 are the 21 killed and the two bugs' changes, caught by their strict xfails). A scratch-copy trial of all 28 (the unchanged module passed and a deliberately broken one failed first) gave the same split beforehand.

Doubts:
1. The two bugs are small (letters past A to Z in a payee or an instrument's name) but real answers: a duplicate row from a file, an instrument not found by its name. If the owner rules `lower()` (and A-to-Z-only search) is the rule, each xfail becomes a plain pin of today's answer, which kills `_2` and `_3` the same.
2. Batch 43 doubt 2 found that deleting a trade to close through the save is answered 200 even when it leaves a later trade to open meeting the contract held the other way; S3.2 refuses that for a trade's save, a move and a file, not a delete. If a delete should be refused too, it's a bug for the coordinator (no test written: it's not this batch's code).
3. Batch 43 doubt 3's ruling assumed undoing an import; there is none in the code or the requirements. The xfail states the import's transactions include the stock trade its settling made; if undoing an import is meant as a feature to come, it's a `gap`, and the xfail's reason may want rewording when filed.
4. `search_instruments`' route (`GET /ui/api/instruments`) is called by tests and no screen in `web/ui` (searched); the `mark:` lines for its bound assume it stays.
