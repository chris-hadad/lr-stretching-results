"""Stand-alone check of the rank-8 counterexample as printed in note.tex (Python >= 3.10, standard library only).

Written by seat y55-note (Interval Session 2088) for the note's anc/ folder.  It rebuilds the hive
polytope H of c^{nu}_{lam,mu} from the raw triple, nu = (4,4,3,3,2,2,1,1) outer, lam = (3,3,2,2,1,1),
mu = (2,2,2,1,1), and checks, in exact rational arithmetic and with no LP and no engine:

  1. the implicit-equality certificate of Remark 3.3 (35 rhombus inequalities, positive multipliers,
     summing to the zero inequality), so every one of them is an equality on H;
  2. that those 35 equalities have rank 15 and that their solution set is exactly the affine space A of
     equation (3.1), parametrised by u = (x22, x23, x31, x32, x33, x43);
  3. the relative-interior point x0 (strict on the other 49 inequalities), so dim H = 21 - 15 = 6;
  4. the 9 vertices of Table 1 (lie in H; tight constraints of rank 21; denominators 1, 2, 3);
  5. the 6 lattice points (lie in H, are exactly the integral vertices, affine rank 5), and that
     the 6 lattice points together with vertex v5 are affinely independent;
  6. c^{nu}_{lam,mu} = 6 by a direct enumeration of Littlewood-Richardson tableaux (independent of hives);
  7. the polynomial C(t+4,4)(t^2+5t+30)/30: its coefficients, its values against the lrcalc values recorded
     in package/out/r8/engine1_lrcalc.json, and G(z) = (1-z)^7 * sum P(t) z^t = 1 - z + z^2.

The vertex list and the lattice-point list are the engines' output (Normaliz and ppl; the package's own
enumeration); this script checks the listed points, not that the vertex list is complete.

Usage (from the anc/ directory):  python3 -I -B check_r8_certificate.py
Exit status 0 means every check passed.
"""
import json
import sys
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

NU = (4, 4, 3, 3, 2, 2, 1, 1)
LAM = (3, 3, 2, 2, 1, 1)
MU = (2, 2, 2, 1, 1)
N = 8

# Remark 3.3: each rhombus as ((obtuse pair), (acute pair)) with its multiplier y_r > 0.
CERT_E = [
    ((((1, 0), (0, 1)), ((0, 0), (1, 1))), 4),
    ((((1, 0), (1, 1)), ((0, 1), (2, 0))), 1),
    ((((0, 1), (1, 1)), ((1, 0), (0, 2))), 1),
    ((((1, 1), (1, 2)), ((0, 2), (2, 1))), 1),
    ((((1, 2), (0, 3)), ((0, 2), (1, 3))), 1),
    ((((0, 3), (1, 3)), ((1, 2), (0, 4))), 1),
    ((((1, 4), (0, 5)), ((0, 4), (1, 5))), 1),
    ((((0, 5), (1, 5)), ((1, 4), (0, 6))), 1),
    ((((1, 5), (1, 6)), ((0, 6), (2, 5))), 3),
    ((((0, 6), (1, 6)), ((1, 5), (0, 7))), 1),
    ((((1, 6), (0, 7)), ((0, 6), (1, 7))), 1),
    ((((1, 6), (1, 7)), ((0, 7), (2, 6))), 1),
    ((((0, 7), (1, 7)), ((1, 6), (0, 8))), 7),
    ((((1, 1), (2, 1)), ((2, 0), (1, 2))), 1),
    ((((2, 4), (2, 5)), ((1, 5), (3, 4))), 1),
    ((((2, 5), (1, 6)), ((1, 5), (2, 6))), 1),
    ((((2, 5), (2, 6)), ((1, 6), (3, 5))), 1),
    ((((1, 6), (2, 6)), ((2, 5), (1, 7))), 1),
    ((((3, 0), (2, 1)), ((2, 0), (3, 1))), 1),
    ((((3, 0), (3, 1)), ((2, 1), (4, 0))), 1),
    ((((3, 4), (2, 5)), ((2, 4), (3, 5))), 1),
    ((((4, 3), (4, 4)), ((3, 4), (5, 3))), 1),
    ((((3, 4), (4, 4)), ((4, 3), (3, 5))), 1),
    ((((5, 0), (4, 1)), ((4, 0), (5, 1))), 1),
    ((((5, 0), (5, 1)), ((4, 1), (6, 0))), 1),
    ((((4, 2), (5, 2)), ((5, 1), (4, 3))), 1),
    ((((5, 2), (4, 3)), ((4, 2), (5, 3))), 1),
    ((((6, 0), (6, 1)), ((5, 1), (7, 0))), 1),
    ((((5, 1), (6, 1)), ((6, 0), (5, 2))), 3),
    ((((6, 1), (5, 2)), ((5, 1), (6, 2))), 1),
    ((((6, 1), (6, 2)), ((5, 2), (7, 1))), 1),
    ((((5, 2), (6, 2)), ((6, 1), (5, 3))), 1),
    ((((7, 0), (6, 1)), ((6, 0), (7, 1))), 1),
    ((((7, 0), (7, 1)), ((6, 1), (8, 0))), 7),
    ((((6, 1), (7, 1)), ((7, 0), (6, 2))), 1),
]

