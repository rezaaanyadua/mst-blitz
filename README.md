# mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rezaaanyadua/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rezaaanyadua/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact minimum spanning tree solver for large weighted graphs: it reads one graph from `/input/<id>.in` and writes the exact total weight of its minimum spanning tree — or `-1` when the graph is not connected — to `/output/<id>.out`.

## Algorithm

Kruskal's algorithm with a union-find (iterative path halving + union by size), stopping as soon as `n - 1` tree edges are taken. All weights and the running total are exact Python integers, so answers past 2^63 are written in full, and loops, repeated edges, and zero weights are handled naturally (a loop never joins two different components; repeated edges just compete on weight).

## Why it is fast

- The whole input is read as bytes and parsed in C: `map(int, data.split())`, with edge triples built by `zip` over that iterator — no intermediate list of all integers is ever built.
- Edges are sorted by weight with a C-level key (`itemgetter(2)`), so sorting costs one integer comparison per comparison even when many weights are equal, instead of falling through to tuple element comparisons.
- The union-find loop is fully inline (no `find` function calls) and exits early once the tree is complete, so dense graphs only scan a fraction of their edges.

## Run it

```sh
python3.13 main.py
```

It reads the single `/input/<id>.in` file and writes `/output/<id>.out`. Python 3.13, standard library only, no network.

---

<sub>Entered on [make.fun](https://make.fun/?ref=rezaaanyadua&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
