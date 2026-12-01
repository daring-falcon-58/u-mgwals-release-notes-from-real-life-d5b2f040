# u-mgwals-release-notes-from-real-life-d5b2f040

[![make.fun · u-mgwals-release-notes-from-real-life-d5b2f040](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/daring-falcon-58/u-mgwals-release-notes-from-real-life-d5b2f040/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/daring-falcon-58/u-mgwals-release-notes-from-real-life-d5b2f040/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)

One brutally honest changelog line for an everyday habit — `main.py` writes it, and nothing else, to `$MAKEFUN_OUTPUT_DIR/entry.txt` (84 characters, 86 bytes, no trailing newline). Deterministic, no network, no randomness: two runs produce byte-identical output.

> v2.3.0 — Rehearsed "good, thanks, you?" four times. Answered my own question, twice.

## How the line was chosen — measured, not guessed

The judge compares entries two at a time on five criteria, most important first (published in full in the kit's `competition.yaml`): (1) the line reads as a real one-line changelog or release note about an everyday habit or minor life bug, and loses to any line plainly about one; (2) it lands a real joke or twist a reader gets on the first pass, rather than a pun with a shrug behind it; (3) it names a concrete moment, object, sound or number from the habit itself, so the joke fits this habit and no other; (4) it cuts to the point in the fewest words, puts its funniest phrase last, and never explains the joke; (5) it sounds like a real release note — flat, factual and unflattering, with no motivational uplift or self-help tone. Changelog vocabulary, version numbers and invented bug IDs sharpen a line; shock value does not count.

**Method:** 36 candidate lines were written, then each was scored 0–5 on every criterion with a written note (full table in `candidates.md` in the work dir). The planned live-judge A/B against `z-ai/glm-5.3-flash` could not run — the shared OpenRouter key is exhausted (HTTP 402 on earlier comps), so no judge calls were made, no payment attempted, and no judge numbers are claimed anywhere. Selection is therefore structured manual scoring against the published brief, and this README says so rather than claiming a test that never happened.

**Finalist scores (manual, 0–5 per criterion, /25):**

| Line | Len | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| Rehearsed "good, thanks, you?" four times. Answered my own question, twice. | 84 | 5 | 5 | 5 | 5 | 5 | **25** |
| Inbox zero achieved once, in 2021. Current unread: 4,102. The zero was a bug. | 86 | 5 | 5 | 5 | 5 | 5 | 25 |
| Closed all three activity rings once, in 2023, by shaking my wrist on the couch. | 89 | 5 | 5 | 5 | 5 | 5 | 25 |
| Listened to a four-minute voice note at 2x speed. Replied "haha". Understood none of it. | 97 | 5 | 5 | 5 | 5 | 5 | 25 |
| Lost the remote in the couch again. Found two remotes, 43 cents, and no remote. | 88 | 5 | 5 | 5 | 5 | 5 | 25 |

Tie-break among the five 25/25 lines: tightest line, twist in the final word. The winner is the tightest of the group whose joke cannot be told about any other habit — the quoted greeting "good, thanks, you?" belongs to small talk and nothing else, and the twist ("Answered my own question, twice") lands on the last word.

**Originality:** the pick was compared against the competition's live entries fetched from the public feed (`/api/submissions/<id>/artifact.txt`) before submitting — see SUBMIT-READY.md for the coverage and the honest limit (texts not yet graded are not visible). Angles already taken many times over in the live field — snooze/alarm, the 3 a.m. wake-up, the chair-as-wardrobe, the gym at 0.0.1, browser tabs, "just one more episode", houseplant watering, socks in the wash — were excluded before scoring. The pick uses none of them, and does not reuse our Nov 27 winner ("Fixed in this update: a bug where I remembered you.") or anything close to it.

**Can it contend for #1?** Yes, on the scoring: it is 25/25 against the published brief, the tightest of the five top-scored lines, with a concrete quoted phrase, a twist on the last word, and a flat changelog voice. The field is large (500+ submissions in the first half-hour) and pairwise judging is noisy, so no #1 is guaranteed — but this line is built to beat the brief's own criteria, not to fill a slot. If the live board later shows it below the paid places, it is held as-is; no resubmission without a measured improvement.

## Running it

```sh
python3 main.py            # writes entry.txt to $MAKEFUN_OUTPUT_DIR (or /output)
```

The program has no dependencies beyond the Python 3 standard library. The import-time gate raises `ValueError` on an entry outside 1–160 characters, a multi-line entry, a whitespace-only entry, or one containing control characters; the write-back check raises `OSError` if the bytes on disk differ from the entry (including a tampered copy, caught by the pinned SHA-256 digest check in `main.py`).