# Equation (3.1): the 15 pivot coordinates as (constant, {free coordinate: coefficient}).
FREE = [(2, 2), (2, 3), (3, 1), (3, 2), (3, 3), (4, 3)]
SOLVED = {
    (1, 1): (7, {}), (1, 4): (13, {}), (1, 5): (14, {}), (1, 6): (14, {}), (2, 5): (16, {}),
    (4, 1): (16, {}), (5, 1): (18, {}), (5, 2): (19, {}), (6, 1): (19, {}),
    (2, 1): (-3, {(3, 1): 1}), (1, 2): (-4, {(3, 1): 1}), (1, 3): (-2, {(3, 1): 1}),
    (3, 4): (-1, {(4, 3): 1}), (4, 2): (-1, {(4, 3): 1}), (2, 4): (-3, {(4, 3): 1}),
}

# The relative-interior point, in u-coordinates (lifted through (3.1)).
X0_U = ["64/5", "72/5", "68/5", "77/5", "84/5", "93/5"]

# Table 1: the 9 vertices in u-coordinates (from package/out/r8/ppl.json, = Normaliz's extreme rays).
VERTICES_U = {
    "v0": ["13", "15", "14", "16", "18", "19"],
    "v1": ["14", "15", "14", "16", "17", "19"],
    "v2": ["13", "29/2", "27/2", "31/2", "17", "37/2"],
    "v3": ["13", "15", "14", "16", "17", "19"],
    "v4": ["13", "14", "14", "15", "16", "18"],
    "v5": ["13", "43/3", "41/3", "47/3", "17", "56/3"],
    "v6": ["13", "44/3", "41/3", "46/3", "17", "56/3"],
    "v7": ["12", "14", "13", "15", "16", "18"],
    "v8": ["12", "14", "13", "15", "17", "19"],
}
LATTICE_POINT_NAMES = ["v0", "v1", "v3", "v4", "v7", "v8"]


def partial_sums(part):
    padded = list(part) + [0] * (N - len(part))
    sums = [0]
    for value in padded:
        sums.append(sums[-1] + value)
    return sums


def boundary():
    s_nu, s_lam, s_mu = partial_sums(NU), partial_sums(LAM), partial_sums(MU)
    lab = {}
    for i in range(N + 1):
        lab[(i, 0)] = s_nu[i]
        lab[(0, i)] = s_lam[i]
        lab[(i, N - i)] = s_lam[N] + s_mu[i]
    return lab


def rhombi():
    out = []
    for i in range(N + 1):
        for j in range(N + 1 - i):
            if i + j > N - 2:
                continue
            out.append((((i + 1, j), (i, j + 1)), ((i, j), (i + 1, j + 1))))
            out.append((((i + 1, j), (i + 1, j + 1)), ((i, j + 1), (i + 2, j))))
            out.append((((i, j + 1), (i + 1, j + 1)), ((i + 1, j), (i, j + 2))))
    return out


INTERIOR = [(i, j) for i in range(1, N) for j in range(1, N - i)]
INDEX = {p: k for k, p in enumerate(INTERIOR)}
LAB = boundary()


def row_of(rh):
    """A rhombus as (coefficient vector a, constant b): the inequality is a.x >= b."""
    (o1, o2), (a1, a2) = rh
    vec = [0] * len(INTERIOR)
    const = 0
    for point, sign in ((o1, 1), (o2, 1), (a1, -1), (a2, -1)):
        if point in INDEX:
            vec[INDEX[point]] += sign
        else:
            const += sign * LAB[point]
    return vec, -const


