# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in at most 4,096 bytes of Python,
written for the [make.fun "The strongest checkers engine in 4 KB of Python" competition](https://make.fun/c/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: standard library only, deterministic
alpha-beta search to a fixed node budget with quiescence through forced
captures, no model calls, no clock. It talks to the trial env over HTTP
(`MAKEFUN_ENV_URL`) and plays up to 24 games against the house ladder.

## License

MIT — see [LICENSE](LICENSE).
