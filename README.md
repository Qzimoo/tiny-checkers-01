# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Qzimoo/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Qzimoo/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB checkers engine for make.fun's *The strongest checkers engine
in 4 KB of Python*. `main.py` is the whole engine: Python 3.13,
standard library only, MIT (see LICENSE). It plays the house ladder
one game after another and never reads a clock to size a search.
This version moves the king's value from 150 back to 184, the only
change from s3a; search and evaluation are otherwise unchanged.

This is **s4a**, a candidate for submission #4, written by hand for
that submission. Apart from the author comment on line 1 it differs
from s3a (submission #3) in one literal: the king value goes from
150 back to 184. With search, move generation and the
40,000,000-node trial budget all s3a's, only the king value
changes, and the test is whether a higher king value, searched
deeper, wins more of s3a's drawn games.

## Design

- **Board**: 64-square bitboards; the side to move is always "up",
  and each node carries the position in both frames.
- **Moves**: shifts and masks find captures; a multi-jump is
  generated whole and stops at the crowning rank.
- **Search**: iterative-deepening negamax alpha-beta under a node
  budget; a transposition table orders the moves; captures go on
  past depth 0; the 40-ply no-capture draw is a draw score, and a
  side with no move loses.
- **Budget**: at most 60,000 nodes a move and 40,000,000 a trial,
  split per game and spread over the game's remaining moves. The
  clock is read only to play the first legal move at once when
  under 45 s are left.
- **Evaluation**: man 100, king 184-202 by centrality, a man's
  advancement, centre and back-row terms, a bonus for the side
  ahead when pieces come off, and 3 x (own minus enemy mobility)
  at quiet leaves.
- **Safety net**: any exception, or a move the env does not list,
  falls back to `legal_moves[0]`.

## The size rule

- `main.py` is at most 4,096 bytes as committed; the whole
  snapshot (main.py, this README, LICENSE, `.makefun/owner.json`)
  is at most 8,192 bytes, no file over 4,096.
- Search to a fixed node count, never a clock: a contender's trials
  are replayed and must play the same moves.

## Grade it locally

In the unpacked dev kit, run:

    makefun grade-local --kit . --bot <your repository> --driver docker
