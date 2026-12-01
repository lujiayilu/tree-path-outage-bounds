"""Exact finite checks for simultaneous tree-path outages."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb
from outages import optimal_high_law

def shapes(n):
    """Every rooted increasing tree; all unlabelled shapes are represented."""
    for parents in product(*(range(v) for v in range(1, n))):
        yield tuple((parent, v) for v, parent in enumerate(parents, 1))


def paths(edges):
    by_vertex = defaultdict(list)
    for i, (u, v) in enumerate(edges):
        by_vertex[u].append((v, 1 << i))
        by_vertex[v].append((u, 1 << i))
    result = {}
    for source in by_vertex:
        stack = [(source, -1, 0)]
        while stack:
            u, parent, mask = stack.pop()
            if source < u:
                result[source, u] = mask
            stack.extend((v, u, mask | bit) for v, bit in by_vertex[u] if v != parent)
    return result


def in_hull(masks, m, p):
    """Exact primal feasibility by enumerating affinely independent supports."""
    targets = p if isinstance(p, tuple) else (p,) * m
    for size in range(1, min(m + 1, len(masks)) + 1):
        for support in combinations(masks, size):
            rows = [[Fraction(1)] * (size + 1)]
            rows += [[Fraction((mask >> bit) & 1) for mask in support] + [targets[bit]]
                     for bit in range(m)]
            rank = 0
            for col in range(size):
                pivot = next((r for r in range(rank, len(rows)) if rows[r][col]), None)
                if pivot is None:
                    break
                rows[rank], rows[pivot] = rows[pivot], rows[rank]
                rows[rank] = [v / rows[rank][col] for v in rows[rank]]
                for r, row in enumerate(rows):
                    if r != rank:
                        rows[r] = [a - row[col] * b for a, b in zip(row, rows[rank])]
                rank += 1
            if rank == size and all(row[-1] >= 0 for row in rows[:size]) and all(
                    row[-1] == 0 for row in rows[size:]):
                return True
    return False


def test_outages():
    count = 0
    for n in range(2, 6):
        m = n - 1
        for edges in shapes(n):
            terminal_paths = paths(edges).values()
            deg = max(sum(v in ends for ends in edges) for v in range(n))
            for a in range(7):
                p = Fraction(a, 6)
                permitted = []
                for mask in range(1 << m):
                    for path in terminal_paths:
                        hits = (mask & path).bit_count()
                        bound = path.bit_count() * p
                        if (bound <= 1 and hits > 1) or (bound >= 1 and hits == 0):
                            break
                    else:
                        permitted.append(mask)
                expected = (deg <= 2 or m*p <= 1) if 2*p <= 1 else deg*(1-p) <= 1
                assert in_hull(permitted, m, p) == expected
                count += 1
    return count


def test_joint_witness():
    cases = 0
    for n in range(2,7):
        for edges in shapes(n):
            for p in (Fraction(1,2), Fraction(2,3), Fraction(7,9), Fraction(1)):
                deficit, law = optimal_high_law(edges,p)
                assert sum(law.values()) == 1 and min(law.values()) >= 0
                for i in range(n-1):
                    assert sum(w for state,w in law.items() if state & (1<<i)) == p
                gaps = []
                for path in paths(edges).values():
                    outage = sum(w for state,w in law.items() if state & path)
                    gaps.append(min(1,path.bit_count()*p)-outage)
                assert max(gaps) == deficit
                cases += 1
    return cases


def test_star():
    count = 0
    for d in range(2, 15):
        for pp in range(21):
            p = Fraction(pp, 20)
            mean = d * min(p, 1-p)
            a = mean.numerator // mean.denominator
            theta = mean - a
            predicted = (comb(a, 2) + theta * a) / comb(d, 2)
            # Every extremal exchangeable solution uses at most two mark counts.
            values = [(comb(lo, 2) * (hi - mean) + comb(hi, 2) * (mean - lo))
                      / ((hi - lo) * comb(d, 2))
                      for lo, hi in combinations(range(d + 1), 2) if lo <= mean <= hi]
            assert min(values) == predicted
            count += 1
    return count


def test_unequal():
    count = 0
    for n in range(3, 6):
        for edges in shapes(n):
            stars = [[i for i, edge in enumerate(edges) if v in edge] for v in range(n)]
            pairs = [pair for star in stars for pair in combinations(star, 2)]
            masks = [mask for mask in range(1 << len(edges))
                     if all(mask & ((1 << i) | (1 << j)) for i, j in pairs)]
            for margins in product((Fraction(1, 3), Fraction(2, 3), Fraction(1)), repeat=n-1):
                if len(set(margins)) == 1 or any(margins[i]+margins[j] < 1 for i, j in pairs):
                    continue
                expected = all(sum(1-margins[i] for i in star) <= 1 for star in stars)
                assert in_hull(masks, n-1, margins) == expected
                count += 1
    return count


if __name__ == "__main__":
    print("Unequal-marginal feasibility cases:", test_unequal())
    print("Exact feasibility cases:", test_outages())
    print("Star convex-envelope cases:", test_star())
    print("Joint distribution witnesses:", test_joint_witness())

