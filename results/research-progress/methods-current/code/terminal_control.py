"""Complete, bounded A89 terminal/product control; standard library only."""

if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse
import copy
from fractions import Fraction as F
from functools import reduce
from itertools import combinations
import json
from math import gcd
from pathlib import Path


BASE = ((-2, -1, -1), (-1, -2, 0), (-1, -1, 0))
DUAL = ((0, 0, -1), (1, -1, -1), (-2, 1, 3))
AA, BB, CC = F(4, 3), F(-45, 14), F(-17, 7)


def dot(a, b):
    return sum((F(x) * F(y) for x, y in zip(a, b)), F(0))


def det(a):
    if not a:
        return F(1)
    return sum(((-1) ** j * F(a[0][j]) * det(
        [row[:j] + row[j + 1:] for row in a[1:]])
        for j in range(len(a))), F(0))


def rank(a):
    if not a:
        return 0
    m = [[F(x) for x in row] for row in a]
    r = 0
    for c in range(len(m[0])):
        pivot = next((i for i in range(r, len(m)) if m[i][c]), None)
        if pivot is None:
            continue
        m[r], m[pivot] = m[pivot], m[r]
        scale = m[r][c]
        m[r] = [x / scale for x in m[r]]
        for i in range(r + 1, len(m)):
            scale = m[i][c]
            m[i] = [x - scale * y for x, y in zip(m[i], m[r])]
        r += 1
        if r == len(m):
            break
    return r


def solve_square(a, b):
    n = len(a)
    m = [[F(x) for x in a[i]] + [F(b[i])] for i in range(n)]
    for c in range(n):
        pivot = next(i for i in range(c, n) if m[i][c])
        m[c], m[pivot] = m[pivot], m[c]
        scale = m[c][c]
        m[c] = [x / scale for x in m[c]]
        for i in range(n):
            if i == c:
                continue
            scale = m[i][c]
            m[i] = [x - scale * y for x, y in zip(m[i], m[c])]
    return tuple(row[-1] for row in m)


