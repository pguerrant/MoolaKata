# Relay progress: settling mutation survivors, lane 19

Batches 18 to 34 of area links (docs/relay/batch-N.txt; the area's batches are numbered across lanes 18 to 20): `moolakata/links/keys.py`, `moolakata/links/lifecycle.py`, `moolakata/links/manage.py`, `moolakata/links/peers.py`, `moolakata/links/receive.py`, `moolakata/links/routes.py`, `moolakata/links/sealed.py`; whole functions of about 40 survivors, a function with more a batch of its own, 600 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed) (no module of the area is stale). Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on pguerrant/MoolaKata.

## Batch 18

Files: `web/server/tests/test_link_keys.py` (new: `test_a_keys_text_is_base64url_without_padding_and_reads_back` (two, one and no padding characters, a text ending in `X`, the URL-safe alphabet), `test_a_fingerprint_is_shown_to_admins_as_its_first_four_groups_of_four`, `test_the_link_key_is_made_once_and_sealed_naming_who_made_it` (the secret's `setById`, notes 13a), `test_the_link_key_once_made_is_opened_while_another_write_holds_the_lock` (S13.7.5.4: under the change that always opens a write, it waits the 10-second busy timeout and fails), `test_the_link_keys_public_half_is_worked_out_once_and_held`); `web/server/tests/test_link_manage.py` (new, for `links/manage.py`: `test_a_directory_lists_this_servers_active_users_by_name_each_whole`, every field of each user, a switched-off and a removed local user left out, read in both row orders); `web/server/tests/test_lifecycle.py` (`test_every_state_and_event` pins the broken mark as a bool; new `test_an_event_a_links_state_doesnt_allow_is_refused_in_words_naming_the_state`, `test_a_links_broken_mark_keeps_when_it_was_first_found_until_a_good_call`, `test_a_link_put_aside_for_a_new_one_is_ended_and_removed_by_the_admin_who_linked_again` (`deletedById`, notes 13a), on plain `Link` rows with the clock fixed). No stubs.

Counts (40): killed 34, standing 0, queued 6, bug 0, still left 0.

Queued:

- `moolakata.links.keys.x_unb64__mutmut_6` (line 26, `+len(s) % 4`): equivalent: for any base64url text the two paddings decode alike (a length of 2 mod 4 pads 2 either way; 3 mod 4 pads 1 or 3, and the excess is ignored; 1 mod 4 is refused either way). They differ only on text holding characters outside the alphabet, which non-strict decoding drops, so whether it is refused is an accident of the count either way (strict decoding, `validate=True`, would be a code change).
- `moolakata.links.keys.x_signing_key__mutmut_1` (line 63), `moolakata.links.keys.x_signing_key__mutmut_13` (line 67), `unscoped=None`: equivalent: unread text: the reason only names why the session reads as the server; `Secret` has no access view, so a session naming neither user nor reason reads and writes it alike.
- `moolakata.links.keys.x_own_public__mutmut_6` (line 74, `getattr(srv, "link_public", )`): remove: the default restates the Server's own `link_public: ... = None` (app.py), so `getattr` never falls back; `srv.link_public` says the same.
- `moolakata.links.lifecycle.x_start__mutmut_1`, `moolakata.links.lifecycle.x_start__mutmut_6` (line 94, `step(None, None|True, event)`): equivalent: `start` returns only the state, and from no state (`invite`, `join-here`, any other refused) the state never depends on the broken mark.

Also queued, though killed (notes item 3):

- `moolakata.links.manage.x_directory__mutmut_7` (line 49, `User.deleted == false()` dropped): shape: nothing removes a user of this server's own (only linked users are removed, and `User.linkId.is_(None)` already leaves them out), so the filter guards a shape nothing makes; killed by a local user marked removed in the test. The exchange reads unscoped, so no access view applies it (not the standing filter kind). Keep it as the query's statement, or remove it.

Proof: `pguerrant/MoolaKata:47343663147`, killed 34, survived 6 (exactly the 6 queued), in about 70 minutes.

Doubts:

- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly the 6 queued survived.
- Notes 16a: the directory orders by display name alone, so two users of one name (told apart by birth year, S10.10.3) tie. I wrote the `xfail(strict=True)` test for it, but it passed: SQLite's sorter (`USE TEMP B-TREE FOR ORDER BY`) gives tied rows the same order with `reverse_unordered_selects` off and on, so no test shows the tie resting on row order, and I dropped it. The sort still names no key ending on an id (#778).
- `x_step__mutmut_42` (`marked = None`) changes nothing a caller does (`apply` reads the mark only for truth); it is killed by pinning `Step.broken` as the bool it is declared, which may be read as pinning a type rather than a rule.
- `test_link_keys.py` and `test_link_manage.py` are new for this lane's modules (`test_keys.py` is the master keys'; `test_link_parts.py` and `test_links.py` are shared across the links lanes), so later batches of this lane can add to them.
