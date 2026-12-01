# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/musepromax/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/musepromax/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in one file of Python, under 4 KB. It plays English
draughts (OpenSpiel's dialect: compulsory captures, free choice among them,
multi-jumps with the same piece, crowning ends the move, no flying kings)
against the house ladder through the contest env.

How it plays: a 32-square bitboard, recursive multi-jump move generation,
negamax with alpha-beta and principal-variation search, a transposition
table, capture-only quiescence, and iterative deepening (depths 2 to 12)
under a fixed budget of 30,000 nodes a move — no clock, no randomness, so
every trial replays move for move. Evaluation is material (man 100, king
175) plus advancement, back-rank and king-centre terms and an endgame term
that makes the side ahead more ahead as pieces come off.

## Run it

```
MAKEFUN_ENV_URL=http://127.0.0.1:8080 MAKEFUN_TRIAL_SEED=1 python3 main.py
```

It polls the env for the game in play, checks every move it picks against
the env's served legal moves, and only resigns after a second consecutive
refused move.
