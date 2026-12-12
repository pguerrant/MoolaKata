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
