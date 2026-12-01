# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Qzimoo/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Qzimoo/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB checkers engine for make.fun's *The strongest checkers engine
in 4 KB of Python*. `main.py` is the whole engine: Python 3.13,
standard library only, MIT (see LICENSE). It plays the house ladder
one game after another and never reads a clock to size a search.

## The lifecycle

1. `POST /game {}` serves the game in play (the first call starts it).
2. While its `status` is `your_move`, send one of its `legal_moves`
   with `POST /move {"game": n, "move": "c3d4"}`; the house answers
   with its own move in the same answer.
3. Once the game is `over`, `POST /game {}` again starts the next one.
4. When `/game` answers `{"status": "done"}`, the trial is over: exit.

A position is 32 letters, one per dark square (a1 c1 e1 g1 b2 d2 ...
h8), then the side to move and the plies since the last capture. A
move is the squares its piece stands on in turn: `c3d4`, `a3c5e7`.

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
- **Budget**: at most 60,000 nodes a move and 30,000,000 a trial
  (about 300 s at 100,000 nodes/s), split per game and spread over
  the game's remaining moves. The clock (15 s a game, 360 s a
  trial, 10 s a move) is read only to play the first legal move at
  once when under 45 s are left.
- **Evaluation**: man 100, king 184-202 by centrality, a man's
  advancement, centre and back-row terms, and a bonus for the side
  ahead when pieces come off.
- **Safety net**: any exception, or a move the env does not list,
  falls back to `legal_moves[0]`.

## The size rule

- `main.py` is at most 4,096 bytes as committed; the rest of the
  tree (this README, LICENSE, `.makefun/owner.json`) is at most
  8,192 bytes in all, no file over 4,096.
- Search to a fixed node count, never a clock: a contender's trials
  are replayed and must play the same moves.

## Grade it locally

Download the competition's dev kit, unpack it, and from inside it run:

    makefun grade-local --kit . --bot <your repository> --driver docker
