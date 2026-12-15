# Packed-Integer Kruskal

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rangga-jakti/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rangga-jakti/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact minimum spanning tree solver in plain Python 3.13, written for
least CPU time. It reads the one graph file in `/input` and writes the
exact MST total weight, or `-1` for a disconnected graph, to the
matching file in `/output`.

## How it is fast

- One pass of `map(int, data.split())` parses every number, and edges are
  packed straight from that stream into single integers:
  `(weight << 32) | (u << 16) | v`. A weight fits in 62 bits and a
  vertex number in 16 bits, so sorting the packed integers sorts by
  weight with no tuple comparisons. In local benchmarks on the practice
  graph plus synthetic dense, repeated-weight, and long-chain graphs,
  the packed form beat tuple edges on every shape.
- Kruskal with union-find: each find compresses its starting node,
  unions go by size, and the scan stops the moment `n - 1` edges are
  taken. A one-vertex graph answers 0 without sorting.
- A graph with fewer than `n - 1` edges answers `-1` before any sorting.
- Totals are Python integers, so answers past 2^63 stay exact. Loops,
  repeated edges, zero weights, and equal weights need no special case.

## Run

```sh
python3 main.py
```

Reads `/input/<id>.in`, writes `/output/<id>.out`. The folders can be
overridden with `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR`.

## Checked locally

All six public examples and the practice graph match their reference
answers, and 300 random small graphs (loops, repeated edges, zero and
near-2^62 weights, disconnected cases) match a heap Prim reference.
