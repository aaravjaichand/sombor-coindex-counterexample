"""Exact Sombor coindex comparisons for the three examples in the note."""

from collections import Counter
from decimal import Decimal
from itertools import chain, combinations
from math import isqrt


def two_tree(edge, attachments):
    a, b = edge
    if a == b:
        raise ValueError("the initial edge must have distinct endpoints")
    graph = {a: {b}, b: {a}}
    for w, u, v in attachments:
        if w in graph or v not in graph.get(u, ()):
            raise ValueError(f"cannot attach {w} to edge {(u, v)}")
        graph[w] = {u, v}
        graph[u].add(w)
        graph[v].add(w)
    return graph


def path_steps(first, last):
    return ((v, v - 2, v - 1) for v in range(first + 2, last + 1))


def squared_path(n):
    return {i: {j for j in range(max(1, i - 2), min(n, i + 2) + 1) if j != i}
            for i in range(1, n + 1)}


def coindex(graph):
    """Return coefficients of squarefree radicals; key 1 is the constant."""
    counts = Counter(len(graph[u])**2 + len(graph[v])**2
                     for u, v in combinations(graph, 2) if v not in graph[u])
    terms = Counter()
    for s, count in counts.items():
        k = isqrt(s)
        while s % (k * k):
            k -= 1
        terms[s // (k * k)] += k * count
    return terms


def bounds(terms, scale):
    lo = hi = 0
    for s, c in terms.items():
        x = s * scale**2
        a = isqrt(x)
        b = a + (a * a != x)
        lo += min(c * a, c * b)
        hi += max(c * a, c * b)
    return lo, hi


def verify(n, graph, *, expected=None, threshold=0):
    reference = squared_path(n)
    if graph.keys() != reference.keys() or sum(map(len, graph.values())) != 4 * n - 6:
        raise ValueError(f"wrong vertices or edge count for n={n}")
    gap = coindex(graph)
    gap.subtract(coindex(reference))
    terms = {s: c for s, c in gap.items() if c}
    if expected is not None and terms != expected:
        raise ArithmeticError(f"unexpected coefficients for n={n}: {terms}")
    scale = 10**6
    lo, hi = bounds(terms, scale)
    if lo <= threshold * scale:
        raise ArithmeticError(f"lower bound does not exceed {threshold} for n={n}")
    print(f"n={n}: {Decimal(lo) / scale} <= C(G) - C(P_n^2) <= {Decimal(hi) / scale}")


def main():
    # Parent edges for vertices 3 through 18, in that order.
    parents = [(1, 2), (1, 3), (3, 4), (3, 5), (5, 6), (6, 7), (4, 5), (4, 9),
               (9, 10), (10, 11), (1, 2), (2, 13), (13, 14), (9, 11), (7, 8), (8, 17)]
    g18 = two_tree((1, 2), ((k, u, v) for k, (u, v) in enumerate(parents, 3)))
    verify(18, g18, expected={1: -60, 2: -165, 5: 2, 13: 4, 29: 15, 34: 8, 41: 23})

    g19 = two_tree((2, 3), chain(path_steps(2, 19), [(1, 3, 4)]))
    verify(19, g19, expected={1: -70, 2: -43, 5: 22, 29: 1, 34: 1, 41: 11})

    extra = ((9 + 100 * i + j, 2 * i + 1, 2 * i + 2) for i in range(4) for j in range(100))
    g408 = two_tree((1, 2), chain(path_steps(1, 8), extra))
    verify(408, g408, threshold=3000)


if __name__ == "__main__":
    main()
