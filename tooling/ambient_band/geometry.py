"""Independent finite hive geometry and exact lattice arithmetic.

Derived from the mathematical definitions in accepted Pro027 038/040/042
and Pro029 Unit12 proof001. No provider program is imported or executed.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd


PERMS = tuple(permutations(range(4)))
EPSILON = Fraction(102306547, 304687500000)
UNTOUCHED = Fraction(11, 32760)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def determinant(matrix):
    """Fraction-free Bareiss elimination, with exact pivoting and sign."""
    a = [list(row) for row in matrix]
    n = len(a)
    require(all(len(row) == n for row in a), "non-square determinant")
    if not n:
        return 1
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if a[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value = a[i][j] * pivot - a[i][k] * a[k][j]
                require(value % previous == 0, "inexact Bareiss division")
                a[i][j] = value // previous
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def sparse_rows(rows):
    return [dict((i, x) for i, x in enumerate(row) if x) for row in rows]


def dot(a, b):
    return sum(value * b.get(i, 0) for i, value in a.items())


def gram(rows):
    return [[dot(a, b) for b in rows] for a in rows]


def lattice_index(rows):
    """Gcd of ALL maximal minors; early exit at gcd one is exact."""
    q = len(rows)
    columns = sorted(set().union(*(set(row) for row in rows)))
    answer = 0
    for selected in combinations(columns, q):
        answer = gcd(answer, abs(determinant(
            [[row.get(c, 0) for c in selected] for row in rows])))
        if answer == 1:
            break
    return answer


def signed_word(rows, permutation=(0, 1, 2, 3)):
    """Sorted nonzero columns after one whole-coordinate sign choice.

    In balanced ternary the sign of sum(v_i 3**(3-i)) is the sign of
    the first nonzero entry. Adding 40 converts to ordinary digits v_i+1.
    Individual generator signs are never changed.
    """
    require(len(rows) == 4, "word requires four generators")
    require(tuple(sorted(permutation)) == (0, 1, 2, 3), "bad permutation")
    columns = defaultdict(int)
    for weight, row_id in zip((27, 9, 3, 1), permutation):
        for coordinate, value in rows[row_id].items():
            require(value in (-1, 1), "non-ternary normal")
            columns[coordinate] += weight * value
    require(all(columns.values()), "unexpected balanced-ternary zero")
    return tuple(sorted(40 + abs(value) for value in columns.values()))


def decode_word(word):
    require(tuple(sorted(word)) == tuple(word), "unsorted source word")
    columns = []
    for encoded in word:
        require(type(encoded) is int and 41 <= encoded <= 80,
                "invalid source column")
        digits = []
        value = encoded
        for _ in range(4):
            value, digit = divmod(value, 3)
            digits.append(digit - 1)
        column = tuple(reversed(digits))
        require(next(x for x in column if x) == 1, "negative leading column")
        columns.append(column)
    return tuple(tuple(c[i] for c in columns) for i in range(4))


def canonical_word(rows):
    return min((signed_word(rows, p), i) for i, p in enumerate(PERMS))


def explicit_coordinate_map(rows, permutation, source_word):
    """An actual signed bijection, useful for witnesses and negative controls."""
    source_columns = list(zip(*decode_word(source_word)))
    target = defaultdict(list)
    positions = sorted(set().union(*(set(r) for r in rows)))
    for pos in positions:
        column = tuple(rows[i].get(pos, 0) for i in permutation)
        sign = next(x for x in column if x)
        normalized = tuple(sign * x for x in column)
        target[normalized].append((pos, sign))
    result = []
    for source_pos, column in enumerate(source_columns):
        require(target[column], "no signed-coordinate bijection")
        target_pos, sign = target[column].pop()
        require(all(sign * rows[permutation[i]].get(target_pos, 0) == column[i]
                    for i in range(4)), "coordinate witness equation")
        result.append((source_pos, target_pos, sign))
    require(not any(target.values()), "unused target coordinate")
    return result


def atlas(n):
    """Every full rhombus from the two triangles incident on an interior edge."""
    points = tuple((i, j) for i in range(1, n) for j in range(1, n - i))
    point_ids = dict((p, i) for i, p in enumerate(points))
    triangles = []
    for i in range(n):
        for j in range(n - i):
            triangles.append(((i, j), (i + 1, j), (i, j + 1)))
            if i + j + 2 <= n:
                triangles.append(((i + 1, j), (i, j + 1), (i + 1, j + 1)))
    edge_opposites = defaultdict(list)
    for triangle in triangles:
        for edge in combinations(triangle, 2):
            edge_opposites[tuple(sorted(edge))].append(
                next(v for v in triangle if v not in edge))
    full = []
    for edge, opposites in edge_opposites.items():
        require(len(opposites) in (1, 2), "non-manifold triangular edge")
        if len(opposites) == 2:
            full.append(tuple(sorted([(*v, 1) for v in edge]
                                     + [(*v, -1) for v in opposites])))
    full = tuple(sorted(full))
    require(len(full) == 3 * n * (n - 1) // 2, "full-rhombus count")
    require(len(set(full)) == len(full), "duplicate full rhombus")
    preimages = defaultdict(list)
    for rhombus in full:
        row = [0] * len(points)
        for i, j, value in rhombus:
            if (i, j) in point_ids:
                row[point_ids[(i, j)]] = value
        divisor = 0
        for value in row:
            divisor = gcd(divisor, abs(value))
        if divisor:
            primitive = tuple(v // divisor for v in row)
            preimages[primitive].append(rhombus)
    normals = tuple(sorted(preimages))
    sparse = sparse_rows(normals)
    adjacency = [0] * len(normals)
    positions = defaultdict(list)
    for row_id, row in enumerate(sparse):
        for coordinate in row:
            positions[coordinate].append(row_id)
    for row_ids in positions.values():
        mask = sum(1 << i for i in row_ids)
        for i in row_ids:
            adjacency[i] |= mask ^ (1 << i)
    return {"rank": n, "points": points, "normals": normals, "sparse": sparse,
            "full": full, "preimages": preimages, "adjacency": adjacency}


def connected(ids, adjacency):
    remaining = sum(1 << i for i in ids)
    frontier = 1 << ids[0]
    while frontier:
        remaining &= ~frontier
        neighbors = 0
        while frontier:
            bit = frontier & -frontier
            neighbors |= adjacency[bit.bit_length() - 1]
            frontier ^= bit
        frontier = neighbors & remaining
    return remaining == 0


def connected_fours(adjacency, low=0, high=None):
    """All increasing triples, completed by a vertex meeting each component."""
    size = len(adjacency)
    if high is None:
        high = size
    require(0 <= low <= high <= size, "invalid least-ID range")
    for i in range(low, min(high, size - 3)):
        for j in range(i + 1, size - 2):
            ij = bool(adjacency[i] & (1 << j))
            for k in range(j + 1, size - 1):
                ik = bool(adjacency[i] & (1 << k))
                jk = bool(adjacency[j] & (1 << k))
                edges = ij + ik + jk
                if edges >= 2:
                    candidates = adjacency[i] | adjacency[j] | adjacency[k]
                elif ij:
                    candidates = (adjacency[i] | adjacency[j]) & adjacency[k]
                elif ik:
                    candidates = (adjacency[i] | adjacency[k]) & adjacency[j]
                elif jk:
                    candidates = (adjacency[j] | adjacency[k]) & adjacency[i]
                else:
                    candidates = adjacency[i] & adjacency[j] & adjacency[k]
                candidates &= ~((1 << (k + 1)) - 1)
                while candidates:
                    bit = candidates & -candidates
                    yield i, j, k, bit.bit_length() - 1
                    candidates ^= bit


def validate_templates(system, functionals):
    templates = system["templates"]
    vectors = functionals["template_vectors"]
    coefficients = list(map(Fraction, functionals["coefficients"]))
    require(len(templates) == len(vectors) == 399, "template count")
    require(len(coefficients) == system["variables"] == 621, "parameter count")
    used_keys = set()
    result = []
    import json
    for i, (template, vector) in enumerate(zip(templates, vectors)):
        require(template["id"] == i, "template ID")
        flags, positions, rows = json.loads(template["key"])
        require(template["key"] not in used_keys, "duplicate template key")
        used_keys.add(template["key"])
        require(positions == template["positions"] and rows == template["normals"],
                "template key/body mismatch")
        require(positions == sorted(positions) and len(set(map(tuple, positions))) == len(positions),
                "template position order")
        require(min(p[0] for p in positions) == min(p[1] for p in positions) == 0,
                "template anchor not normalized")
        require(rows == sorted(rows) and len(rows) == 3, "template row order")
        require(all(len(row) == len(positions) for row in rows), "template row width")
        require(all(x in (-1, 0, 1) for row in rows for x in row), "template entry")
        require(all(any(row[j] for row in rows) for j in range(len(positions))),
                "unused template position")
        v = tuple(map(Fraction, vector))
        require(len(v) == len(positions), "template vector width")
        start = template["start"]
        basis = template["basis"]
        require(0 <= start <= start + len(basis) <= len(coefficients), "basis slice")
        require(all(len(row) == len(v) for row in basis), "basis width")
        require(v == tuple(sum(coefficients[start + k] * basis[k][j]
                               for k in range(len(basis))) for j in range(len(v))),
                "coefficient/vector mismatch")
        require(all(sum(a * b for a, b in zip(row, v)) == 0 for row in rows),
                "template vector outside kernel")
        require(lattice_index(sparse_rows(rows)) > 0, "dependent template")
        require(len(flags) == 3 and all(x in (0, 1) for x in flags), "template flags")
        result.append((tuple(flags), tuple(map(tuple, positions)), rows, v))
    return result


def matching_supports(model, templates):
    """Translate every literal directed template through every possible anchor."""
    n = model["rank"]
    point_ids = dict((p, i) for i, p in enumerate(model["points"]))
    row_ids = dict((row, i) for i, row in enumerate(model["normals"]))
    matched = {}
    for template_id, (flags, positions, rows, vector) in enumerate(templates):
        for a, b in product(range(1, n), repeat=2):
            translated = tuple((a + i, b + j) for i, j in positions)
            if any(p not in point_ids for p in translated):
                continue
            actual_flags = (int(any(i == 1 for i, j in translated)),
                            int(any(j == 1 for i, j in translated)),
                            int(any(i + j == n - 1 for i, j in translated)))
            if actual_flags != flags:
                continue
            support = [point_ids[p] for p in translated]
            full_rows = []
            for row in rows:
                full = [0] * len(point_ids)
                for pos, value in zip(support, row):
                    full[pos] = value
                full_rows.append(tuple(full))
            if any(row not in row_ids for row in full_rows):
                continue
            ids = tuple(sorted(row_ids[row] for row in full_rows))
            require(len(set(ids)) == 3, "duplicate matched generator")
            require(ids not in matched, "multiple templates for one support")
            full_vector = {pos: value for pos, value in zip(support, vector) if value}
            index = lattice_index([model["sparse"][i] for i in ids])
            require(index > 0, "dependent matching triple")
            matched[ids] = {"vector": full_vector, "index": index,
                            "template": template_id}
    return matched


def affected_configurations(model, supports):
    """Retain nonzero individual changes even if their total later cancels."""
    affected = set()
    for ids, support in supports.items():
        for extra, normal in enumerate(model["sparse"]):
            if extra not in ids and dot(support["vector"], normal):
                affected.add(tuple(sorted((*ids, extra))))
    return sorted(affected)


def correction(model, ids, supports):
    rows = [model["sparse"][i] for i in ids]
    index = lattice_index(rows)
    require(index > 0, "dependent affected configuration")
    events = []
    total = Fraction(0)
    for extra in ids:
        facet = tuple(i for i in ids if i != extra)
        support = supports.get(facet)
        if support is None:
            continue
        numerator = dot(support["vector"], model["sparse"][extra])
        divisor, remainder = divmod(index, support["index"])
        require(remainder == 0 and divisor > 0, "non-integral primitive quotient factor")
        delta = Fraction(numerator, divisor)
        events.append([list(facet), extra, str(divisor), str(delta), support["template"]])
        total += delta
    events.sort()
    return index, total, events


def rhombus_preimages(model, ids):
    for choice in product(*(model["preimages"][model["normals"][i]] for i in ids)):
        points = {(i, j) for row in choice for i, j, _ in row}
        gaps = (min(i for i, j in points), min(j for i, j in points),
                model["rank"] - max(i + j for i, j in points))
        yield choice, gaps
