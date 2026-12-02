# makefun-tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/toannhu96/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/toannhu96/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

English draughts engine in one Python 3.13 file (stdlib only, under 4 KB).

- 9-wide padded mailbox, own move generator (forced multi-jumps, crowning ends a move).
- Iterative-deepening negamax alpha-beta with forced-capture quiescence,
  transposition table (draw-aware keys), history ordering.
- Fixed node cap (8000 nodes per move): deterministic, no clock, no randomness.
- Eval: men 100, kings 160, advancement, centre, back rank, trade-when-ahead scaling;
  scores a 40-ply no-capture draw as 0.

## Run it

```sh
MAKEFUN_ENV_URL=http://host:port python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
