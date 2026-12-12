# Lane 35 progress: connector, importers, keys (and auth later)

## Batch 1

Files: `web/server/tests/test_connector.py`, `web/server/tests/test_importers.py`,
`web/server/tests/test_statements.py` (commit 016d9e79).

Counts (42): killed 33, standing 0, queued 9, bug 0, still left 0.

Killed: `x_parts__mutmut_14`; `x_code_out__mutmut_9`, `_10`; `x_unpair__mutmut_40`;
`x_read__mutmut_221`; `x__kind__mutmut_1`; `x__reinvested__mutmut_17`, `_18`, `_21`, `_26`, `_27`,
`_30`, `_35`, `_36`, `_44`; `x__text__mutmut_2`, `_4` to `_13`; `x__splits__mutmut_19`, `_20`, `_38`;
`x__zero__mutmut_6`, `_7`; `x__amounts__mutmut_3`; `x__balance__mutmut_9`.

Beside a kill (notes 3):

- `moolakata.importers.csvfile.x__kind__mutmut_1`: remove: `_kind`'s default `side=0`; its one
  caller (`read`) always passes the row's side. Killed by a direct test of the rule (no side: a $0
  row is a withdrawal).

Queued:

- `moolakata.connector.manage.x_answer_pair__mutmut_8`: equivalent: placeholder (note 13b):
  `decode_code("XXXX")` is None as `decode_code("")` is (no `mkp1.`), the same `code-used`.
- `moolakata.importers.brokerage.x__numbers__mutmut_16`: equivalent: placeholder (note 13b):
  NUMBER never matches an X, so stripping X's strips nothing more.
