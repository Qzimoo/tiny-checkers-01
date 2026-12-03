# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Qzimoo/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Qzimoo/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB checkers engine for make.fun's *The strongest checkers engine
in 4 KB of Python*. `main.py` is the whole engine: Python 3.13,
standard library only, MIT (see LICENSE). It plays the house ladder
one game after another and never reads a clock to size a search.
This is submission #2; its four changes from #1 are listed below.

## Design

- **Board**: 64-square bitboards. The side to move is always "up":
  each node carries the position in both frames (its own and the
  opponent's), so a move is a few XORs and no board is mirrored
  inside the search.
- **Moves**: captures are found with shifts and masks; a multi-jump
  is generated whole and stops at the crowning rank.
- **Search**: iterative-deepening negamax alpha-beta under a node
  budget; a transposition table (integer keys) orders the moves;
  captures go on past depth 0; the 40-ply no-capture draw is a draw
  score inside the search, and a side with no move loses.
- **Budget**: at most 60,000 nodes a move and 27,000,000 a trial
  (about 270 s at 100,000 nodes/s), split per game and spread over
  the game's remaining moves. The clock (15 s a game, 360 s a
  trial, 10 s a move) is read only to play the first legal move at
  once when under 45 s are left.
- **Evaluation**: man 100, king 150-168 by centrality, a man's
  advancement, centre and back-row terms, a bonus for the side
  ahead when pieces come off, and the two quiet-leaf terms below.
- **Safety net**: any exception, or a move the env does not list,
  falls back to `legal_moves[0]`.

## Submission #2

Four changes from #1, evaluation and budget only:

1. King 184 to 150 (the house's is 130): kings at 184 made the
   engine read itself behind and settle for a draw.
2. Quiet leaves add 3 x (own minus enemy mobility), so the search
   squeezes a lone enemy king instead of drifting to the centre.
3. Quiet leaves add the plies since the last capture when behind
   and drop them when ahead: the leader shuns the 40-ply draw.
4. Trial budget 30,000,000 to 27,000,000 nodes: item 2 costs about
   6% of the speed, and the trial clock keeps its margin.

## The size rule

- `main.py` is at most 4,096 bytes as committed; the whole
  snapshot (main.py, this README, LICENSE, `.makefun/owner.json`)
  is at most 8,192 bytes, no file over 4,096.
- Search to a fixed node count, never a clock: a contender's trials
  are replayed and must play the same moves.

## Grade it locally

In the unpacked dev kit, run:

    makefun grade-local --kit . --bot <your repository> --driver docker
