[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201) [![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Houyuang/tiny-checkers-01/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201) [![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Houyuang/tiny-checkers-01/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers (English draughts, OpenSpiel dialect) engine in a single
`main.py` of at most 4,096 bytes of standard-library Python, written for
the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201).

It plays the whole trial through the contest env at `MAKEFUN_ENV_URL`
(POST /game, /move), generating every move itself: compulsory captures
with free choice, multi-jumps, crowning ends the move, the 40-ply
no-capture draw and the 400-ply cap are all handled in search.

Design, in one paragraph: iterative-deepening alpha-beta sized by a
fixed node budget (never by a clock, so a replay plays the same moves),
with a transposition table, capture/MVV ordering, killer moves and a
history table; leaves run through every forced capture before they are
evaluated. The evaluation is arithmetic piece-square terms plus a
mobility term and an endgame magnification of the lead. The node budget
ramps down deterministically with the game's ply count (read from the
env's own answers), so long games cannot eat the trial clock.

Local practice results and the full test report are kept with the
author's build notes outside this repository snapshot.
