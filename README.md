# tiny-checkers-v2

A compact 8x8 checkers (English draughts) engine in a single `main.py`
under 4 KB of Python 3.13 standard library, written for
[the strongest checkers engine in 4 KB of Python](https://make.fun/c/tiny-checkers-01-run-20261201)
on make.fun.

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/SURAXY1/tiny-checkers-v2/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/SURAXY1/tiny-checkers-v2/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

## Engine

- Negamax with alpha-beta pruning and iterative deepening to a fixed node
  budget (deterministic: no clock, no unseeded randomness), a transposition
  table, late-move reductions for quiet moves, and a capture-only
  quiescence search that scores terminal positions as mates.
- Evaluation: material (man 100, king 300) plus piece-square terms for
  advancement and king centralisation, with a phase term that values a
  lead more as pieces come off the board.
- Full rules: compulsory captures with free choice, multi-jumps, crowning
  ends the move, no legal move loses.
- Talks to the trial env over HTTP (`MAKEFUN_ENV_URL`): `POST /game`,
  `POST /move`, `POST /resign`.

## Layout

- `main.py` — the whole engine (<= 4,096 bytes)
- `LICENSE` — MIT
