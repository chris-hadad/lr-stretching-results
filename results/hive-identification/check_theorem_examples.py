#!/usr/bin/env python3
"""Replay the worked examples in REGULAR-WEIGHT-THEOREM.md with exact arithmetic."""

from fractions import Fraction
from itertools import combinations

from reproduce import geometric_rhombi, kernel, need


DIRECTIONS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))


def edge(p, q):
    return tuple(sorted((p, q)))


def weights_and_ties(n, heights):
    weights = []
    ties = set()
    for side in ([(0, k) for k in range(n + 1)],
                 [(k, 0) for k in range(n + 1)],
                 [(n - k, k) for k in range(n + 1)]):
        parts = tuple(heights[q] - heights[p] for p, q in zip(side, side[1:]))
        weights.append(parts)
        for k in range(1, n):
            if parts[k - 1] == parts[k]:
                ties.add(side[k])
    return tuple(weights), ties


def tie_closure(interior, rows, ties):
    dead = {positive for positive, negative in rows if ties.intersection(positive)}
    previous_size = -1
    while previous_size != len(dead):
        previous_size = len(dead)
        for i, j in interior:
            spokes = [edge((i, j), (i + di, j + dj)) for di, dj in DIRECTIONS]
            for k in range(6):
                if spokes[k] in dead and spokes[(k + 1) % 6] in dead:
                    dead.update((spokes[(k + 3) % 6], spokes[(k + 4) % 6]))
    return dead


def gt_targets(n, dead, ties):
    targets = []
    for s in range(1, n):
        diagonal = [(i, s - i) for i in range(s + 1)]
        marked = [edge(p, q) in dead for p, q in zip(diagonal, diagonal[1:])]
        if all(marked):
            continue
        if (0, s) in ties:
            m = marked.index(False)
            targets.append((m, n - m))
        if (s, 0) in ties:
            m = marked[::-1].index(False)
            targets.append((n - m, m))
    need(all(target not in ties for target in targets), "a GT target is tied")
    return targets


def strict_margin(weights):
    """A lower bound over a superset of the proper Horn triples."""
    outer, left, right = weights
    n = len(outer)
    least = None
    for r in range(1, n):
        # With zero-based indices, the Schubert degree constraint uses r(r-1)/2.
        subsets = list(combinations(range(n), r))
        by_degree = {}
        for indices in subsets:
            by_degree.setdefault(sum(indices), []).append(sum(outer[k] for k in indices))
        for first in subsets:
            for second in subsets:
                target = sum(first) + sum(second) - r * (r - 1) // 2
                if target in by_degree:
                    slack = (sum(left[i] for i in first) + sum(right[j] for j in second)
                             - max(by_degree[target]))
                    least = slack if least is None else min(slack, least)
    return least


def check_rank_six(all_tied):
    n = 6
    grid, rows = geometric_rhombi(n)
    interior = sorted((i, j) for i, j in grid if i and j and i + j < n)
    heights = {(i, j): 12*i + 24*j - i*i - i*j - j*j for i, j in grid}
    for vertex in ((2, 0), (3, 0), (0, 5), (0, 4)):
        heights[vertex] -= 2
    for vertex in ((2, 1), (1, 4)):
        heights[vertex] -= 1
    if all_tied:
        heights[3, 3] -= 1
    weights, ties = weights_and_ties(n, heights)
    nu = (17, 15, 12, 12, 9, 7) if all_tied else (17, 15, 13, 11, 9, 7)
    need(weights == ((23, 21, 19, 15, 15, 15), (11, 7, 7, 7, 3, 1), nu),
         "boundary reconstruction failed")
    need(strict_margin(weights) == 1, "proper Horn margin failed")
    dead = tie_closure(interior, rows, ties)
    targets = gt_targets(n, dead, ties)
    need(sorted(targets) == [(1, 5), (2, 4), (4, 2), (5, 1)], "GT targets differ")

    actual = set()
    equations = []
    for positive, negative in sorted(rows):
        slack = sum(heights[v] for v in positive) - sum(heights[v] for v in negative)
        need(slack >= 0, "the proposed height is infeasible")
        if slack == 0:
            actual.add(positive)
            equations.append([Fraction(positive.count(v) - negative.count(v)) for v in interior])
    # Dead rows are forced by the seed and line identities. This feasible hive
    # strictly satisfies all the others, giving the reverse containment.
    need(actual == dead and len(actual) == (14 if all_tied else 12), "incorrect forced set")
    basis = kernel(equations, len(interior))
    dimension = len(basis[0])
    signatures = dict(zip(interior, (tuple(row) for row in basis)))
    zero = (0,) * dimension
    groups = {}
    for vertex, signature in signatures.items():
        if signature != zero:
            groups.setdefault(signature, set()).add(vertex)
    expected = [{(1, 1), (2, 1), (3, 1)}, {(1, 2), (2, 2)}, {(4, 1)}]
    if not all_tied:
        expected.append({(3, 2)})
    need(dimension == len(groups) == len(expected) and all(g in expected for g in groups.values()),
         "free motion classes differ")
    for positive, negative in rows:
        if positive in dead:
            pos = sorted(signatures.get(v, zero) for v in positive)
            neg = sorted(signatures.get(v, zero) for v in negative)
            need(pos == neg, "a forced row has no fixed matching on the full kernel")
    label = "three tied sides" if all_tied else "one regular weight"
    print(f"rank 6, {label}: {len(actual)}/{len(rows)} forced, dimension {dimension}, Horn margin 1")


def check_rank_two():
    grid, rows = geometric_rhombi(2)
    heights = {(0, 0): 0, (0, 1): 4, (0, 2): 6, (1, 0): 2, (2, 0): 3, (1, 1): 5}
    weights, ties = weights_and_ties(2, heights)
    need(set(heights) == grid and weights == ((4, 2), (2, 1), (2, 1)), "rank-two boundary")
    need(not ties and not tie_closure([], rows, ties), "rank-two tie closure")
    slacks = [sum(heights[v] for v in pos) - sum(heights[v] for v in neg) for pos, neg in rows]
    need(sorted(slacks) == [0, 1, 1] and strict_margin(weights) == 0, "rank-two facet control")
    print("rank 2, Horn-tight: 0 edges in tie closure, 1/3 forced")


if __name__ == "__main__":
    check_rank_six(all_tied=False)
    check_rank_six(all_tied=True)
    check_rank_two()
