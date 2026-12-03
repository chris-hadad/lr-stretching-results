"""Exact small controls for the near-highest flow chart and Weyl projection."""

from collections import Counter
from fractions import Fraction
from itertools import accumulate, permutations, product
from math import comb
from pathlib import Path
from runpy import run_path


RESULTS = Path(__file__).resolve().parents[1]


def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: obtained {actual}; expected {expected}")


def deficits(outer, first, second):
    return tuple(accumulate(a + b - g for g, a, b in zip(outer, first, second)))[:-1]


def cubic_count(a, b, c, grade):
    h = min(a, b, c)
    x, y = max(0, b - a), max(0, b - c)
    v, u = max(0, b - a - c + h), max(0, b - a - c)
    return (
        comb(b * grade + 3, 3) - comb((b - h) * grade + 2, 3)
        - (h * grade + 1) * (comb(x * grade + 1, 2) + comb(y * grade + 1, 2))
        + comb(v * grade + 1, 3) - comb(u * grade, 3)
    )


def edge_count(a, b, c, grade):
    return sum(
        1
        for r in range(min(a, b, c) * grade + 1)
        for p in range(a * grade - r + 1)
        for q in range(c * grade - r + 1)
        if p + q + r <= b * grade
    )


def middle_coefficients(a, b, c):
    a, c = sorted((a, c))
    if b <= a:
        return Fraction(11 * b, 6), b**2
    if b <= c:
        return b + Fraction(5 * a, 6), Fraction(a * (3 * b - a), 2)
    z = b - c
    return (c + Fraction(5 * a, 6) + Fraction(min(z, a), 3),
            Fraction(3 * a * c - max(a - z, 0)**2, 2))


def straight_weights(shape):
    """Enumerate a straight semistandard tableau in row-major order."""
    alphabet = len(shape)
    cells = [(i, j) for i, width in enumerate(shape) for j in range(width)]
    entries = {}
    weights = Counter()

    def fill(k):
        if k == len(cells):
            weight = tuple(sum(v == j for v in entries.values()) for j in range(alphabet))
            weights[weight] += 1
            return
        i, j = cells[k]
        lower = max(entries.get((i, j - 1), 0), entries.get((i - 1, j), -1) + 1)
        for letter in range(lower, alphabet):
            entries[i, j] = letter
            fill(k + 1)
        entries.pop((i, j), None)

    fill(0)
    return weights


def signed_projection():
    delta = (3, 2, 1, 0)
    target = (5, 4, 2, 1)
    weights = straight_weights(delta)
    contributions = {}
    for perm in permutations(range(4)):
        inversions = sum(x > y for i, x in enumerate(perm) for y in perm[i + 1:])
        requested = tuple(target[i] + delta[i] - delta[perm[i]] for i in range(4))
        multiplicity = sum(
            value * weights[tuple(a - b for a, b in zip(requested, weight))]
            for weight, value in weights.items()
        )
        if multiplicity:
            contributions[perm] = (-1)**inversions * multiplicity
    check(contributions, {
        (0, 1, 2, 3): 18, (1, 0, 2, 3): -6, (0, 2, 1, 3): -4,
        (0, 1, 3, 2): -6, (1, 0, 3, 2): 2,
    }, "full signed projection")


def main():
    tableau_count = run_path(str(RESULTS / "numerator-counterexample/anc/witnesses.py"))["tableau_count"]
    for a, b, c in product(range(1, 5), repeat=3):
        observations = [edge_count(a, b, c, t) for t in range(5)]
        check([cubic_count(a, b, c, t) for t in range(5)], observations, (a, b, c))
        linear, quadratic = middle_coefficients(a, b, c)
        leading = observations[1] - 1 - linear - quadratic
        if min(linear, quadratic, leading) <= 0:
            raise ValueError(f"nonpositive coefficient at {(a, b, c)}")
        check([1 + linear*t + quadratic*t*t + leading*t**3 for t in range(5)],
              observations, "power basis")

    staircase = (3, 2, 1, 0)
    target = (5, 4, 2, 1)
    check(deficits(target, staircase, staircase), (1, 1, 1), "simplex loads")
    signed_projection()
    for t in range(4):
        check(tableau_count(target, staircase, staircase, t), comb(t + 3, 3), "simplex original")

    outer = (15, 12, 9, 6, 3, 2, 1)
    inner = (8, 7, 4, 2, 2, 1, 0)
    check(deficits(outer, inner, inner), (1, 3, 2, 0, 1, 1), "split loads")
    for t in range(3):
        count = cubic_count(1, 3, 2, t) * (1 + t)
        check(count, Fraction(comb(t + 2, 2) * (3 + 5*t) * (t + 1), 3), "split formula")
        check(tableau_count(outer, inner, inner, t), count, "split original")

    outer = (30, 30, 22, 21, 21, 21, 12, 9)
    first = (16, 15, 15, 15, 6, 6, 0, 0)
    second = (21, 21, 15, 12, 12, 9, 3, 0)
    loads = deficits(outer, first, second)
    check(loads, (7, 13, 21, 27, 24, 18, 9), "coupled loads")
    if loads[3] <= second[3]:
        raise ValueError("the proposed simple-edge flow should exceed the fourth row")
    check(tableau_count(outer, first, second, 1), 922, "coupled original")
    print("Passed 320 closed three-cut counts, all 24 Weyl partners and eight original tableau counts.")


if __name__ == "__main__":
    main()
