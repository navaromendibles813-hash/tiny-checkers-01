# Tiny checkers engine

A checkers engine in 4 KB of Python for the make.fun bounty
"The strongest checkers engine in 4 KB of Python, 1 December 2026".

- 8x8 English draughts, OpenSpiel rules (men capture forward only).
- Alpha-beta search with transposition table, quiescence (capture extension)
  and iterative deepening to a fixed node budget (deterministic).
- Evaluation: material (man 100, king 275), advancement, centre, back-rank.

`main.py` is the whole engine (3,579 bytes). It talks to the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and plays every game of the
trial. Python 3.13, standard library only.