- `moolakata.importers.csvfile.x_read__mutmut_220`: equivalent: `quantity >= 0` for `> 0`; a
  quantity of 0 never reaches it (`and quantity` passes only one that isn't 0).
- `moolakata.importers.csvfile.x__reinvested__mutmut_4`: equivalent: placeholder (note 13b): no
  distribution word is in "xxxx".
- `moolakata.importers.csvfile.x__dividend_type__mutmut_9`: equivalent: placeholder (note 13b): no
  DIVIDEND_TYPES word is in "xxxx".
- `moolakata.importers.csvfile.x__action_kind__mutmut_4`: equivalent: placeholder (note 13b): no
  ACTIONS word is in "xxxx".
- `moolakata.importers.ofx.x__splits__mutmut_7`: shape: a SECINFO without SECID/UNIQUEID is keyed
  "" (or "XXXX"); it differs only when a split also names no security. ofxtools refuses such a
  file, but `_splits` reads first: make a security-less SECINFO/SPLIT impossible here (refuse a
  split naming no security in its own words) or drop the `or ""`.
- `moolakata.importers.ofx.x__splits__mutmut_45`: shape: a SPLIT without SECID/UNIQUEID is refused
  today as "'s split gives 0:1. …" (no name), the mutant as "XXXX's split …"; the same decision as
  `_splits__mutmut_7`. Not pinned: today's words name nothing.
- `moolakata.importers.ofx.x__whole_contracts__mutmut_3`: remove: the `if r.security else None`
  guard; `out.securities` has only text keys, so `.get(None)` is None already.

Proof: `pguerrant/MoolaKata:48922340774`: killed 33, survived 9 (the 9 queued).

Doubts:

1. `x_code_out__mutmut_9` (`Connector.deleted == false()`): `code_out`'s only caller today is
   Settings › Connector's view, in the admin's session, whose access view also leaves deleted
   rows out, so it could read as "standing: filter". Counted killed as `manage.paired` and
   `current` were (an unscoped test: manage's lookups are the server's, read unscoped).

## Batch 2

Files: `web/server/tests/test_connections.py`, `web/server/tests/test_import_routes.py`,
`web/server/tests/test_connector.py` (commit 84c7c5d6).

Counts (18): killed 7, standing 2, queued 6, bug 3, still left 0.

Killed: `x__check_settings__mutmut_13`, `_19`, `_20`, `_21`; `x__apply__mutmut_5`, `_10`;
`x__import_row__mutmut_4`.

Standing:

- `moolakata.ui.connector.x_view__mutmut_62`: standing: filter: `Connection.deleted == false()`;
  `view` runs only in the admin's session, and Connection's access view leaves deleted rows out.
- `moolakata.ui.imports.x__present__mutmut_11`: standing: filter: `Transaction.deleted == false()`;
  every caller of `_present` reads in the user's session, whose access view leaves deleted rows
  out.

Queued:

- `moolakata.keys.files.x_open_stream__mutmut_24`: equivalent: `head` is checked to be exactly
  HEADER (79) bytes, so `head[75:80]` is `head[75:79]`.
- `moolakata.keys.files.x_open_stream__mutmut_31`: equivalent: CHUNK (65,536) packs to the same
  four bytes as `>i` and `>I`.
- `moolakata.ui.connections.x__check_settings__mutmut_52`: equivalent: `continue` to `break` after
  `out[key] = int(v)`; `days` is ofx-direct's last setting, so a break there ends the loop as
  continue does. (Group b: its round test,
  `test_an_ofx_connections_days_are_1_to_90_and_its_settings_refused_all_at_once`, still exists
  unchanged. #885 (609753c0) rewrote `_check_settings`, so mutmut_52 names a different change now.)
- `moolakata.ui.imports.x__parse__mutmut_13`: equivalent: placeholder (note 13b): it differs only
  for a layout saved under institution "" or "XXXX". No layout is saved under "" (a layout is
  learned only when there is an institution, `_institution_key`'s `if not key: return`, S1.3.3.8).
- `moolakata.ui.imports.x__run_brokerage__mutmut_44`: equivalent: placeholder (note 13b), the same
  as `_parse__mutmut_13` (the brokerage learn saves only `if key`).
- `moolakata.ui.imports.x__keep__mutmut_2`: equivalent: `method` "" for None. It is read only with
  lines (`kept_unread`'s `method or "text"`), and lines come only from `_read`, which sets it.

Bug:

- `moolakata.ui.connector.x_view__mutmut_46`, `_49`, `_50`: bug: a lone pairing (no connector
  paired) whose code has expired still shows on Settings › Connector as state `pairing` with its
  past `codeExpiresAt`, which the screen shows as a "code out" that "expires" at a time gone by.
  From the code's expiry no pairing waits for it (the rule `manage.code_out` and the replacement
  code already follow, S16.18; every expiry counts from its instant on). The changes differ from
  the code only for that expired pairing, so the right answer kills them once fixed. Test:
  `tests/test_connector.py::test_from_its_codes_expiry_a_lone_pairing_shows_no_connector`
  (xfail strict: expects state `none` and no `codeExpiresAt`). A fix, probably: `manage.current`
  leaves out a pairing whose code has expired, and `view` takes `code_out` alone.

Proof: `pguerrant/MoolaKata:48925940299`: killed 7, survived 11 (the 2 standing, 6 queued, 3 bug).

Doubts:

1. The bug's right answer is my reading: an expired lone pairing reads as no connector paired
   (state `none`). The owner may want a "code expired" state instead. Then the xfail's expected
   state changes, and the three changes still go with it.

## Batch 3

Auth's survivors (`lane-35-auth.names`, 35), and keys' `master.hkdf` change added to lane 35's own
list (1). Files: `web/server/tests/test_users.py`, `test_sign_in_edges.py`, `test_users_edges.py`,
`test_twostep.py`, `test_auth_edges.py` (commit 11379f40). In `test_users.py`, the admins test's
world is now `_admins_world`, which the new tests share.

Counts (36): killed 3, killed (local) 23, standing 0, queued 10, bug 0, still left 0.

Killed (proof): `x_group_ids__mutmut_14`; `x_username_held__mutmut_11`, `_12`.

Killed (local), from a scratch-copy trial (every-test functions, left out of the proof). The
proof is pending: memory.

- `moolakata.auth.passwords.x_verify__mutmut_2`, `x_verify__mutmut_6`
- `moolakata.auth.users.x_admins_group__mutmut_5`, `x_admins_group__mutmut_6`
- `moolakata.auth.users.x_is_admin__mutmut_10`, `_11`, `_12`, `_13`, `_14`, `_15`
- `moolakata.auth.users.x_by_login__mutmut_15`, `x_by_login__mutmut_16`
- `moolakata.auth.users.x_make_first_admin__mutmut_55`
- `moolakata.auth.users.x__email_problems__mutmut_8`, `_29`, `_30`, `_41`, `_49`, `_50`, `_51`
- `moolakata.ui.session.x_info__mutmut_45`
- `moolakata.ui.session.x__signed_in__mutmut_33`
- `moolakata.ui.session.x__note_address__mutmut_13`

Queued:

- `moolakata.keys.master.x_hkdf__mutmut_8`: equivalent: `salt=None` left out. HKDF's `salt`
  defaults to None (cryptography 50.0.2), so the keys derived are the same.
- `moolakata.auth.passwords.x_verify__mutmut_4`, `_5`: equivalent: unread text (note 4): the
  timing dummy's own words. A stored hash of None fails whatever they are; the dummy only spends
  the time.
- `moolakata.auth.users.x_group_ids__mutmut_16`, `_18`: equivalent: `.join(Group, None)` and
  `.join(Group)` take the join from UserGroup's one foreign key to Group, the same
  `Group.id == UserGroup.groupId`.
- `moolakata.auth.users.x_is_admin__mutmut_21`: equivalent: the same join, inferred.
- `moolakata.auth.users.x_username_held__mutmut_22`, `_23`: equivalent: unread text (note 4):
  the `unscoped` reason.
- `moolakata.auth.users.x__setup_problems__mutmut_28`: remove: `_setup_problems`'s `user_id`. Its
  one caller (`make_first_admin`) passes None.
- `moolakata.ui.session.x__note_address__mutmut_3`: equivalent: placeholder (note 13b):
  `ip_address("XXXX")` refuses as `ip_address("")` does.

Proof: `pguerrant/MoolaKata:48970828790` (`batch-3-proof.names`, the 7 not every-test): killed 3,
survived 4 (queued).

Proof pending: memory: the 23 under "Killed (local)" above.

Doubts:

1. The round's catcher named for `hkdf__mutmut_8`, `is_admin__mutmut_11`, `_12`,
   `_setup_problems__mutmut_28`, `info__mutmut_45` and `_note_address__mutmut_13` is a
   `test_import_corpus.py::test_every_import_keeps` case. That test still exists, and these
   functions are every-test, so the "catch" was most likely the job's stop. `hkdf__mutmut_8` and
   `_setup_problems__mutmut_28` can't differ today (above).
2. `admins_group__mutmut_6` (deleted Admins group) is killed by a test that marks the built-in
   group deleted directly (notes 22). The app never deletes it.
3. `test_twostep.py` and the `test_users*.py`/`test_auth_edges.py` files were lane 27's (note 26).
   Lane 27 is finished, and no other lane in this round has auth.
