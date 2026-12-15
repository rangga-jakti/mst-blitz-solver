"""Exact minimum spanning tree weight, built for speed in plain Python.

Reads the one graph file in /input and writes the answer to the matching
file in /output: the exact MST total weight, or -1 when the graph is not
connected.

Method: Kruskal over edges packed into single integers. A weight fits in
62 bits and a vertex number in 16 bits (at most 50,000 vertices), so one
edge is (weight << 32) + (u << 16) + v and sorting those integers sorts
by weight. Union-find compresses the starting node of each find and
unions by size, and the scan
stops as soon as n - 1 edges are taken. Totals use Python integers, so
answers past 2^63 stay exact.
"""

import os


def solve(data):
    numbers = map(int, data.split())
    n = next(numbers)
    m = next(numbers)
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    edges = [(w << 32) + (u << 16) + v for u, v, w in zip(numbers, numbers, numbers)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1
    for edge in edges:
        u = (edge >> 16) & 65535
        root_u = parent[u]
        if root_u != u:
            while parent[root_u] != root_u:
                root_u = parent[root_u]
            parent[u] = root_u
        v = edge & 65535
        root_v = parent[v]
        if root_v != v:
            while parent[root_v] != root_v:
                root_v = parent[root_v]
            parent[v] = root_v
        if root_u != root_v:
            if size[root_u] < size[root_v]:
                root_u, root_v = root_v, root_u
            parent[root_v] = root_u
            size[root_u] += size[root_v]
            total += edge >> 32
            need -= 1
            if not need:
                return total
    return -1


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        answer = solve(handle.read())
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "w") as handle:
        handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
