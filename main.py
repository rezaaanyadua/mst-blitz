"""mst-blitz: exact minimum spanning tree solver.

Coordinator note: weights reach 2**62-1 and the total can pass 2**63, so
every sum stays a Python int end to end -- no float anywhere in the scan.

Reads one graph from /input/<id>.in and writes the exact total weight of
its minimum spanning tree (or -1 when the graph is not connected) to
/output/<id>.out.

Input format: first line ``n m`` (vertex count, edge count), then exactly
``m`` lines ``u v w`` -- an undirected edge between 0-based vertices ``u``
and ``v`` of integer weight ``w`` (0 <= w < 2**62). Loops and repeated
edges may occur. A one-vertex graph is connected and its answer is 0.

Algorithm: Kruskal. Edges are sorted by weight (C-level sort keyed on the
weight only, so the many equal weights in the benchmarks cost one integer
comparison each instead of a tuple comparison), then scanned once with a
union-find (iterative path halving + union by size) that stops as soon as
``n - 1`` tree edges are taken. Weights and the running total are exact
Python ints, so answers past 2**63 are written in full.

Speed notes: the whole input is read as bytes and parsed in C
(``map(int, data.split())``); edge triples are built by ``zip`` over that
iterator, so no intermediate list of all integers is ever built.
"""

import os
from operator import itemgetter


def main():
    names = os.listdir("/input")
    name = None
    for entry in names:
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        name = names[0]

    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()

    it = map(int, data.split())
    n = next(it)
    next(it)  # m: the edge count; zip below consumes exactly the triples
    edges = list(zip(it, it, it))
    edges.sort(key=itemgetter(2))

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for u, v, w in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break

    answer = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join("/output", out_name), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
