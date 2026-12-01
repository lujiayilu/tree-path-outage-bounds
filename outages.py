"""Exact optimal common failure law in the homogeneous saturated regime."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb


def optimal_high_law(edges, p):
    """Return deficit and a probability table keyed by failed-edge bitmask.

    Edges are in input order and endpoints are hashable. Use a Fraction for p.
    A proper edge coloring reuses the same random marks across distant edges.
    The explicit table can have exponentially many entries.
    """
    p = Fraction(p)
    edges = list(edges)
    if not edges or not Fraction(1, 2) <= p <= 1:
        raise ValueError("Expected a nonempty tree and 1/2 <= p <= 1")
    adjacent = defaultdict(list)
    for index, (u, v) in enumerate(edges):
        adjacent[u].append((v, index))
        adjacent[v].append((u, index))
    degree = max(map(len, adjacent.values()))
    colors = [-1] * len(edges)
    root = edges[0][0]
    seen = {root}
    stack = [(root, -1)]
    while stack:
        u, incoming = stack.pop()
        available = iter(c for c in range(degree) if incoming < 0 or c != colors[incoming])
        for v, edge in adjacent[u]:
            if edge == incoming:
                continue
            if v in seen:
                raise ValueError("Cycle in input")
            seen.add(v)
            colors[edge] = next(available)
            stack.append((v, edge))
    if len(seen) != len(adjacent):
        raise ValueError("Disconnected input")
    s = degree * (1 - p)
    k = s.numerator // s.denominator
    theta = s - k
    law = {}
    for size, mass in [(k, 1-theta), (k+1, theta)]:
        if not mass:
            continue
        weight = mass / comb(degree, size)
        for survivors in combinations(range(degree), size):
            safe = set(survivors)
            mask = sum(1 << i for i,c in enumerate(colors) if c not in safe)
            law[mask] = weight
    deficit = (((1-theta)*comb(k,2) + theta*comb(k+1,2))/comb(degree,2)
               if degree >= 2 else Fraction(0))
    return deficit, law
