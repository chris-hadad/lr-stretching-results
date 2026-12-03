"""Replay the complete ordinary polynomials on the selected search originals."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
from runpy import run_path


MODULE = Path(__file__).resolve().parents[1]
RESULTS = MODULE.parent
DATA = MODULE / "data/search-originals.json"


def check(actual, expected, context):
    if actual != expected:
        raise ValueError(f"{context}: obtained {actual}; expected {expected}")


def polynomial(values):
    """Expand the forward-difference interpolation in ordinary monomials."""
    differences = list(values)
    coefficients = [Fraction(0)] * len(values)
    basis = [Fraction(1)]
    for k in range(len(values)):
        for index, coefficient in enumerate(basis):
            coefficients[index] += differences[0] * coefficient
        differences = [right - left for left, right in zip(differences, differences[1:])]
        basis = [(left - k * right) / (k + 1)
                 for left, right in zip([Fraction(0)] + basis, basis + [Fraction(0)])]
    return coefficients


def tableau_problem(triple, grade):
    """Return an iscc lattice-point problem in original skew-row multiplicities."""
    if not __debug__:
        raise ValueError("The cumulative-coordinate chart requires active input checks")
    chart = run_path(str(MODULE / "code/search_tableau.py"))["chart"]
    coordinates, _, rows = chart(triple)
    variables = [f"x{k}" for k in range(len(coordinates))]
    conditions = []
    for _, coefficients, bound in rows:
        terms = [f"{a}*{x}" for a, x in zip(coefficients, variables) if a]
        conditions.append((" + ".join(terms) or "0") + f" <= {grade * bound}")
    return "P := { [" + ",".join(variables) + "] : " + " and ".join(conditions) + " };\ncard P;"


def replay(originals):
    few = run_path(str(RESULTS / "overlap-families/code/row_engine.py"))["lr_count"]
    many = run_path(str(RESULTS / "numerator-counterexample/anc/witnesses.py"))["tableau_count"]
    vectors = {}
    sites = 0
    for name, row in originals.items():
        triple = row["triple"]
        d = row["actual_degree"]
        first, second = row["primary_counts"], row["physical_counts"]
        check(first, second, (name, "whole independent observations"))
        check(len(first), d + 4, (name, "determining and withheld grades"))
        coeff = polynomial(first[:d + 1])
        check(coeff, list(map(Fraction, row["ordinary"])), (name, "complete recorded vector"))
        if min(coeff) <= 0 or coeff[0] != 1:
            raise ValueError(f"{name}: incorrect support, sign or degree")
        for t in range(d + 1, d + 4):
            check(sum(c * t**j for j, c in enumerate(coeff)), second[t], (name, t))
        n = len(triple[0])
        if sum(v > 0 for v in triple[2]) == 3:
            check(2*n - 5, d, (name, "three-letter degree bound"))
            direct = few(*triple)
        else:
            check((n - 1) * (n - 2) // 2, d, (name, "hive degree bound"))
            direct = many(*triple, 1)
        check(direct, first[1], (name, "original skew tableau"))
        sites += len(first)
        vectors[name] = coeff

    for left, right, q, cubic in (
        ("E4C3", "E4C4", "-377/450", "-806119/75600"),
        ("E5C3", "E5C4", "-1879/8400", "-483893/151200"),
        ("E6C3", "E6C4", "4369/7200", "5295461/907200"),
        ("E7C3", "E7C4", "1475/672", "190627/11340"),
        ("Q0P", "Q0M", "-89719181/17297280", "-2465254091471/18162144000"),
        ("Q2P", "Q2M", "-817824923/302702400", "-558763166597/9081072000"),
        ("Q4P", "Q4M", "-152443/282240", "47160415277/3632428800"),
        ("Q2P", "Q2L", "269178617/201801600", "8489233847/224224000"),
    ):
        delta = [vectors[right][j] - vectors[left][j] for j in (2, 3)]
        check(delta, list(map(Fraction, (q, cubic))), (left, right))
    check(vectors["N1"][2], Fraction(12876977, 655200), "blind interior quadratic")
    print(f"Verified {len(originals)} full vectors at {sites} paired stored grades, "
          f"{len(originals)} fresh grade-one LR counts and eight signed moves.")


def main():
    originals = json.loads(DATA.read_text())["originals"]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iscc", choices=sorted(originals), help="emit a raw tableau-count problem")
    parser.add_argument("--grade", type=int)
    args = parser.parse_args()
    if args.iscc:
        if args.grade is None or args.grade < 0:
            parser.error("--iscc requires a nonnegative --grade")
        print(tableau_problem(originals[args.iscc]["triple"], args.grade))
    else:
        if args.grade is not None:
            parser.error("--grade requires --iscc")
        replay(originals)


if __name__ == "__main__":
    main()
