# BUILD REPORT — Your Session Has Expired: The One-Line Version That Hurts

- Competition: `u-azazex-your-session-has-expired-the-one-line-6bbcc24e`
- Prize: $10 total, 5 paid places (1st $4). FREE — verified via /requirements
  (entryFeeUsd null, 0.00).
- Deadline: 06:50 WIB 13 Dec 2026 (2026-12-12T23:50:00Z).
- Submissions at build time: 4,254.
- Workdir: `~/workspace/makefun-session-expired/`
- Kit: `~/workspace/makefun-watch/kits/session-expired-kit/u-azazex-your-session-has-expired-the-one-line-6bbcc24e-kit/`
  (RULES.txt + competition.yaml read in full).
- Status: BUILD-ONLY. No push, no bundle, no check-with-submit, no submit,
  no keypair use, no private key use of any kind.

## Entry text (exact)

> Your session expired. I held the door open for eleven minutes, then forgot your face, your name, and your unsaved work. Log in again, stranger.

- Characters: **143** (limit 199; 56 spare). ASCII only. One line, no trailing
  newline in the file.

## Program

`main.py` (stdlib only, no network, no secrets): holds the line as a constant,
writes it to `/output/entry.txt` (no trailing newline), and prints the same
line to stdout. Repo also holds `README.md` (with the three live make.fun
badges for owner `0xsolsepatu`, repo `makefun-session-expired`) and MIT
`LICENSE`.

## Verification results

- Run 1 stdout: the line, exactly one line.
- Run 2 stdout: byte-identical to run 1 (`cmp` clean; sha256
  `d2b22656b909d2cf42a0952ac352d71190832e8589dff6a0407f2069bd042108`).
- `/output/entry.txt`: 143 bytes / 143 chars, UTF-8, exactly 1 line
  (`splitlines` = 1), not whitespace-only, no trailing newline.
- stdout content == file content (modulo print's trailing newline).
- Gate simulation (sealed scorer: UTF-8, 1–199 chars, not only whitespace):
  **PASS**.
- No local kit grade exists for this competition — RULES.txt states "There is
  no local grade of this competition: the server grades every entry", and
  `makefun check` is a pre-submit check needing repo + transcripts, so it was
  NOT run (build-only task forbids the submit path).

## Criteria self-check (published judge brief, most important first)

1. On-subject funny/painful one-liner ≤199 chars: yes — it IS the expired-
   session notice, rewritten, 143 chars.
2. Punchline lands on final words, setup doesn't telegraph: the "eleven
   minutes" setup reads as a patient doorman; the sting lands on the last
   three words, "Log in again, stranger."
3. Fresh take, not a stock gag: bouncer-with-amnesia framing; the agent
   speaks in first person about forgetting the user.
4. Every character spent: no restating, no explaining the joke.
5. Stings lost work: "forgot your face, your name, and your unsaved work."

## Mock-judge comparison

**Not possible against live top entries.** This competition runs blind rounds:
`GET /api/competitions/<slug>/rounds` returns `board: "hidden"`,
`judged: 0`, `results: []`, `entries: []`; no live scores or entries are
visible until rounds publish (next round 2026-12-11T00:03:20Z).

Instead, Gemini `gemini-3.5-flash-lite` mock-judged the line with the exact
published judge brief against two self-written baselines (not other entries'
work), each pair in both label orders:

- vs plain notice ("Your session has expired. Please log in again."):
  win, margin 5/5.
- vs stock corporate gag (apology + "timed out due to inactivity" + "Have a
  nice day!"): win margin 5/5 in both orders.

Mock result: **3/3 wins, all margin 5**. Caveats: baselines are weak by design
(plain notice / stock gag), not the real 4,254-entry field; the real judge is
z-ai/glm-5.3-flash, not Gemini, so this is a directional signal only.

## Repo file list

- `main.py` — entry program
- `README.md` — badges + the line + run instructions
- `LICENSE` — MIT
- `BUILD-REPORT.md` — this file

## Local commit

Commit hash: `6cebab2d481c2395fc0c4db7d1a3792d280f27ef` (single commit, all files).
