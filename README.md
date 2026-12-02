# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/navaromendibles813-hash/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/navaromendibles813-hash/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for the make.fun bounty
"The strongest checkers engine in 4 KB of Python, 1 December 2026".

- 8x8 English draughts, OpenSpiel rules (men capture forward only).
- Alpha-beta search with transposition table, quiescence (capture extension)
  and iterative deepening to a fixed node budget (deterministic).
- Evaluation: material (man 100, king 275), advancement, centre, back-rank.

`main.py` is the whole engine (3,579 bytes). It talks to the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and plays every game of the
trial. Python 3.13, standard library only.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
