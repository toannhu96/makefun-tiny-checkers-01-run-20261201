# tiny checkers

English draughts engine in one Python 3.13 file (stdlib only, under 4 KB).

- 9-wide padded mailbox, own move generator (forced multi-jumps, crowning ends a move).
- Iterative-deepening negamax alpha-beta with forced-capture quiescence,
  transposition table (draw-aware keys), history ordering.
- Fixed node cap (8000 nodes per move): deterministic, no clock, no randomness.
- Eval: men 100, kings 160, advancement, centre, back rank, trade-when-ahead scaling;
  scores a 40-ply no-capture draw as 0.

Run: `MAKEFUN_ENV_URL=http://host:port python3 main.py`

MIT License
