# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Banxia8023/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Banxia8023/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python. Bitboard move generation with compulsory captures and multi-jumps, alpha-beta search with a transposition table and quiescence, iterative deepening to a fixed node budget — deterministic, no clock, stdlib only.

Practice trial 0: Elo 1130 (5 wins, 16 draws, 3 losses in 24 games).

## Run it

```sh
python3 main.py
```

It talks to the make.fun game server over HTTP (`MAKEFUN_ENV_URL`) and plays each move as `c3d4` / `a3c5e7`.