ROWS = [row_of(rh) for rh in rhombi()]


def value(row, x):
    return sum(Fraction(c) * xi for c, xi in zip(row[0], x))


def lift(u):
    u = [Fraction(v) for v in u]
    free = dict(zip(FREE, u))
    x = []
    for p in INTERIOR:
        if p in free:
            x.append(free[p])
        else:
            const, terms = SOLVED[p]
            x.append(Fraction(const) + sum(Fraction(c) * free[f] for f, c in terms.items()))
    return x


def rank(matrix):
    m = [[Fraction(v) for v in r] for r in matrix]
    rk, ncols = 0, len(m[0]) if m else 0
    for c in range(ncols):
        piv = next((i for i in range(rk, len(m)) if m[i][c] != 0), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][c] != 0:
                f = m[i][c] / m[rk][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk


def lr_tableaux(outer, inner, content):
    """Littlewood-Richardson tableaux of shape outer/inner and the given content (reverse reading word lattice)."""
    rows = len(outer)
    inner = list(inner) + [0] * (rows - len(inner))
    cells = [(r, c) for r in range(rows) for c in range(outer[r] - 1, inner[r] - 1, -1)]  # right to left, top down
    need = list(content)
    found = []
    filling = {}

    def ok(r, c, v, counts):
        if c + 1 < outer[r] and (r, c + 1) in filling and filling[(r, c + 1)] < v:
            return False  # rows weakly increase left to right
        if r > 0 and c >= inner[r - 1] and c < outer[r - 1] and filling[(r - 1, c)] >= v:
            return False  # columns strictly increase downward
        if v > 1 and counts[v - 1] + 1 > counts[v - 2]:
            return False  # lattice word
        return True

    def rec(k, counts):
        if k == len(cells):
            found.append(dict(filling))
            return
        r, c = cells[k]
        for v in range(1, len(need) + 1):
            if counts[v - 1] < need[v - 1] and ok(r, c, v, counts):
                filling[(r, c)] = v
                counts[v - 1] += 1
                rec(k + 1, counts)
                counts[v - 1] -= 1
                del filling[(r, c)]

    rec(0, [0] * len(need))
    return found


def main():
    failures = []

    def check(name, cond):
        print(("[ok]   " if cond else "[FAIL] ") + name)
        if not cond:
            failures.append(name)

    check("84 rhombus inequalities on 21 interior coordinates", len(ROWS) == 84 and len(INTERIOR) == 21)
    rh_list = rhombi()
    e_idx = [rh_list.index(rh) for rh, _ in CERT_E]
    check("the 35 certificate rhombi are distinct rhombi of the grid", len(set(e_idx)) == 35)
    comb_vec = [Fraction(0)] * 21
    comb_b = Fraction(0)
    for (rh, y), r in zip(CERT_E, e_idx):
        for k in range(21):
            comb_vec[k] += y * ROWS[r][0][k]
        comb_b += y * ROWS[r][1]
    check("sum of y_r * (a_r.x - b_r) is identically 0 (Remark 3.3, multipliers all positive)",
          all(v == 0 for v in comb_vec) and comb_b == 0 and all(y > 0 for _, y in CERT_E))
    a_e = [ROWS[r][0] for r in e_idx]
    check("rank of the 35 equalities is 15", rank(a_e) == 15)
    generic = lift(["1/7", "2/11", "3/13", "5/17", "7/19", "11/23"])
    sample = [lift([str(k + 1 if i == j else 0) for i in range(6)]) for j in range(6)] + [lift(["0"] * 6)]
    check("the affine space (3.1) satisfies all 35 equalities (so, by rank, equals their solution set)",
          all(value(ROWS[r], x) == ROWS[r][1] for r in e_idx for x in sample + [generic]))
    x0 = lift(X0_U)
    off = [r for r in range(84) if r not in set(e_idx)]
    check("x0 is strict on the other 49 inequalities, so dim H = 21 - 15 = 6",
          all(value(ROWS[r], x0) > ROWS[r][1] for r in off) and all(value(ROWS[r], x0) == ROWS[r][1] for r in e_idx))
    verts = {k: lift(v) for k, v in VERTICES_U.items()}
    for k, x in verts.items():
        in_h = all(value(row, x) >= row[1] for row in ROWS)
        tight = [ROWS[r][0] for r in range(84) if value(ROWS[r], x) == ROWS[r][1]]
        check(f"{k} lies in H and is a vertex (tight constraints of rank 21)", in_h and rank(tight) == 21)
    dens = sorted({max(Fraction(c).denominator for c in x) for x in verts.values()})
    check("vertex denominators are exactly {1, 2, 3}", dens == [1, 2, 3])
    integral = sorted(k for k, x in verts.items() if all(c.denominator == 1 for c in x))
    check("the integral vertices are exactly the 6 listed lattice points", integral == sorted(LATTICE_POINT_NAMES))
    pkg_points = Path(__file__).resolve().parent / "package" / "out" / "r8" / "lattice_points_t1.json"
    with open(pkg_points, encoding="utf-8") as fh:
        recorded = json.load(fh)
    rec_set = {tuple(Fraction(c) for c in p) for p in recorded["points"]}
    check("the 6 lattice points equal the package's own enumeration (package/out/r8/lattice_points_t1.json)",
          recorded["count"] == 6 and rec_set == {tuple(verts[k]) for k in LATTICE_POINT_NAMES})
    base = verts["v3"]
    diffs = [[a - b for a, b in zip(verts[k], base)] for k in LATTICE_POINT_NAMES if k != "v3"]
    check("the 6 lattice points have affine rank 5 (a 5-simplex)", rank(diffs) == 5)
    check("the lattice points and v5 are 7 affinely independent points of H (dim H >= 6)",
          rank(diffs + [[a - b for a, b in zip(verts["v5"], base)]]) == 6)
    tabs = lr_tableaux(NU, LAM, MU)
    words = sorted(tuple(t[(r, c)] for r in range(len(NU)) for c in range(NU[r] - 1, (list(LAM) + [0] * 8)[r] - 1, -1))
                   for t in tabs)
    for w in words:
        print("       LR tableau, reading word", "".join(map(str, w)))
    check("c^nu_{lam,mu} = 6 by Littlewood-Richardson tableaux", len(tabs) == 6)

    def p_closed(t):
        return Fraction(comb(t + 4, 4) * (t * t + 5 * t + 30), 30)

    pkg_lr = Path(__file__).resolve().parent / "package" / "out" / "r8" / "engine1_lrcalc.json"
    with open(pkg_lr, encoding="utf-8") as fh:
        lr_vals = {int(k): v for k, v in json.load(fh)["values"].items()}
    check("C(t+4,4)(t^2+5t+30)/30 equals the recorded lrcalc values at t = 0..12",
          all(p_closed(t) == lr_vals[t] for t in range(13)))
    g = [sum((-1) ** j * comb(7, j) * p_closed(k - j) for j in range(0, k + 1)) for k in range(12)]
    check("G(z) = (1-z)^7 sum_t P(t) z^t = 1 - z + z^2 (coefficients through z^11)", g == [1, -1, 1] + [0] * 9)
    check("G_1 = P(1) - (d+1) = 6 - 7 = -1", p_closed(1) - 7 == -1)
    # coefficients of P by exact interpolation on t = 0..6 (degree 6)
    coeffs = [Fraction(0)] * 7
    for i in range(7):
        basis = [Fraction(1)]
        denom = Fraction(1)
        for j in range(7):
            if j == i:
                continue
            basis = [Fraction(0)] + basis
            for k in range(len(basis) - 1):
                basis[k] -= j * basis[k + 1]
            denom *= (i - j)
        for k in range(7):
            coeffs[k] += p_closed(i) * basis[k] / denom
    expected = [Fraction(v) for v in ["1", "9/4", "331/180", "35/48", "23/144", "1/48", "1/720"]]
    check("coefficients 1, 9/4, 331/180, 35/48, 23/144, 1/48, 1/720 (all positive)", coeffs == expected)
    for k in range(4, 9):
        def fam(t, k=k):
            return Fraction(comb(t + k, k) * (t * t + (k + 1) * t + (k + 1) * (k + 2)), (k + 1) * (k + 2))
        gk = [sum((-1) ** j * comb(k + 3, j) * fam(m - j) for j in range(0, m + 1)) for m in range(k + 6)]
        check(f"family form k = {k}: G = 1 - z + z^2 over (1-z)^{k + 3}, P(1) = {k + 2} = d",
              gk == [1, -1, 1] + [0] * (k + 3) and fam(1) == k + 2)
    print("all checks passed" if not failures else f"{len(failures)} check(s) FAILED")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
