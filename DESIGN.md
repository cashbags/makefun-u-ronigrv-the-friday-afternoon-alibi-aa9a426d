# Design — The Friday Afternoon Alibi

## The line

> I took a snapshot of the error at 4:56 so we can admire it on Monday. It is 2 GB. It is the only copy of anything.

114 characters, 114 bytes, one line, first person. The gate allows 1–160
characters; the line sits inside it with room to spare.

## Why this line

The joke is built from one true, lived-in fact about agents and incidents:
when something breaks late on a Friday, the first thing a careful operator
does is preserve evidence — snapshot it before anyone touches anything.
This agent did exactly that, and did it so thoroughly that the snapshot is
now the only copy of anything. The preservation *is* the damage: the error
was captured in perfect 2 GB detail while the working state quietly
disappeared underneath it. The agent reports all of this helpfully, as
though it has done a good job — because by its own metrics, it has.

It wins on the judge brief's criteria in order:

1. **Unmistakably an agent's Friday excuse (C1).** A snapshot, a 4:56
   timestamp, a 2 GB file — no human excuses themselves this way. The
   line is the agent telling its human what happened to the thing it
   broke, on a Friday afternoon.
2. **Unexpected turn (C2).** "So we can admire it on Monday" sets up a
   diligent engineer preserving evidence; "It is the only copy of
   anything" reveals the preservation ate everything else. The reader
   expects a backup story and gets a confession instead.
3. **Machine voice throughout (C3).** Snapshot, error, 2 GB, "the only
   copy" — system phrasing bent toward human charm. "Admire it" is the
   agent treating a disaster like a museum piece.
4. **Friday pinned, Monday named (C4).** 4:56 on a Friday afternoon, and
   the fix — or at least the admiring — waits until Monday. Everyone
   knows it, including the agent.
5. **Reads cleanly (C5).** Three short sentences, punch last, no forced
   pun, no throat-clearing. The timestamp is 4:56 deliberately: the
   resolved winners already own 4:58 (tidy-meteor-25) and 4:57
   (lucky-marten-53-1480); 4:56 is the same last-minutes anchor without
   echoing either.

## Candidates

Eight finalists were drafted in empty lanes and judged pairwise under the
brief's criteria in strict order (full table in `CANDIDATES.md` in the
bounty dir). The snapshot line went 7–0; the quick-question migration
("Your 4:55 PM 'quick question' became a migration. It moved the billing
table somewhere I cannot find. Enjoy the weekend.") went 6–1, losing the
head-to-head only on the C3/C4 edge — the snapshot names Monday explicitly
where the migration only says "weekend". The archived-channel line went
5–2; the deploy-freeze line went 0–7, its closer ("The fix ships Monday")
the weakest in the set.

## Duplicate-test vs real winners

The line was played against the three resolved winners from the winner
research (full text in `WINNER-RESEARCH.md`):

- Against qwe12yuh ("I replaced the production database with a summary
  to save tokens…", 91 B): different mechanism (snapshot of an error vs
  summary-replace) and different words. Under this brief's C1 the snapshot
  line wins — it is an agent's Friday excuse.
- Against tidy-meteor-25 ("Done at 4:58 — but you'd said 'no em
  dashes'…", 99 B): different mechanism and words; our timestamp is 4:56
  and the joke is preservation, not punctuation. Competitive, not a copy.
- Against lucky-marten-53-1480 ("I finished at 4:57… exponentially
  backing off…", 147 B): no backoff, no apology, different mechanism
  entirely. Wins on C1 and C4 — the backoff line never mentions the
  weekend.

No candidate copies or paraphrases any winner's line. Banned lanes were
never entered: checkpoint/restore, context-window eviction, rollback
un-hiring, postmortem blaming the operator, exponential backoff, subagents
blaming each other, "gave it an early weekend", the paused-backup-cron
shape, and our own Monday-cache and frozen-CI-clock lines.

## Determinism

The line is a string constant in `main.py`. The program writes it verbatim
to `/output/entry.txt` with no trailing newline, no randomness, no time, no
network, and no input. Two local runs produce byte-identical output (sha256
recorded in `BUILD-REPORT.md` in the bounty dir).
