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

## Batch 19

Files: `web/server/tests/test_link_manage.py` (added: `test_a_certificate_key_presented_unannounced_waits_for_an_admin_and_the_link_says_so` (the offered key, the link's error and since when it failed, kept from an earlier failure; accepting pins it, clears the failure, and records `link.certificate-accepted` for admins naming the admin), `test_a_peer_with_no_link_with_this_one_marks_the_link_broken_and_says_what_to_do` (the broken mark, the link's words, since when; an ended link takes no mark but says so, and the caller gets the peer's `not-linked`), `test_an_answer_over_the_pinned_certificate_keeps_it_and_one_over_the_announced_pins_it`, `test_an_announcement_of_no_new_certificate_key_changes_nothing`, `test_a_new_certificate_is_told_to_each_active_or_paused_link_not_yet_told_it` (every state, a link told an older key, one told this key, a removed link), `test_a_link_that_cant_be_told_now_keeps_none_of_the_others_from_being_told`, `test_an_invitation_is_a_link_waiting_for_the_other_server_and_a_code_shown_once` (the code's fields, the link row, `createdById` and the link key's `setById`, notes 13a, and the `link.invited` activity)). Stubs: the peer's side of a call at `client.call` (the network's edge; it answers, refuses, or names the pinned certificate key an answer came over) and `certs.own_key_read` (reads this server's certificate over the network), with the clock fixed; links, users, secrets and activity are real rows.

Counts (40): killed 31, standing 0, queued 9, bug 0, still left 0.

Queued:

- `moolakata.links.manage.x_encode_code__mutmut_14`, `moolakata.links.manage.x_encode_code__mutmut_16` (line 75, `separators` dropped): mark: the JSON's spacing inside a link code is a choice no requirement names (link-protocol.md §4.1 names its fields only); the code decodes to the same object either way, only longer to copy.
- `moolakata.links.manage.x_call__mutmut_29` (line 119, `and e.offered` → `or`): shape: `offered` is set only by `client._unreachable`, always with `certificate-changed`, from the key the peer's TLS presented; it is empty only when the peer presented no certificate at all, which a TLS server under the default contexts can't. (Were it to happen, the original records nothing on the link, and `exchange` re-raises `certificate-changed` unrecorded, trusting `call` to have recorded it.)
- `moolakata.links.manage.x_call__mutmut_50`, `moolakata.links.manage.x_call__mutmut_51` (line 125, the `/link/v1/end` path's text): remove: only `set_state` calls `/link/v1/end`, after the link has ended here; `link-ended` on an ended link is no new end (`lifecycle`: ended → ended, `ended` false), so `ended_by_peer` returns at once and the guard restates it.
- `moolakata.links.manage.x_announce_certificate__mutmut_15` (line 190, `Link.deleted == false()` dropped): remove: `call`'s `_get` refuses a removed link as `not-found`, a LinkError passed over like an unreachable peer, so no removed link is called or counted either way; and a removed link is always ended (only `link-again` removes one), which the state filter leaves out. The test keeps a removed link untold.
- `moolakata.links.manage.x_invite__mutmut_9` (line 229, `unscoped=None`): equivalent: unread text: the reason only names why the session reads as the server; a session naming neither user nor reason is unscoped all the same (`db._scope`).
- `moolakata.links.manage.x_invite__mutmut_37`, `moolakata.links.manage.x_invite__mutmut_38` (line 239, `token_urlsafe(24)` → default (32) or 25): mark: the one-time secret's size is a choice no requirement names (S11.1.1 and §4.1 say "a one-time secret"); any of these sizes is as good a secret (notes 14).

Proof: `pguerrant/MoolaKata:47357547735`, killed 31, survived 9 (exactly the 9 queued), in about 60 minutes.

Doubts:

- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly the 9 queued survived.
- `x_call__mutmut_29`'s shape hides a possible gap: a `certificate-changed` with no key offered would leave the link showing nothing (see its line). Queued as a shape, not a bug, since nothing makes it.
- The stub at `client.call` stands for the peer; `test_links.py`'s two-server `Wire` could serve instead, but it is shared across the links lanes and slower, and these rules are `manage`'s alone.

## Batch 20

Files: `web/server/tests/test_link_manage.py` (added: `test_joining_checks_the_inviters_key_then_asks_it_to_link_and_waits_for_its_admin` (the hello's and the join's pinned certificate key from the code's `t`, the join's body with this server's own key, every field of the new link, `createdById` (notes 13a), `lastOkAt`, and the `link.requested` activity naming the admin), `test_joining_a_server_whose_certificate_is_public_pins_no_key` (a code with no `t`, and with a `t` that isn't a fingerprint; this server's own certificate public: no `t` sent), `test_a_server_without_the_key_the_code_names_is_sent_nothing` (another key, and a hello with no key: the refusal's code and words, nothing sent, no link), `test_joining_a_server_already_linked_is_refused_before_anything_is_sent`, `test_joining_again_puts_the_old_link_aside_removed_by_the_admin_who_joined` (ended, and broken active: `deletedById`, notes 13a, and `link.ended` for the broken one)). The file's `Peer` stand-in now also keeps the pins each call was given, and `_link` takes a `peerKey`. Stubs: the inviter's unsigned hello at `client.hello` (the network's edge), with `client.call` and `certs.own_key_read` as in batch 19 and the clock fixed; links, users, settings and activity are real rows, and `receive.forget` runs for real.

Counts (43): killed 42, standing 0, queued 1, bug 0, still left 0.

Queued:

- `moolakata.links.manage.x_join__mutmut_29` (line 263, `hi.get("key", "XXXX")`): equivalent: a hello with no key is refused as `fingerprint-mismatch` either way (the empty key's fingerprint and `XXXX`'s are neither a code's); it differs only for a code naming the fingerprint of the bytes `XXXX` decodes to, data made from the tool's placeholder (notes 13b).

Proof: `pguerrant/MoolaKata:47369333804`, killed 42, survived 1 (exactly the 1 queued), in about 55 minutes.

Doubts:

- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly the 1 queued survived.
- `x_join__mutmut_24` and `_26` (the hello's key defaulting to None) are killed by a hello with no key, which today's code refuses as a fingerprint mismatch and the change as a TypeError; the test pins the refusal and its words, which the admin who joined sees (S11.1.2: B checks A's key against the fingerprint before it sends the code).
- PR #802 was still open at the batch's start (notes 17), so no merge of main was made.

## Batch 21

Files: `web/server/tests/test_link_manage.py` (added, for `answer_join`: an `invited` fixture (a real invitation through `manage.invite`, the clock fixed), `test_a_live_code_turns_its_invitation_into_a_request_from_the_joining_server` (with and without a certificate key `t`: every field of the link, its code forgotten (`codeHash` None), `lastOkAt`, the `link.request-received` activity for admins, and a second join with the spent code refused), `test_a_code_is_refused_from_the_instant_it_expires` (notes 9: at `codeExpiresAt` refused, a microsecond before taken), `test_a_code_answers_only_its_own_invitation_while_it_waits` (a code that is no invitation's with one waiting; an ended link and a removed invited link still holding their hashes, shapes nothing makes); for the directory: `test_a_peers_server_name_is_held_to_60_characters` (§4.2's bound: 60 kept, 61 refuses the directory in words naming the bound, the name kept before stays), `test_a_peers_user_with_an_empty_email_is_kept_with_none`). Stubs: only `certs.own_key_read` (reads this server's certificate over the network), as in batch 19; links, users, settings, secrets and activity are real rows. Before the batch, merged MojoKata main (eaa698f9, #802 merged; notes 17): no code of this area changed.

Counts (19): killed 17, standing 0, queued 2, bug 0, still left 0.

Queued:

- `moolakata.links.manage.x_answer_join__mutmut_6` (line 310, `body.get("code") or "XXXX"`): equivalent: a join with no code hashes `""` or `XXXX`; no invitation's hash is either's (`invite`'s secret is `token_urlsafe(24)`), so both are refused as `code-used`; they differ only for an invitation whose secret is the tool's placeholder (notes 13b).
- `moolakata.links.manage.x_answer_join__mutmut_42` (line 320, `body.get("address") or "XXXX"`): equivalent: a join with no address is refused by `client.checked_address` as `address-invalid`, in the same words, whether it reads `""` or `XXXX` (neither is `https://` with a host); no output differs.

Also queued, though killed (notes item 3):

- `moolakata.links.manage.x_answer_join__mutmut_16` (line 314, `Link.state == "invited"` dropped): shape: every way out of `invited` forgets the code (`answer_join` and `set_state`'s end set `codeHash` None; `link-again` never reaches an invitation, which has no peer key), so no link but a waiting invitation holds a hash and the filter restates that. Killed by an ended row built still holding one. Keep it as the query's statement, or remove it.
- `moolakata.links.manage.x_answer_join__mutmut_17` (line 314, `Link.deleted == false()` dropped): shape: only `link-again` removes a link, and only an ended one, so no invitation is removed; killed by an invited row built removed.

Proof: `pguerrant/MoolaKata:47380917346`, killed 17, survived 2 (exactly the 2 queued), in about 35 minutes.

Doubts:

- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; copy deleted after): exactly the 2 queued survived.
- `x_answer_join__mutmut_56` (`codeHash = ""`) is killed by pinning a spent code's hash as None. `""` matches no code's hash either, so a reused code is refused both ways; the test states "a spent code is forgotten, nothing of it kept", which may be read as pinning a representation (as `connector/manage.py` does, it also sets None).
- `x__text__mutmut_5` is killed by a peer's user sent with `email: ""` kept with no email (None). §4.2 says each field is "absent or null or within its bound"; `_text`'s docstring reads an empty one as absent, and the test pins that reading. If the owner would rather an empty email be refused or kept as `""`, the test changes with it.

## Batch 22

Files: `web/server/tests/test_link_manage.py`. Added for `apply_directory`: a `_remote_users` helper (each remote user's own fields and its person's) and `_apply`, then `test_a_peers_new_users_are_kept_as_remote_users_each_with_a_person_of_its_own`, `test_a_peers_user_is_updated_in_place_its_own_person_with_it` and `test_a_peers_user_joined_to_a_person_here_leaves_that_person_as_it_is`. The first covers a user listed twice before two others, and one named by username or by neither (`"?"`, its username its id), and pins `alertEmails` `"none"`. The third uses a real `people.join`. Added for `end_users`: `test_ending_a_link_removes_its_users_now_and_one_gone_before_stays_gone_since_then`, run through `set_state`. Added for `_with_key` and `_link_again`: `test_joining_a_server_whose_old_link_was_put_aside_leaves_that_one_as_it_was`, where the removed row keeps `deletedAt` and `deletedById` (notes 13a), and `test_linking_again_names_only_a_link_ended_now_for_its_copy_to_be_forgotten`, a direct test of the helper (notes 2). Batch 20's `test_joining_again_puts_the_old_link_aside_removed_by_the_admin_who_joined` now also pins the old link's `codeHash` as None. Stubs: the same as batches 19 and 20 (`client.call`, `client.hello` and `certs.own_key_read`, with the clock fixed). Links, users, people and activity are real rows, and `remove_link_shares` and `receive.forget` run for real.

Counts (37): killed 30, standing 0, queued 7, bug 0, still left 0.

Queued:

- `moolakata.links.manage.x_apply_directory__mutmut_21` (line 419, `now = None`), `moolakata.links.manage.x_apply_directory__mutmut_120`, `moolakata.links.manage.x_apply_directory__mutmut_122` (line 455, `mark_deleted(None, None)` and `mark_deleted(None, )`): equivalent: `mark_deleted` reads `clock.now()` when it is given no time, which is the same clock. The removal times differ only by the microseconds the loop takes on a running clock, and not at all on a fixed one.
- `moolakata.links.manage.x_end_users__mutmut_5` (line 480, `now = None`), `moolakata.links.manage.x_end_users__mutmut_14`, `moolakata.links.manage.x_end_users__mutmut_16` (line 482): equivalent: the same reason as `apply_directory`'s three above.
- `moolakata.links.manage.x_refused__mutmut_9` (line 472, `why[:500]` changed to `why[:501]`): mark: no requirement names the cap on a refusal's stored length (S11.7 and link-protocol.md say only that the link shows why), so it is a tuning value (notes 14).

Also queued, though killed (notes item 3):

- `moolakata.links.manage.x__link_again__mutmut_16` (line 509, `old.codeHash = ""`): remove: only an invitation holds a code. `answer_join` forgets it, a joiner's link never has one, and `link-again` never reaches an invitation (no peer key), so the line sets a hash that is already None. It is killed by pinning the put-aside link's `codeHash` as None, as batch 21 did for `answer_join`.
- `moolakata.links.manage.x__link_again__mutmut_32` (line 513, the id returned also for a link already ended): remove: the caller's `receive.forget` of a link already ended finds nothing to delete, because its end already forgot it (`set_state`, `ended_by_peer` and `answer_end` all call `forget`). Through `join` and `answer_join` no output differs, and the helper could return the id whenever it puts a link aside. It is killed by the direct test of the helper's return.

Proof: `pguerrant/MoolaKata:47390882175`, killed 30, survived 7 (exactly the 7 queued), in about 38 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes item 1) and deleted the copy afterwards. Exactly the 7 queued changes survived.
- The proof counts `_link_again`'s mutants 10, 13, 23 and 27 to 30 as killed. Batch 20's join test was already killing them, since the round's records predate it; this batch adds no test for them.
- Mutant 44 is killed by pinning `"?"` as the display name, and the person's name, of a remote user sent with neither a display name nor a username. The fallback is the code's own: §4.2 says nothing about a nameless user. If the owner wants such a user refused, or named some other way, the test changes with that decision.
- `_with_key`'s `Link.deleted == false()` (mutant 5) matters: without it, a join to a server whose old link was put aside re-removes that old row, under the new admin and at the new time. The test pins the old row's who and when as they were.

## Batch 23

Files: `web/server/tests/test_link_manage.py` (added: `test_approving_a_request_names_the_admin_and_tells_the_other_server_when_it_can` (`approvedById` and `approvedAt`, notes 13a, the `link.approved` activity naming the admin, the exchange made at once; a peer that can't be reached leaves the approval kept and the link failing since now), `test_a_link_paused_resumed_and_ended_says_so_naming_the_admin` (`pausedUntil` held while paused only, even when a resume or end is handed a time; each step's activity kind, actor and link), `test_an_invitation_withdrawn_forgets_its_code` (through batch 21's `invited` fixture), `test_a_link_ended_here_forgets_its_copy_and_its_copy_key`, `test_ending_a_link_tells_the_other_server_once_it_knows_of_the_link` (requested, pending, active and paused, each with the peer answering and unreachable; an invitation tells no one), `test_a_links_pulls_go_one_at_a_time_and_its_answers_never_wait_on_them` (a fresh `manage.Pulls()`, two threads held by events, no sleeps)). Stubs: as batches 19 to 22 (`client.call`, `certs.own_key_read`, the clock fixed); links, users, activity and `receive.forget` are real.

Counts (28): killed 27, standing 0, queued 1, bug 0, still left 0.

Queued:

- `moolakata.links.manage.x_exchange__mutmut_14` (line 611, `client.shown(str(e), None)`): equivalent: `said` is read only for truth (`if said`), and `""` and None are both false, so the failure's words are the same either way.

Also queued, though killed (notes item 3):

- `moolakata.links.manage.x_set_state__mutmut_35` (line 542, `until` kept whatever the state): remove: only the pause route passes `until` (`ui/links.py`; resume, end and `resume_due` pass none), so the condition restates the callers and `link.pausedUntil = until` would say the same. Killed by a resume and an end handed a time, which keep none: the rule that a link not paused has no pause end.

Proof: `pguerrant/MoolaKata:47399508015`, killed 27, survived 1 (exactly the 1 queued), in about 25 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes item 1) and deleted the copy afterwards. Exactly the 1 queued change survived.
- `Pulls.__init__` (mutants 1 and 2) runs in the app only at import (`PULLS = Pulls()`), the import-time kind of `docs/mutation-testing.md`. A test can make a `Pulls()` of its own, though, so I killed both with a direct test of the class's rule (notes 2) rather than marking them `# pragma: no mutate`; `test_races.py` already tests `PULLS` itself across two servers. If the coordinator reads the kind as covering any code the app runs only at import, mark the two lines instead and keep the test.
- `x_set_state__mutmut_42` (`codeHash = ""`) is killed by pinning a withdrawn invitation's hash as None, as in batches 21 and 22. `""` matches no code either, so the test pins "nothing of the code is kept" rather than a refusal that differs.
- `x_approve__mutmut_27` (`suppress(None)`) is killed by an approval whose peer can't be reached: the change turns the peer's `unreachable` into a TypeError out of `approve`, where the code keeps the approval and leaves the other side to learn at its next exchange.

## Batch 24

Files: `web/server/tests/test_link_manage.py` (added, for `_exchange` through `manage.exchange`: an `_exchanges` stand-in answering each exchange in turn (deliver and next answered as a peer would), `_sent`, `_directory`, and `_answer` (a peer paused there answers `registryOnly` with no directory, as `answer_exchange` does); `test_a_link_waiting_for_the_other_servers_admin_sends_no_directory_and_waits_quietly` (the body `{have, wantFull}` exactly; `link-requested` raises nothing and leaves no error), `test_a_link_approved_over_there_turns_active_and_sends_its_directory_at_once` (the peer active and paused: active here, a second exchange with the directory, `PEER_PAUSED` for a paused peer), `test_a_link_paused_here_sends_its_removals_alone_and_its_copy_key_only_once_it_has_one` (§4.3.2: `copyKey` absent before the copy has one), `test_a_link_paused_here_while_its_exchange_is_out_takes_the_answers_removals_alone` (paused by an admin while the call is out, the peer answering as to an active link: no directory taken, no further call), `test_an_exchange_refused_for_now_or_failing_says_so_on_the_link` (busy, unreachable with and without an earlier failure, clock skew named), `test_an_exchange_the_peer_ended_or_has_no_link_for_is_kept_as_the_call_said`, `test_a_peers_version_is_the_one_its_last_answer_named`, `test_a_change_the_peer_sent_that_fails_here_shows_the_link_refusing_it` (a change with a bad signature, refused for real by `changes.verify`)). Stubs: the same as batches 19 to 23 (`client.call`, `certs.own_key_read`, the clock fixed); links, users, `serve`, `receive` and the copy's receipt files run for real.

Counts (39): killed 37, standing 0, queued 2, bug 0, still left 0.

Queued:

- `moolakata.links.manage.x__exchange__mutmut_76`, `moolakata.links.manage.x__exchange__mutmut_77` (line 646, `"certificate-changed"` changed): equivalent: `certificate-changed` comes only from `client._unreachable`, always with the offered key (`net.CertificateRefused`'s fingerprint; a peer's own refusal of that code is read as `refused` by `client.peer_code`), so `call` has already set the link's `lastError` to the same message and `failingSince` to `failingSince or now`; the change sets both again to the same values.

Proof: `pguerrant/MoolaKata:47405532687`, killed 37, survived 2 (exactly the 2 queued), in about 29 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes item 1) and deleted the copy afterwards. Exactly the 2 queued changes survived.
- Mutants 107 and 108 (`link.state == "paused"` in `removals`) are killed only by a link paused here while its exchange call is out: in a plain exchange the paused link's body asks `registryOnly`, and the peer's answer then carries it, so `out.get("registryOnly")` alone would decide. The test makes the race with the pause inside the stand-in's answer.
- Mutant 50 (`copyKey` sent always, as null) is killed by pinning the body without the key: link-protocol.md §4.3.2 says it is absent before the copy has one. The peer's `_copy_key` reads null and absent alike, so the difference is the protocol's wording rather than an output the peer acts on.

## Batch 25

Files: `web/server/tests/test_link_manage.py` (added, for `_rest_of_exchange` through `manage.exchange`: a `Source` (the peer's link key, its changes signed with it), `_pulled` (the peer answering the exchange, then each `next` with the next of its parts and none once they run out, and each delivered part with a `have` the test chooses), `_after_exchange` and `_served`; `test_the_peers_change_is_pulled_part_by_part_until_it_says_none_is_left` (a whole change asks no `next`; a three-part one asks two, each by the `have` reached), `test_a_part_the_peer_no_longer_has_ends_the_pull_and_this_sides_change_still_goes`, `test_a_receipt_that_cant_be_fetched_is_asked_for_once_in_an_exchange` (a receipt the first part names that fails is not asked for again at the pull's end when a second part came; the next exchange asks), `test_the_peer_gets_everything_when_it_asks_and_nothing_when_it_has_all_this_side_has` (the peer's `wantFull` and `have`; its refusal over either way; `link.served` only when something went), `test_a_part_the_peer_missed_stops_this_sides_change_there` (an account shared with a remote user, `serve.PART_BYTES` made 1 so each document is a part; the peer takes the first part and misses the second: two delivered, the rest wait, its refusal over, `link.served` with the first part's one item)).

Counts (34): killed 33, standing 0, queued 1, bug 0, still left 0.

Queued:

- `moolakata.links.manage.x__rest_of_exchange__mutmut_9` (line 720, `tried |= receive.take(...)` → `tried = ...`): equivalent: `tried` is the empty set made two lines before, and `receive.take` returns a set of its own (`set(failed)`, or a new `set()`), so assigning it holds the same receipts as joining it to an empty set; the later `|=` adds to that set, which nothing else holds.

Proof: `pguerrant/MoolaKata:47411821349`, killed 33, survived 1 (exactly the 1 queued), in about 53 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes item 1) and deleted the copy afterwards. Exactly the 1 queued change survived.
- Stand-ins at outside boundaries only (notes 6): the peer at `client.call`, as in batches 19 to 24, and the peer's receipt download at `client.iter_file` (raising unreachable). The peer's changes are real ones signed with a key the test holds, taken by the real `receive.take`; this side's are the real `serve.change_for`'s.
- `serve.PART_BYTES` (a size no requirement names) is set to 1 in the missed-part test so a single shared account makes several parts, as `test_links.py`'s large-change test sets it to 2000; the test pins the order and stop, not the size.
- The code records `link.served` for the first part even when the peer missed that very part (a single part not taken). The tests pin it only where the first part was taken (mutant 137 is killed by a second part missed after the first was taken), so that case stays unpinned; the owner may want `link.served` only for a part the peer took.
- The protocol (link-protocol.md §4.3.3) names a `cursor` for the parts still to come; the code and these tests use `more`, a count. Not this batch's to settle, noted for the links area PR.

## Batch 26

Files: `web/server/tests/test_link_manage.py` (added: `_shared_with_kim` (Jane here shares a brokerage account with the peer's Kim, through the real share save) and `_served_details` (each `link.served`'s link and detail); `test_what_a_link_sent_names_whose_item_of_what_kind_and_for_which_of_the_peers_people` (S11.8: `{"count": 1, "shares": ["Jane's account for Kim Lee"]}`, Kim named by the peer's id), `test_a_link_paused_here_sends_what_is_no_longer_shared_and_says_so_once` (§4.3.6: the unshared account sent as a registry-only removal at each paused exchange, the peer's refusal over after it, `link.served` counting 1 the first time and nothing the second), `test_a_peers_copy_key_is_kept_only_as_32_bytes_in_base64url` (31, 33 bytes, not base64, a number and none are no key), `test_a_receipt_goes_sealed_to_the_peers_copy_over_the_pinned_certificate_then_is_gone` (a receipt included in the share: sent ahead of the change naming it in `fetch`, to the link's address and key, over the pinned and announced certificate keys, its digest the sealed file's, the file gone after)). Stubs: as batches 19 to 25 (`client.call`, the clock fixed), and the receipt's upload at `client.send_file` (the network's edge); the share, receipt, `serve`, `sealed` and activity are real.

Counts (37): killed 34, standing 0, queued 3, bug 0, still left 0.

Queued:

- `moolakata.links.manage.x__deliver_file__mutmut_33`, `moolakata.links.manage.x__deliver_file__mutmut_34` (line 796, `path.unlink(missing_ok=True)` → `None` / `False`): equivalent: the sealed file is written by `serve.sealed_receipt` under a fresh random name in `links-out`, and nothing but this `finally` removes it (no sweep of `links-out`, and `client.send_file` only reads it), so it always exists when unlinked and `missing_ok` never matters.
- `moolakata.links.manage.x__served__mutmut_30` (line 812, `shares_of(..., here=None)`): equivalent: `shares_of` reads `here` only for truth (`User.id if here else User.remoteId`, and the same for its filter), so None and False choose the same names.

Proof: `pguerrant/MoolaKata:47422610903`, killed 34, survived 3 (exactly the 3 queued), in about 52 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes item 1) and deleted the copy afterwards. Exactly the 3 queued changes survived.
- Most of `_served`'s changes were already killed by batch 25's `_served` helper (the records predate it); the new tests add its `shares` and the removal count (mutant 24, `-` giving -1).
- `_copy_key` returning a non-text value under mutant 2 is killed by the 31- and 33-byte keys; the number `32` in the test states the rule only (the column then holds whatever SQLite keeps).

## Batch 27

Files: `web/server/tests/test_link_manage.py` (added, calling `answer_exchange` and `answer_next` in process: a `pending` fixture (`manage.PENDING` empty for the test alone), `_answered`, `_next`, `NOTHING`; `test_an_exchange_answered_here_says_where_this_side_is_and_keeps_the_peers_version` (the whole answer of an active link with no `have` named and nothing shared: no change; `lastOkAt`, `failingSince`, `lastError`, `refusal` and `peerVersion` after, the copy key once there is one, the version before kept when none is named), `test_a_peer_paused_there_is_answered_with_removals_alone_and_its_pull_dropped` (the whole answer, `PEER_PAUSED`, a part waiting no longer there), `test_an_exchange_answered_while_paused_here_carries_what_is_no_longer_shared` (through batch 26's `_shared_with_kim`: whole with `more` 0 and `link.served` naming the link while active; the removal, `more` 0 and `{"count": 1, "shares": []}` while paused), `test_a_large_change_is_pulled_a_part_at_a_time_each_by_the_part_before` (`serve.PART_BYTES` made 1 as in batch 25: `more` counted down part by part, a `next` naming no `have` dropping the pull, nothing kept after the last part, nothing to ask for then)). Stubs: the clock fixed (the `peer` fixture; no call goes out); the link, the share, `serve` and the activity are real.

Counts (38): killed 37, standing 0, queued 1, bug 0, still left 0.

Queued:

- `moolakata.links.manage.x_answer_next__mutmut_33` (line 877, `PENDING.pop(link.id, None)` → `PENDING.pop(link.id, )`): equivalent: `rest` is `PENDING[link.id]` itself and non-empty (an empty or missing one returned two lines up), so the entry is always there when the last part goes; only an exchange for the same link dropping the pull between those lines, on another thread, would make the default matter (a KeyError there), and no test reaches that window without standing in for the module's own list.

Proof: `pguerrant/MoolaKata:47432208270`, killed 37, survived 1 (exactly the 1 queued), in about 29 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes item 1) and deleted the copy afterwards. Exactly the 1 queued change survived.
- `x_answer_next__mutmut_31` (`PENDING.pop(None, None)` after the last part) is killed only by asserting the link has no entry in `PENDING` once its last part went: the empty list it would leave answers the next `next` the same way (nothing), so the rule pinned is that nothing is held for a link after its change went.
- `x_answer_exchange__mutmut_40` (`refusal = ""`) is killed by pinning a good exchange's refusal as None, as batches 21 to 23 pinned "none" as None rather than `""`.

Ruling (coordinator, notes item 22): `moolakata.links.manage.x_answer_next__mutmut_33` (`PENDING.pop(link.id, None)`'s default) is a guard against another thread's exchange having dropped the pull between the last part being taken and its entry going; kept and killed directly by `test_the_last_part_goes_though_another_thread_dropped_the_pull_meanwhile` in `web/server/tests/test_link_manage.py` (the link's parts held in a list that removes the link's entry from `manage.PENDING` as the last part is taken, standing in for that thread; the part still goes and nothing is held after). Tried on a scratch copy: killed. Its name is added to `docs/relay/batch-28.names`, so batch 28's proof covers it. Batch 27 now: killed 38, standing 0, queued 0, bug 0, still left 0.

## Batch 28

Files: `web/server/tests/test_link_manage.py` (added: `_items`, `_delivered`; `test_a_change_delivered_to_a_link_paused_here_is_taken_for_its_removals_alone` (§4.3.6: a signed removals-only change delivered to a link paused here without the peer's `registryOnly`: the removal taken, `gotSeq` and `needsFull` unmoved, the answer `{"have": 3}`), `test_a_receipt_delivered_ahead_of_its_change_is_taken_with_it_and_not_fetched` (a receipt in `routes.DELIVERED` named by the change's `fetch`: never fetched, no `LinkFile` left waiting, nothing held for the link after, the answer the change's `have`), `test_a_link_the_peer_ended_is_ended_here_and_said_so_to_admins` (`link.ended-by-peer`, no actor, about the link, for admins), `test_a_pause_ends_on_its_own_from_the_instant_it_runs_out` (a pause ending exactly now resumes, one a second later and one with no end stay; an ended link and a removed paused one holding a passed end are left alone, notes 22; `link.resumed` naming no admin), `test_the_hourly_run_exchanges_every_link_that_exchanges_and_no_other` (active, paused, pending; not invited, requested, ended or removed, notes 22)); `web/server/tests/test_link_peers.py` (new, for `links/peers.py`: `test_the_egress_guard_reaches_the_hosts_of_links_that_exchange_each_once_in_lower_case`); `web/server/tests/test_link_receive.py` (new, for `links/receive.py`: `test_a_receipt_not_yet_arrived_is_found_by_its_link_and_its_id_together`, the private helper directly, notes 2). Stubs: as batches 19 to 27 (`client.call`, the clock fixed), and the receipt fetch at `client.iter_file` (the network's edge; records any fetch and refuses it). `routes.DELIVERED` is a fresh `Delivered` for the test (module state, as batch 27's `PENDING`). The hourly-run test wraps `manage.exchange` in a spy that records each link id and calls the real exchange: the state and removed filters repeat `_exchange`'s own state check and `_get`'s removed check (notes 22), so only the ids the run asks for can tell them apart.

Counts (28): killed 25, standing 0, queued 3, bug 0, still left 0.

Queued:

- `moolakata.links.manage.x_resume_due__mutmut_13` (line 921, `Link.pausedUntil.is_not(None)` dropped): equivalent: the next condition, `Link.pausedUntil <= now`, is NULL (not true) in SQL for a row with no end, so the same rows are chosen either way; no row tells them apart.
- `moolakata.links.manage.x_exchange_all__mutmut_23` (line 945, `break` → `return`): equivalent: nothing follows the loop in `exchange_all`, which returns None either way.
- `moolakata.links.peers.x_hosts__mutmut_19` (line 20, `addr or ""` → `addr or "XXXX"`): equivalent: placeholder text (notes 13b), and `urlsplit("XXXX").hostname` is None as `urlsplit("").hostname` is, so a link with no address adds no host either way.

Ruling carried from batch 27: `moolakata.links.manage.x_answer_next__mutmut_33` is in `batch-28.names`, so this proof covers it (counted under batch 27).

Proof: `pguerrant/MoolaKata:47438602151`, of the batch's 28 and batch 27's ruling (29 names): killed 26 (the 25 counted here and `x_answer_next__mutmut_33`), survived 2 (`x_resume_due__mutmut_13`, `x_hosts__mutmut_19`), no tests 1 (`x_exchange_all__mutmut_23`), exactly the 3 queued, in about 47 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes item 1) and deleted the copy afterwards. Exactly the 3 queued changes survived there.
- `x_exchange_all__mutmut_23` shows "no tests" in the proof, not survived: the run picks tests by changed line, and no test reaches the `break` (a stop asked while the run is between links). It is queued as an equivalent either way; a test stopping the run partway would reach it, but `break` and `return` can't differ there.
- The hourly-run test uses a spy on `manage.exchange` (the module's own function, though it calls the real one): without it, the removed and state filters (mutants 10 and 11) are second guards no output shows, since `exchange` turns those links away itself. Notes 22 says to kill them directly; this is the only place their result can be seen.
- `test_link_peers.py` and `test_link_receive.py` are new, for this lane's modules (no file for either existed), so later batches can add to them.

## Batch 29

Files: `web/server/tests/test_link_receive.py` (added, calling `receive.take` in process: `Source` (each link's peer its own key: `Link.peerKey` is unique), a `fixed` clock fixture, `_link`, `_row`, `_add_items`, `_items`, `_waiting`; `test_a_change_out_of_sequence_is_not_taken_and_the_next_exchange_asks_for_everything` (ahead, the same again and one naming no sequence: `needsFull` set, nothing taken, `gotSeq` and `pulledAt` unmoved; the next one and a full one far ahead taken, `needsFull` cleared), `test_a_change_touches_only_its_own_links_items` (a removal, a replaced item and a full change on one link, another link holding items of the same ids untouched), `test_a_shared_item_is_kept_with_what_the_peer_sent_of_it_within_its_bounds` (§4.2: kind cut at 20, "?" when none, `sharedAt` as sent or the time taken, `includeReceipts` as sent or False), `test_a_pull_under_way_keeps_how_far_it_has_come_until_it_has_all` (S11.7.1, five cases: under way with and without `through`, bytes 0 of 1, 0 of 0, all arrived, no progress), `test_a_change_taken_says_to_admins_how_many_items_it_added_changed_or_removed` (S11.8: count 3 of two items and one removal), `test_a_receipt_taken_stops_waiting_and_one_that_cant_be_fetched_waits_once_more` (S11.4: a delivered receipt's waiting row gone, a failed one's row a try more with the new reason, a new one waiting from now; another link's rows of the same ids untouched)). Stubs: the clock fixed, and the receipt fetch at `client.iter_file` (the network's edge; refuses as unreachable). Links, items, receipts' rows and activity are real.

Counts (59): killed 57, standing 0, queued 2, bug 0, still left 0.

Queued:

- `moolakata.links.receive.x_take__mutmut_144` (line 108, `it.get("sharedAt") or ""` → `or "XXXX"`): equivalent: placeholder text (notes 13b); `fromisoformat("")` and `fromisoformat("XXXX")` both raise ValueError, so an item with no `sharedAt` is kept as shared now either way.
- `moolakata.links.receive.x_take__mutmut_254` (line 146, `shares_of(s, None, change, here=True)`): equivalent: with `here=True`, `shares_of` reads this server's own users (`User.linkId.is_(None)`) and never reads `link_id`, so no output can differ.

Proof: `pguerrant/MoolaKata:47446664685`, killed 57, survived 2 (exactly the 2 queued), in about 46 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes item 1) and deleted the copy afterwards. Exactly the 2 queued changes survived.
- `x_take__mutmut_39` (`unscoped=None` on the out-of-sequence write) is killed, not "unread text": `Link` is guarded, so a session naming neither user nor reason is refused (`scoping.Unscoped`) at `s.get(Link, …)`. Only the reason's absence matters; its words are not pinned.
- `x_take__mutmut_176` is killed by pinning "?" as the kind of an item that came with none. The protocol allows an absent field and `take` keeps the registry before the copy's `_shape` (which refuses an item with no kind) ever sees it, so "?" is what the main database holds and shows; if the owner would rather such an item were refused at `take`, the test changes with that.
- The data commit's message lacks the `H1.29 (#644), lane 19 batch 29` and `Co-Authored-By` lines: I committed it without them, then by slip ran a no-change `git commit --amend --no-edit` (before any push). I did not amend again to fix the message, as the brief forbids amending; the commit was pushed as it stands. The progress commit carries both lines.

## Batch 30

Files: `web/server/tests/test_link_receive.py` (added: `_paused` (a paused link's change signed by the peer: sequence, time and what it holds, no `items` or `full`), `_viewers`, `_name`, `_pulls`; `test_an_item_sent_with_no_owner_is_kept_as_unknown_and_said_to_be_someones` (§4.2, S11.8: no `ownerName` and one of spaces alone kept as "?", Activity's shares "someone's account"), `test_a_paused_links_change_removes_and_narrows_its_own_links_items_alone` (S11.4, through `take(..., registry_only=True)`: a removal and a narrowing taken on their link, another link's items of the same ids untouched, a narrowing naming no one the item names and an item naming no one (empty `viewers` text, hand-made, notes 22) left and not counted, `gotSeq` unmoved, the whole `link.pulled` line (no actor, about the link, for admins, `{"count": 2, "shares": []}`), and the same change sent again changing nothing and saying nothing), `test_a_paused_links_change_with_removals_and_no_narrowings_is_taken` (§4.3.6: no `narrowed` key)). Stubs: the clock fixed; no call goes out (no copy key, so nothing is enqueued). Links, items and activity are real.

Counts (25): killed 24, standing 0, queued 1, bug 0, still left 0.

Queued:

- `moolakata.links.receive.x__take_removals__mutmut_53` (line 184, `rows.append(row)` → `rows.append(None)`): equivalent: `rows` is read only for its truth and its length (whether to record and enqueue, and the count), both the same with None in place of the narrowed row.

Proof: `pguerrant/MoolaKata:47453250543`, killed 24, survived 1 (exactly the 1 queued), in about 55 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes item 1) and deleted the copy afterwards. Exactly the 1 queued change survived.
- `x__take_removals__mutmut_47` (`row.viewers or "[]"` → `or "XX[]XX"`) is killed by an item whose `viewers` text is empty, made by hand: the column is NOT NULL with `'[]'` as its default and every writer stores `json.dumps` of a list, so no real row has it. I counted it killed as a second guard (notes 22) rather than queuing `shape:`; if the owner would rather drop the fallback, the item and its line in the test go with it.
- Note 25: `links/receive.py` is the same at 849031dd and MojoKata main, so nothing in the batch is stale.

## Batch 31

Files: `web/server/tests/test_link_receive.py` (added: `_directory` (the peer's users kept through `manage.apply_directory`), `_shares`; `test_a_change_sent_names_its_viewers_by_this_links_remote_users_names` (S11.8, `shares_of(..., here=False)`: two links whose peers both have a user `u1` with different names, a user of this server among the viewers; names sorted and joined with ", ", "someone" for one the link doesn't know, an item with no kind "item", dashes read as spaces, no owner "someone's", an item naming no one with no "for"), `test_a_change_taken_names_its_viewers_by_this_servers_own_users_names` (S11.8, `here=True`: a remote user's local id and its id there are both "someone"), `test_an_ended_links_copy_and_what_this_server_knew_of_it_go_and_no_other_links` (S11.6, `receive.forget`: the link's items, its `LinkSent` rows, its copy folder and its access key (`copyPublicKey`, `copyKeyAt`, `copyKeyById`) gone; another link's all kept)). No stubs: links, remote and local users, items, sent rows and the copy folder are real.

Counts (24): killed 23, standing 0, queued 1, bug 0, still left 0.

Queued:

- `moolakata.links.receive.x_shares_of__mutmut_21` (line 216, `[:20]` → `[:21]`): mark: how many shares one Activity line lists is a bound no requirement or user-visible text names (S11.8 and link-protocol.md say nothing of 20), a size kept in code like a chunk size (notes 14).

Proof: `pguerrant/MoolaKata:47460430495`, killed 23, survived 1 (exactly the 1 queued), in about 52 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes item 1) and deleted the copy afterwards. Exactly the 1 queued change survived.
- `shares_of` is tested directly (notes 2) for the sent side; its caller is `manage._served`, which only records its result as Activity's `link.served` detail. The taken side is also pinned through `take` by batch 30's test.
- If the owner would rather the 20-share bound were a rule (S11.8 naming it), `_mutmut_21` becomes a test of a change with 21 items.
- Note 25: `links/receive.py` is the same at 849031dd and MojoKata main, so nothing in the batch is stale.

## Batch 32

Files: `web/server/tests/test_link_receive.py` (added: `Stop` (a `BaseException`, as a shutdown), `_receipts`, `_peer_files` (the peer's receipts at `client.iter_file`, each id signed or failing after its first piece, the calls recorded with their pins), `_files`; `test_receipts_are_fetched_over_the_pinned_certificate_and_a_failed_one_leaves_nothing` (S11.9.6: the pinned and announced certificate keys; a `LinkError` partway and an `OSError()` with no words: no file or `.tmp` left, reasons the error's words and `"OSError"`; the fetched one kept as it came under a hex name, its length not pinned), `test_no_receipt_is_fetched_for_a_copy_without_its_access_key` (and none for an empty list), `test_a_fetch_interrupted_leaves_no_file_and_raises_what_interrupted_it` (S11.9.6.6, before the file was opened and while writing), `test_receipts_not_yet_arrived_are_asked_again_the_longest_waiting_first_a_few_at_a_time` (S11.4: `MISSING_PER_EXCHANGE` patched to 3, so the bound is tested without pinning 20; rows added in neither missed nor id order; one tried, one fetched and waiting to be placed, another link's older row all left; a failure a try more with its newest reason), `test_with_no_receipt_left_to_ask_for_those_fetched_are_placed_in_the_open_copy` (a real copy made and unlocked through `server.copies`, its `File` row named and typed, the `LinkFile` row gone, 0 returned)). The top imports now take `copy` and `re`; batch 31's forget test drops its local `copy` import. Stubs: only the receipt fetch at `client.iter_file` (the network's edge); links, receipts' rows, the copy and its folder are real.

Counts (36): killed 31, standing 0, queued 5, bug 0, still left 0.

Queued:

- `moolakata.links.receive.x_fetch_files__mutmut_30`, `moolakata.links.receive.x_fetch_files__mutmut_31` (line 261, `token_hex(12)` → `token_hex(None)` / `token_hex(13)`): mark: the 12 random bytes of a receipt's file name; S11.9.1 says only "random", so the length is a tuning value (notes 14), as lane 18 queued `copy.new_name`'s.
- `moolakata.links.receive.x_fetch_files__mutmut_71`, `moolakata.links.receive.x_fetch_files__mutmut_76`, `moolakata.links.receive.x_fetch_files__mutmut_77` (line 271, `getattr(e, "message", None)` → `getattr(None, ...)` / `"XXmessageXX"` / `"MESSAGE"`): equivalent: of what the branch catches, `LinkError` is made with `super().__init__(message)` and never has its `message` set again, so `str(e)` is its message; `ChangeError` and `OSError` have no `message`. Every reason is the same either way; `str(e) or type(e).__name__` alone would do (remove: the `getattr`, if the owner prefers).

Proof: `pguerrant/MoolaKata:47466779835`, killed 31, survived 5 (exactly the 5 queued), in about 47 minutes.

Doubts:

- Tried every change first on a scratch copy of `src/moolakata` (notes 1; the unchanged copy passed), deleted afterwards: the same 31 killed and 5 survived.
- `_mutmut_84` and `_mutmut_89` (`missing_ok` on the `.tmp` unlink after an interruption) differ only when nothing has been opened yet, so the "before writing" case uses a stand-in that raises at the call, not a generator. The real `client.iter_file` is a generator, so it can only get there through an interruption between the call and the file's open. If the owner reads that as a shape nothing makes, those two become `equivalent:`.
- Note 25: `links/receive.py` is the same at 849031dd and MojoKata main, so nothing in the batch is stale.

## Batch 33

Files: `web/server/tests/test_link_receive.py` (added: `_opened` (the link's copy made and unlocked through `server.copies`, with receipt records in it), `_copy_names`, `_fetched`; `test_a_receipt_fetched_is_placed_in_its_own_record_of_the_open_copy_alone` (S11.9.5.2: only the record waiting for that receipt takes its name, one already holding a file keeps it, another record still waiting stays "", another link's fetched row of an id the copy waits for is neither placed nor touched, the count 1; S11.9.4: `Copies.clock` stood in for, and the copy's `used` unmoved, since placing is no use by a person), `test_nothing_is_placed_while_the_copy_is_locked_or_no_receipt_has_been_fetched` (0 both ways, the locked link's row still waiting), `test_a_receipt_delivered_with_its_change_is_kept_sealed_in_the_copys_receipts_folder` (S11.9.1's `receipts/<random-id>.mkr`: hex name and `.mkr`, a new name each, the bytes as they came; the name's length not pinned)), `web/server/tests/test_link_routes.py` (new, for `routes.link_in`, called directly with a `signing.Caller` (notes 2): `test_a_call_is_found_by_the_callers_own_live_link_and_counts_against_it` (another peer's link added first, the caller's own put-aside link added before its live one), `test_a_caller_with_no_live_link_here_is_refused_as_not_linked` (a stranger, and a peer whose only link was put aside: code `not-linked`, no retry, a non-empty message, its words not pinned), `test_a_call_the_links_state_doesnt_allow_is_refused_naming_the_state` (every call of link-protocol.md against every state: found, or `link-<state>`)). Stubs: only `Copies.clock` (a monotonic clock); links, waiting rows, the copy and its folder are real.

Counts (34): killed 28, standing 0, queued 6, bug 0, still left 0.

Queued:

- `moolakata.links.receive.x_place_arrived__mutmut_3` (line 324, `for_person=None`): equivalent: `Copies.get` reads `for_person` only for truth (`o is not None and for_person`), so None and False alike leave the copy's last use where it was.
- `moolakata.links.receive.x_keep_delivered__mutmut_12`, `moolakata.links.receive.x_keep_delivered__mutmut_13` (line 368, `token_hex(12)` → `token_hex(None)` / `token_hex(13)`): mark: the 12 random bytes of a delivered receipt's file name; S11.9.1 says only `<random-id>`, a tuning value (notes 14), as batch 32 queued `fetch_files`'s.
- `moolakata.links.routes.x_link_in__mutmut_22`, `moolakata.links.routes.x_link_in__mutmut_23`, `moolakata.links.routes.x_link_in__mutmut_24` (line 52, the words of "This server has no link with yours."): equivalent: unread text: link-protocol.md §7 says a refusal's `message` is for the caller's log, and the caller tells its admins by the code, in its own words; the code `not-linked` is pinned.

Also queued, though killed (notes item 3):

- `moolakata.links.receive.x_place_arrived__mutmut_8`, `moolakata.links.receive.x_place_arrived__mutmut_22` (lines 326 and 334, `return 0` → `return 1`): remove: no caller reads `place_arrived`'s count (`fetch_missing` and `changes`' inbox apply call it for its effect alone), so the function could return nothing; killed by pinning 0 placed while the copy is locked and with none fetched.

Proof: `pguerrant/MoolaKata:47471947060`, killed 28, survived 6 (exactly the 6 queued), in about 49 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes items 1 and 30: an absolute PYTHONPATH; the unchanged copy passed and a deliberately broken one failed) and deleted the copy afterwards. Exactly the 6 queued changes survived.
- `x_link_in__mutmut_17` (the message None) is killed by the refusal carrying a non-empty text message (link-protocol.md §7: a refusal is `{code, message}`), not by its words.
- `x_place_arrived__mutmut_5` and `_6` (`for_person` true) are killed by S11.9.4's "locks after an hour unused" read as unused by a person: placing a receipt in the background must not keep a copy open. If the owner reads it otherwise, they become `equivalent:`.
- `x_place_arrived__mutmut_41` (a record holding a file overwritten) is killed by a record that already has its file and a fetched row for it. The code then leaves that fetched row waiting (it is never placed, so never removed), and its sealed file stays in `receipts/` until the copy's sweep; the test doesn't pin that row either way. Noted for the links area PR, should the owner want such a row dropped.
- `test_link_routes.py` is new: no file existed for `routes.py` of this lane's own (`test_link_parts.py`'s routes section and `test_links.py` are shared across the links lanes).
- Note 25: `links/receive.py` and `links/routes.py` are the same at 849031dd and MojoKata main, so nothing in the batch is stale.

## Batch 34

Files: `web/server/tests/test_sealed.py` (added: `_opened_by_the_text` (a sealed file opened as S11.9.6 writes the format, using nothing of `sealed`: header, HKDF-SHA256 with the salt under the label, each chunk's nonce prefix + 4-byte big-endian counter + flag, associated data `link\nname\nn`); `test_a_sealed_file_is_the_format_the_requirements_write` (each of the three labels; data arriving in uneven pieces, an empty one among them, two whole chunks and a part), `test_a_counter_takes_all_four_bytes` (`_nonce` directly, notes 2: counters 1, 2**31 and 2**32-1), `test_a_file_that_doesnt_open_says_why_in_the_words_the_link_shows` (S11.9.5.3: `changes` apply puts `str(e)` in the link's `lastError`, which Settings shows admins: "not a sealed file" for a wrong magic and a short header, "an unknown chunk size", "a chunk fails its check: the file was changed or cut off"), `test_a_file_is_written_under_a_temporary_name_and_renamed_once_whole` (S11.9.6.6: the bytes written counted over pieces of 2, 0 and 3; no `.tmp` left; a write cut off leaves `<name>.tmp`, the suffix the receipts' sweeper and a failed fetch remove, and never the name)); `web/server/tests/test_link_routes.py` (`_link` takes `until`; added `test_a_refusal_for_the_links_state_has_words_and_a_pause_says_until_when` (link-protocol.md §4.3.6, §7: a paused link with an end says "until Mar 2, 14:05 UTC"; one paused with no end, an ended link holding a pause's end (as `answer_end` leaves a paused link the peer ended) and an invited one holding one say no "until"; every message a non-empty text), `test_receipts_delivered_ahead_are_held_by_link_until_their_change_takes_them` (`Delivered` directly: names and take by link, nothing left after a take, another link's kept)). No stubs.

Counts (39): killed 32, standing 0, queued 7, bug 0, still left 0.

Queued:

- `moolakata.links.routes.x_in_state__mutmut_8` (line 66, `else ""` → `else "XXXX"`): equivalent: unread text: only the words of a refusal with no pause end change, not whether it says until when; link-protocol.md §7 says the message is for the caller's log (as batch 33's `not-linked` words).
- `moolakata.links.sealed.x_seal__mutmut_3` (line 85, `token_bytes(32)` → `token_bytes(None)`): equivalent: `secrets.token_bytes(None)` gives its default of 32 bytes, the same salt length.
- `moolakata.links.sealed.x_seal__mutmut_29` (line 92, `">I"` → `">i"` for `CHUNK`): equivalent: `CHUNK` is 65536, packed the same signed or not.
- `moolakata.links.sealed.x_seal__mutmut_43` (line 97, `_nonce(prefix, n, False)` → `None`): equivalent: `_nonce` reads `last` for its truth only, so None and False give the same flag.
- `moolakata.links.sealed.x_open_sealed__mutmut_25` (line 112, `">I"` → `">i"` unpacking the chunk size): equivalent: only the bytes of 65536 read as `CHUNK` either way; any other value, a negative one included, is refused "an unknown chunk size" alike.
- `moolakata.links.sealed.x_open_sealed__mutmut_27` (line 112, `head[75:79]` → `head[75:80]`): equivalent: `head` is exactly `HEADER` (79) bytes by then, so both slices are the same four.
- `moolakata.links.sealed.x_open_sealed__mutmut_48` (line 119, the next block read `or True`): equivalent: every caller passes an open file or `BytesIO`, whose `read` returns short only at the end, so the extra read after a short block returns `b""` either way (remove: the condition only saves that one read, if the owner prefers).

Also queued, though killed (notes item 3):

- `moolakata.links.sealed.x__nonce__mutmut_8` (line 62, `">I"` → `">i"`): shape: no file reaches 2**31 chunks (a receipt is bounded by `max_receipt`, an inbox by 500 MB), so the counter's sign never shows through `seal`; killed by `_nonce` directly at counters 2**31 and 2**32-1, S11.9.6.3's 4-byte counter (the Tink construction's, S11.9.6.7) read as unsigned.
- `moolakata.links.sealed.x_write__mutmut_8`, `moolakata.links.sealed.x_write__mutmut_17`, `moolakata.links.sealed.x_write__mutmut_18` (lines 136 and 140, the byte count): remove: no caller reads `write`'s return (`changes.keep`, `receive.fetch_files`, `receive.keep_delivered`, `serve`'s sealed receipt call it for its effect alone), so it could return nothing; killed by pinning the count over several pieces.

Proof: `pguerrant/MoolaKata:47477075618`, killed 32, survived 7 (exactly the 7 queued), in about 38 minutes.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes items 1 and 30: an absolute PYTHONPATH; the unchanged copy passed and a deliberately broken one failed) and deleted the copy afterwards. Exactly the 7 queued changes survived.
- The SealError words are pinned as behaviour, not queued as unread text: `changes` apply records `shown(str(e))` in the link's `lastError`, which Settings › Links shows admins (S11.9.5.3). If the owner reads them as log text, the nine `open_sealed` message changes become `equivalent:`.
- `x_in_state__mutmut_4` (`and` → `or`) is killed by an ended link still holding `pausedUntil`: `set_state` clears it, but `answer_end` (the peer ending a link paused here) leaves it, so the shape is real. Noted for the links area PR, should the owner want `answer_end` to clear it.
- `Delivered`'s three changes were likely caught already by batch 28's `test_link_manage.py` test (it makes a fresh `Delivered`); the direct test states the rule in the routes file.
- Note 25: `links/routes.py` and `links/sealed.py` are the same at 849031dd and MojoKata main, so nothing in the batch is stale.

Lane totals, batches 18 to 34 (600): killed 542, standing 0, queued 58, bug 0, still left 0.