def primitive_kernel(rows, d):
    v = [(-1) ** j * det([row[:j] + row[j + 1:] for row in rows])
         for j in range(d)]
    assert all(x.denominator == 1 for x in v)
    v = [int(x) for x in v]
    divisor = reduce(gcd, (abs(x) for x in v), 0)
    assert divisor
    v = [x // divisor for x in v]
    if next(x for x in v if x) < 0:
        v = [-x for x in v]
    assert all(dot(row, v) == 0 for row in rows)
    assert reduce(gcd, (abs(x) for x in v), 0) == 1
    return tuple(v)


def complete_domain(normals, d):
    all_rows = list(combinations(range(len(normals)), d))
    all_supports = list(combinations(range(len(normals)), d - 1))
    rows = [i for i in all_rows if det([list(normals[k]) for k in i])]
    dependent_rows = [i for i in all_rows if i not in rows]
    supports = [j for j in all_supports if rank([normals[k] for k in j]) == d - 1]
    dependent_supports = [j for j in all_supports if j not in supports]
    kernels = [primitive_kernel([list(normals[k]) for k in j], d) for j in supports]
    matrix, incidences = [], []
    for i in rows:
        entries, local = [], []
        for j, kernel in zip(supports, kernels):
            if not set(j).issubset(i):
                entries.append(0)
                continue
            missing = next(k for k in i if k not in j)
            raw = dot(normals[missing], kernel)
            assert raw.denominator == 1 and raw
            divisor = abs(int(raw))
            u = int(raw) // divisor
            entries.append(u)
            local.append({"support": list(j), "missing": missing,
                          "raw": int(raw), "divisor": divisor, "primitive": u})
        assert len(local) == d
        matrix.append(entries)
        incidences.append(local)
    return {"normals": normals, "dimension": d, "rows": rows,
            "dependent_rows": dependent_rows, "supports": supports,
            "dependent_supports": dependent_supports, "kernels": kernels,
            "matrix": matrix, "incidences": incidences}


def signs(indices):
    return {k // 2: (1 if k % 2 == 0 else -1) for k in indices}


def alpha_closed(s):
    return F(1, 8) + (AA * s[0] * s[1] + BB * s[0] * s[2]
                     + CC * s[1] * s[2]) / 24


def alpha_from_rays(s):
    rows = [[s[i] * x for x in BASE[i]] for i in range(3)]
    assert abs(det(rows)) == 1
    rays = [solve_square(rows, [int(i == j) for i in range(3)]) for j in range(3)]
    assert rays == [tuple(s[i] * x for x in DUAL[i]) for i in range(3)]
    value = F(1, 8)
    for i, j in combinations(range(3), 2):
        minors = [int(rays[i][a] * rays[j][b] - rays[i][b] * rays[j][a])
                  for a, b in combinations(range(3), 2)]
        assert reduce(gcd, (abs(x) for x in minors), 0) == 1
        value += dot(rays[i], rays[j]) * (
            1 / dot(rays[i], rays[i]) + 1 / dot(rays[j], rays[j])) / 24
    return value


def base_H(s, missing):
    if missing == 0:
        coefficient = -(AA * s[1] + BB * s[2]) / 24
    elif missing == 1:
        coefficient = -CC * s[2] / 24
    else:
        coefficient = F(0)
    return tuple(coefficient * x for x in DUAL[missing])


def field_coordinates(domain, ambient_field):
    h, ambient = [], []
    for j, kernel in zip(domain["supports"], domain["kernels"]):
        vector = tuple(ambient_field(j))
        assert len(vector) == domain["dimension"]
        assert all(dot(domain["normals"][k], vector) == 0 for k in j)
        nonzero = next(i for i, x in enumerate(kernel) if x)
        coefficient = F(vector[nonzero]) / kernel[nonzero]
        assert vector == tuple(coefficient * x for x in kernel)
        h.append(coefficient)
        ambient.append(vector)
    return h, ambient


def validate(domain, alpha, beta, h):
    assert len(domain["rows"]) == len(alpha) == len(beta)
    assert len(domain["supports"]) == len(h)
    for row, a, b in zip(domain["matrix"], alpha, beta):
        assert len(row) == len(h)
        assert a + dot(row, h) == b > 0
    count = len(domain["rows"])
    y = [F(1, count)] * count
    assert sum(y) == 1
    for j in range(len(h)):
        assert sum((y[i] * domain["matrix"][i][j] for i in range(count)), F(0)) == 0
    assert dot(y, alpha) == dot(y, beta)
    return {"weights": y, "sum": sum(y), "alpha_pairing": dot(y, alpha),
            "beta_pairing": dot(y, beta), "all_balance_coordinates_zero": True}


def caught(action):
    try:
        action()
    except (AssertionError, IndexError):
        return True
    return False


def check_roster(domain, counts):
    actual = tuple(len(domain[k]) for k in (
        "rows", "dependent_rows", "supports", "dependent_supports"))
    assert actual == counts
    n, d = len(domain["normals"]), domain["dimension"]
    assert sorted(domain["rows"] + domain["dependent_rows"]) == list(combinations(range(n), d))
    assert sorted(domain["supports"] + domain["dependent_supports"]) == list(combinations(range(n), d - 1))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    out = Path(args.output)
    assert not out.exists()
    assert all(dot(BASE[i], DUAL[j]) == int(i == j) for i in range(3) for j in range(3))
    normals3 = [tuple(s * x for x in n) for n in BASE for s in (1, -1)]
    d3 = complete_domain(normals3, 3)
    check_roster(d3, (8, 12, 12, 3))
    alpha3 = [alpha_from_rays(signs(i)) for i in d3["rows"]]
    assert alpha3 == [alpha_closed(signs(i)) for i in d3["rows"]]
    assert alpha3[0] == F(-55, 1008)
    beta3 = [F(1, 8)] * 8
    h3, H3 = field_coordinates(d3, lambda j: base_H(signs(j), next(i for i in range(3) if i not in signs(j))))
    dual3 = validate(d3, alpha3, beta3, h3)
    points = [tuple(sum(normals3[k][c] for k in i) for c in range(3)) for i in d3["rows"]]
    membership = []
    for i in d3["rows"]:
        columns = [[normals3[k][r] for k in i] for r in range(3)]
        memberships = []
        for point in points:
            coords = solve_square(columns, point)
            assert all(coords)
            memberships.append(int(all(x > 0 for x in coords)))
        membership.append(memberships)
    assert [F(sum(row), 8) for row in membership] == beta3

    normals4 = [tuple(n) + (0,) for n in normals3] + [(0, 0, 0, 1), (0, 0, 0, -1)]
    d4 = complete_domain(normals4, 4)
    check_roster(d4, (16, 54, 32, 24))
    alpha4 = [alpha_closed(signs(i)) / 2 for i in d4["rows"]]
    beta4 = [F(1, 8) * (F(1, 2) + F(signs(i)[3], 4)) for i in d4["rows"]]

    def product_H(j, reverse=False):
        s = signs(j)
        missing = next(i for i in range(4) if i not in s)
        if missing == 3:
            factor = F(1, 8) if reverse else alpha_closed(s)
            return (F(0), F(0), F(0), factor / 4)
        factor = F(1, 2) if reverse else F(1, 2) + F(s[3], 4)
        return tuple(factor * x for x in base_H(s, missing)) + (F(0),)

    h4, H4 = field_coordinates(d4, product_H)
    reverse4, reverseH4 = field_coordinates(d4, lambda j: product_H(j, True))
    dual4 = validate(d4, alpha4, beta4, h4)
    validate(d4, alpha4, beta4, reverse4)
    assert sorted(set(beta4)) == [F(1, 32), F(3, 32)]
    cross_controls = []
    for i, alpha, beta in zip(d4["rows"], alpha4, beta4):
        s = signs(i)
        a, da, db = alpha_closed(s), F(1, 8) - alpha_closed(s), F(s[3], 4)
        omitted = a / 2 + da / 2 + a * db
        assert beta - omitted == da * db != 0
        cross_controls.append({"tuple": i, "cross": da * db,
                               "without_cross": omitted, "complete": beta})

    gcd_kernel = primitive_kernel([[1, 0]], 2)
    raw = dot((1, 2), gcd_kernel)
    divisor, primitive = abs(int(raw)), int(raw) // abs(int(raw))
    assert divisor == 2 and primitive == 1 and raw != primitive
    mutations = {}
    bad_alpha = alpha3.copy()
    bad_alpha[0] = -bad_alpha[0]
    mutations["adverse_scalar_sign"] = caught(lambda: validate(d3, bad_alpha, beta3, h3))
    bad_h = h3.copy()
    bad_h[next(i for i, x in enumerate(bad_h) if x)] += 1
    mutations["shared_field_entry"] = caught(lambda: validate(d3, alpha3, beta3, bad_h))
    for key in ("rows", "dependent_rows", "supports"):
        bad = copy.deepcopy(d3)
        bad[key] = bad[key][1:]
        mutations["omit_" + key] = caught(lambda bad=bad: check_roster(bad, (8, 12, 12, 3)))
    mutations["omit_primitive_divisor"] = raw != primitive
    mutations["omit_product_cross_term"] = all(c["without_cross"] != c["complete"] for c in cross_controls)
    assert all(mutations.values())
    result = {
        "schema": "a89-complete-terminal-control/v1", "status": "COMPLETE_EXACT_CONTROL",
        "claim_ceiling": "Literal auxiliary complete cone and product fields only; no LR incidence or universal septic claim.",
        "alpha_source": "methods/frontier-025-2026-09-10/sources/PROOFS/031-THREE-CONE-PARITY-AND-METRIC.md equations (4)-(5), all ray-facet indices one",
        "q3": {"domain": d3, "alpha": alpha3, "beta": beta3, "field": h3,
               "ambient_field": H3, "dual": dual3, "points": points, "membership": membership},
        "q4_product": {"domain": d4, "alpha": alpha4, "beta": beta4,
                       "field": h4, "ambient_field": H4, "reverse_field": reverse4,
                       "reverse_ambient_field": reverseH4, "dual": dual4,
                       "cross_controls": cross_controls},
        "index_two_incidence": {"support": [[1, 0]], "completion": [1, 2],
                                "kernel": gcd_kernel, "raw": raw, "divisor": divisor,
                                "primitive": primitive},
        "negative_controls": mutations,
    }
    payload = json.dumps(result, indent=2, default=lambda x: str(x) if isinstance(x, F) else x) + "\n"
    assert len(payload.encode()) < 1024 * 1024
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("x") as handle:
        handle.write(payload)
    assert out.read_text() == payload
    print(json.dumps({"status": result["status"], "bytes": len(payload.encode()),
                      "q3_rows": 8, "q3_dependent": 12, "q4_rows": 16,
                      "q4_dependent": 54, "negative_controls": len(mutations),
                      "minimum_q3": "1/8", "minimum_q4": "1/32"}))


if __name__ == "__main__":
    main()
