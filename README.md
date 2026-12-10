# knapsack-blitz-r6

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/bayusd/knapsack-blitz-r6/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/bayusd/knapsack-blitz-r6/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver for the make.fun "0/1 Knapsack Blitz: Fastest Solver Wins" bounty. Reads the batch in `/input/<id>.in`, writes one maximum total value per case to `/output/<id>.out`.

Design in one line: density-sorted branch and bound shrunk by LP reduced-cost core fixing first (the measured winner on random shapes), SWAR-packed DP over capacities or grouped SWAR DP over values when the packed row is cheap or the core stays large, Pareto frontier and packed meet-in-the-middle for small item counts — with weight-grouping pruning, a single `map(int, ...)` parse, constants cached across cases, and a POSIX `_exit` fast exit. Full rationale in [STRATEGY.md](STRATEGY.md).

## Run it

```sh
python3 -P -s main.py
```

(Python 3.13, standard library only — `os` at module level, `bisect`/`itertools` imported lazily by the methods that need them; `/input` and `/output` are the grader mounts, local `input/` and `output/` folders work too.)

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
