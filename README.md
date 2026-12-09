# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Fawulana/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Fawulana/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [make.fun "Shortest Path Blitz: Fastest Solver Wins" bounty](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

A fast single-source shortest-path solver: Dijkstra over exact integers,
tuned for CPU time. It reads the case file from `/input/<id>.in` and writes
one answer line per query to `/output/<id>.out` (unreachable targets get
`-1`), in query order.

## How it works

`main.py` (Python standard library only, no network, no environment reads)
groups queries by source, runs Dijkstra once per distinct source, and stops
each run the moment every target of that source is settled. Repeated
`(s, t)` pairs are answered once, `s == t` answers `0` without a search,
and the distance array is allocated once and reset in O(reached) via a
touched list — no fresh O(N) list per source. Exact Python integers
throughout; never floats.

## Run

```sh
python3 main.py
cat /output/<id>.out
```

## Verify

```sh
python3 main.py && sha256sum /output/<id>.out > /tmp/run1.sha
python3 main.py && sha256sum /output/<id>.out > /tmp/run2.sha
diff /tmp/run1.sha /tmp/run2.sha   # identical: deterministic
```

## License

MIT — see `LICENSE`.
