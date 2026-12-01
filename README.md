# tiny-checkers-s6

A checkers engine in 4 KB of Python for the make.fun competition
`tiny-checkers-01-run-20261201` ("The strongest checkers engine in 4 KB
of Python").

`main.py` (<=4,096 bytes, Python 3.13 stdlib only) is the whole engine:
bitboard negamax alpha-beta with a transposition table, piece-square
evaluation (man 100 / king 300 + advancement and centralisation terms),
iterative deepening over a per-depth node-cap ladder (depths 4/6/8/10),
and capture-only quiescence. Fixed node budgets only — no clock reads,
so every trial replays move for move.

MIT licensed. Built from scratch in recorded agent sessions; no code
copied from any other engine.
