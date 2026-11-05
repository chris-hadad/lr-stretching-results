"""Independent A84 full lower-band reconstruction from written Unit9 equations.

No provider program, certificate numerator or peer output is an input.
Each product is built from integer affine factors.  The working denominator
12*(3m+3)! clears the factorial products, c0^2 and /3 partners.  G uses Fraction.
This version is frozen; any repair must use a new filename/attempt identity.
"""
from __future__ import annotations

if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse
from fractions import Fraction as F
import hashlib
import json
from math import comb, factorial, gcd, lcm
from pathlib import Path
import resource
import time
from datetime import datetime, timezone

SOURCE = Path(__file__).resolve().parents[3] / 'proofs/A84-FOUR-LETTER-ALL-HEIGHT-v1.md'


def umul_linear(p, slope, shift):
    q = [0] * (len(p) + 1)
    for k, x in enumerate(p):
        q[k] += shift * x
        q[k + 1] += slope * x
    return q


def umul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                if y:
                    out[i + j] += x * y
    return out


def uproduct(factors):
    p = [1]
    for slope, shift in factors:
        p = umul_linear(p, slope, shift)
    return p


def bin_factors(slope, shift, k):
    assert k >= 0
    return [(slope, shift - r) for r in range(k)]


def uadd_scaled(out, p, numerator, denominator, common):
    assert common % denominator == 0
    scale = numerator * (common // denominator)
    assert len(p) <= len(out)
    for k, x in enumerate(p):
        out[k] += scale * x


def padded_uni(p, degree):
    assert len(p) <= degree + 1
    return p + [0] * (degree + 1 - len(p))


def zeros(degree):
    return [[0] * (k + 1) for k in range(degree + 1)]


def bmul_linear(p, aa, bb, shift):
    out = zeros(len(p))
    for k, row in enumerate(p):
        for j, x in enumerate(row):
            if x:
                out[k][j] += shift * x
                out[k + 1][j] += aa * x
                out[k + 1][j + 1] += bb * x
    return out


def bproduct(factors):
    p = [[1]]
    for aa, bb, shift in factors:
        p = bmul_linear(p, aa, bb, shift)
    return p


def bbin_factors(form, shift, k):
    return [(form[0], form[1], shift - r) for r in range(k)]


def badd_scaled(out, p, numerator, denominator, common):
    assert common % denominator == 0
    scale = numerator * (common // denominator)
    assert len(p) <= len(out)
    for k, row in enumerate(p):
        for j, x in enumerate(row):
            out[k][j] += scale * x


def badd(out, p, scale=1):
    for k, row in enumerate(p):
        for j, x in enumerate(row):
            out[k][j] += scale * x


def embed_univariate(p, form):
    out = zeros(len(p) - 1)
    for k, x in enumerate(p):
        if x:
            for j in range(k + 1):
                out[k][j] = x * comb(k, j) * form[0] ** (k - j) * form[1] ** j
    return out


def beval(p, a, b):
    return sum(x * a ** (k - j) * b ** j for k, row in enumerate(p) for j, x in enumerate(row))


def ray(p, a, b):
    return [sum(x * a ** (k - j) * b ** j for j, x in enumerate(row)) for k, row in enumerate(p)]


def ueval(p, x):
    out = 0
    for c in reversed(p):
        out = out * x + c
    return out


def reduced_uni(p, common):
    g = common
    for x in p:
        g = gcd(g, x)
    return {'denominator': str(common // g), 'numerators': [str(x // g) for x in p]}


def reduced_bi(p, common):
    g = common
    for row in p:
        for x in row:
            g = gcd(g, x)
    return {'denominator': str(common // g), 'rows': [[str(x // g) for x in row] for row in p]}


def strict_report(p, common):
    allc = [(k, j, x) for k, row in enumerate(p) for j, x in enumerate(row)]
    return {
        'slots': len(allc),
        'positive': sum(x > 0 for _, _, x in allc),
        'zeros': sum(x == 0 for _, _, x in allc),
        'negative': sum(x < 0 for _, _, x in allc),
        'actual_degree': max(k for k, _, x in allc if x),
        'minimum': str(min(F(x, common) for _, _, x in allc)),
        'nonpositive_locations': [[k, j] for k, j, x in allc if x <= 0],
    }


def c_factors(j):
    if j == 0:
        return [(1, 3), (1, 2)], 2
    if j == 1:
        return [(1, 3)], 1
    assert j == 2
    return [], 1


def cap_moments(m, common):
    n, d = 3 * m + 2, 3 * m + 3
    Wparts = [[0] * (n + 1) for _ in range(3)]
    uadd_scaled(Wparts[0], uproduct(bin_factors(3, n, n)), 1, factorial(n), common)
    for j in range(3):
        extra, den = c_factors(j)
        p = uproduct(extra + bin_factors(2, 3 * m - 1, 3 * m + j))
        uadd_scaled(Wparts[1], p, 1, den * factorial(3 * m + j), common)
    for j in range(3):
        fj, dj = c_factors(j)
        for k in range(3):
            fk, dk = c_factors(k)
            q = 3 * m - 2 + j + k
            p = uproduct(fj + fk + bin_factors(1, 3 * m - 4, q))
            uadd_scaled(Wparts[2], p, 1, dj * dk * factorial(q), common)
    W = [x - m * y + comb(m, 2) * z for x, y, z in zip(*Wparts)]
    Jparts = [[0] * (d + 1) for _ in range(3)]
    term_counts = []
    for j in range(3):
        terms = 0
        for h in range(j + 1):
            for a in range(j - h + 1):
                pref = (-1) ** h * comb(j, h) * comb(j - h, a)
                for i in range(2 * m + 2 - h - a):
                    k1 = 2 * m + 1 - h - a - i
                    k2 = m + h + 2 + i
                    factors = bin_factors(2 - j, 2 * m + 2 - j - a, k1)
                    factors += [(1, 1)] * a
                    factors += bin_factors(1, m + 1, k2)
                    p = uproduct(factors)
                    uadd_scaled(Jparts[j], p, pref * comb(j + h + 1 + i, i), factorial(k1) * factorial(k2), common)
                    terms += 1
        term_counts.append(terms)
    J = [x - m * y + comb(m, 2) * z for x, y, z in zip(*Jparts)]
    # Entire J0 identity, independently multiplied from rising factors.
    expected = [0] * (d + 1)
    factors = [(1, r) for r in range(1, m + 2)]
    factors += [(2, r) for r in range(1, 2 * m + 2)]
    factors += [(1, 0)]
    uadd_scaled(expected, uproduct(factors), 2, 3 * factorial(m + 1) * factorial(2 * m + 1), common)
    assert expected == Jparts[0], 'Full uncapped-moment identity'
    assert W[0] == common and W[-1] > 0
    assert J[0] == 0
    assert ueval(Wparts[1], 0) == 0
    assert all(ueval(Wparts[2], s) == 0 for s in (0, 1))
    assert ueval(Jparts[1], 0) == 0
    assert all(ueval(Jparts[2], s) == 0 for s in (0, 1))
    return W, J, Wparts, Jparts, term_counts


def forward_phi(m, j, kind, S, U, v, common):
    d = 3 * m + 3
    out = zeros(d)
    if kind == 'X':
        assert j in (0, 1)
        left = S if j == 0 else (0, 0)
        shift = m + 1 if j == 0 else m
    else:
        assert kind == 'E' and j in (0, 1, 2)
        left = ((1 - j) * S[0] + U[0], (1 - j) * S[1] + U[1])
        shift = m + 2 - j
    for i in range(m + 1):
        k1 = m - i
        k2 = 2 * m + 3 + i
        p = bproduct(bbin_factors(left, shift, k1) + bbin_factors(v, 2 * m + 1, k2))
        badd_scaled(out, p, comb(2 * j + 1 + i, i), factorial(k1) * factorial(k2), common)
    return out


def cone_field(m, cone, W, J, common):
    n, d = 3 * m + 2, 3 * m + 3
    S, U = ((1, 2), (1, 3)) if cone == 'lower' else ((2, 1), (3, 2))
    v = (2 * S[0] - U[0], 2 * S[1] - U[1])
    w = (3 * S[0] - 2 * U[0], 3 * S[1] - 2 * U[1])
    H = (U[0], U[1], 1)
    components = {}
    components['HW'] = bmul_linear(embed_univariate(W, S), *H)
    components['minus4J'] = embed_univariate(J, S)
    components['minus4J'] = [[-4 * x for x in row] for row in components['minus4J']]
    qform = (S[0] + v[0], S[1] + v[1])
    p = bproduct(bbin_factors(qform, n - 1, n) + [H])
    components['minus2Hbn_over3'] = zeros(d)
    badd_scaled(components['minus2Hbn_over3'], p, -2, 3 * factorial(n), common)
    cap = zeros(d)
    for j in range(3):
        uf, den = c_factors(j)
        factors = [(S[0] * slope, S[1] * slope, shift) for slope, shift in uf]
        factors += bbin_factors(v, 3 * m - 2, 3 * m + j) + [H]
        badd_scaled(cap, bproduct(factors), 2 * m, 3 * den * factorial(3 * m + j), common)
    components['plus2mHPcap_over3'] = cap
    A2 = zeros(d)
    if cone == 'lower':
        badd_scaled(A2, bproduct(bbin_factors(w, n - 2, n) + [H]), 1, factorial(n), common)
    components['HA2_supported'] = A2
    phis = {f'{kind}{j}': forward_phi(m, j, kind, S, U, v, common) for kind, js in (('X', (0, 1)), ('E', (0, 1, 2))) for j in js}
    X, E = zeros(d), zeros(d)
    badd(X, phis['X0']); badd(X, phis['X1'], -m)
    badd(E, phis['E0']); badd(E, phis['E1'], -m); badd(E, phis['E2'], comb(m, 2))
    components['plus4X'] = [[4 * x for x in row] for row in X]
    components['plus6E'] = [[6 * x for x in row] for row in E]
    C = zeros(d)
    for p in components.values():
        badd(C, p)
    assert [len(row) for row in C] == list(range(1, d + 2))
    assert C[0] == [common]
    report = strict_report(C, common)
    assert report['actual_degree'] == d
    assert report['positive'] == report['slots'], report
    return C, components, phis, S, U, v, w, report


def choose_integer(n, k):
    assert n >= 0 and k >= 0
    return comb(n, k) if n >= k else 0


def moment_sum(m, j, T, v):
    if v < 2:
        return 0
    alpha, p, K = 2 * m - 2 * j + 2, 2 * j + 1, T - j * (CURRENT_S + 1)
    assert K >= v - 2
    return sum(choose_integer(r + alpha - 1, alpha - 1) * choose_integer(v - 2 - r + p, p) * choose_integer(K - r + m, m) for r in range(v - 1))


def local_controls(m, lower, upper, Wparts, Jparts, common):
    global CURRENT_S
    d, n = 3 * m + 3, 3 * m + 2
    lo, up = lower[0], upper[0]
    assert ray(lo, 0, 1) == ray(up, 1, 0), 'Full knot equality S=2t,U=3t'
    boundaries = {
        'S=U': reduced_uni(ray(lo, 1, 0), common),
        '2U=3S': reduced_uni(ray(lo, 0, 1), common),
        'U=2S': reduced_uni(ray(up, 0, 1), common),
    }
    current_checks = []
    for CURRENT_S in (2, 3):
        for vv in range(CURRENT_S + 1):
            uu = 2 * CURRENT_S - vv
            aa, bb = 3 * CURRENT_S - 2 * uu, uu - CURRENT_S
            field = lower
            cone = 'lower'
            if aa < 0:
                aa, bb = vv, 2 * uu - 3 * CURRENT_S
                field, cone = upper, 'upper'
            for kind, js in (('X', (0, 1)), ('E', (0, 1, 2))):
                T = CURRENT_S + vv - 1 if kind == 'X' else 3 * CURRENT_S
                for j in js:
                    value = beval(field[2][f'{kind}{j}'], aa, bb)
                    expected = moment_sum(m, j, T, vv)
                    assert value == common * expected
                    current_checks.append({'S': CURRENT_S, 'U': uu, 'v': vv, 'kind': kind, 'j': j, 'cone': cone, 'a': aa, 'b': bb, 'moment': str(expected)})
    assert all(all(x == 0 for x in row) for row in upper[1]['HA2_supported'])
    assert beval(lower[1]['HA2_supported'], 0, 1) == 0
    assert beval(lower[1]['HA2_supported'], 1, 0) == 0
    assert beval(lower[1]['HA2_supported'], 2, 0) > 0
    # Hostile continuation, constructed separately and never included in C.
    H = (upper[4][0], upper[4][1], 1)
    bogus = zeros(d)
    badd_scaled(bogus, bproduct(bbin_factors(upper[6], n - 2, n) + [H]), 1, factorial(n), common)
    assert any(x for row in bogus for x in row)
    assert bogus != upper[1]['HA2_supported']
    # Incorrect strict shifts create nonempty v=1 terms.  Correct terms vanish.
    correct_cap_birth = choose_integer(1 + 3 * m - 2, 3 * m)
    wrong_cap_birth = choose_integer(1 + 3 * m - 1, 3 * m)
    correct_phi_birth = choose_integer(1 + 2 * m + 1, 2 * m + 3)
    wrong_phi_birth = choose_integer(1 + 2 * m + 2, 2 * m + 3)
    assert correct_cap_birth == correct_phi_birth == 0
    assert wrong_cap_birth > 0 and wrong_phi_birth > 0
    # Pair omissions change whole univariate objects; empty-support values persist.
    assert any(Wparts[2]) and any(Jparts[2])
    assert all(ueval(Wparts[2], s) == ueval(Jparts[2], s) == 0 for s in (0, 1))
    return {
        'boundary_arrays': boundaries,
        'direct_auxiliary_moment_controls': current_checks,
        'moment_control_count': len(current_checks),
        'strict_birth_wrong_shift_controls': {'correct_cap_at_v1': correct_cap_birth, 'incorrect_cap_at_v1': wrong_cap_birth, 'correct_phi_at_v1': correct_phi_birth, 'incorrect_phi_at_v1': wrong_phi_birth},
        'wrong_upper_A2_continuation': reduced_bi(bogus, common),
        'double_cap_W_nonzero_and_empty_at_S0_S1': True,
        'double_cap_J_nonzero_and_empty_at_S0_S1': True,
        'A2_zero_upper_and_at_w0_w1_positive_w2': True,
        'full_knot_equality': True,
    }


def fraction_poly_product(factors):
    p = [F(1)]
    for slope, shift in factors:
        p = umul_linear(p, slope, shift)
    return p


def a_poly(k, slope):
    return fraction_poly_product([(F(slope, r), F(1)) for r in range(1, k + 1)])


def fadd(out, p, scale=F(1)):
    assert len(p) <= len(out)
    for k, x in enumerate(p):
        out[k] += scale * x


def reserve(m):
    n, d = 3 * m + 2, 3 * m + 3
    R = fraction_poly_product([(F(3, r), F(1)) for r in range(2, n + 1)])
    P = umul(a_poly(m + 1, 1), a_poly(2 * m + 1, 2))
    pbar = [F(2), F(2), F(1, 2)]
    Hbar = [F(409, 1458), F(603, 1540), F(37207, 110880), F(22387, 110880), F(2599, 36960), F(367, 36960)]
    U3 = [F(0), F(7, 30), F(1), F(4, 9), F(2, 9), F(1, 36)]
    N5 = [F(0), F(1), F(1361, 1680), F(427, 1080)]
    c0 = [F(3), F(5, 2), F(1, 2)]
    out = [F(0)] * (d + 1)
    fadd(out, umul([F(1), F(27, 8), F(3)], R))
    terms = [
        ([F(0), F(8, 3)], P),
        (umul([F(0), F(1), F(1)], pbar), a_poly(n - 3, 2)),
        ([F(0)] + Hbar, a_poly(n - 6, 1)),
        ([F(0), F(4, 33), F(3, 22)], a_poly(n - 1, 2)),
        (umul([F(0), F(1, 36), F(1, 18)], c0), a_poly(n - 4, 1)),
        ([F(0), F(1, 110), F(1, 55)], a_poly(n - 2, 1)),
        ([F(0), F(4, 33)], a_poly(n - 2, 2)),
        ([x / 11 for x in U3], a_poly(n - 4, 1)),
        (U3, a_poly(n - 4, 2)),
        ([F(3, 4) * x for x in N5], a_poly(n - 6, 1)),
    ]
    for prefactor, base in terms:
        assert all(x >= 0 for x in prefactor)
        fadd(out, umul(prefactor, base), F(-1))
    assert out[0] == 1 and out[-1] != 0
    return out


def fraction_array(p):
    common = lcm(*(x.denominator for x in p))
    return {'denominator': str(common), 'numerators': [str(x.numerator * (common // x.denominator)) for x in p], 'fractions': [str(x) for x in p]}


def file_pin(path):
    data = path.read_bytes()
    return {'path': str(path), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


def write_json(path, obj):
    with path.open('x') as out:
        json.dump(obj, out, indent=2, sort_keys=True)
        out.write('\n')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--indices', required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--include-reserve', action='store_true')
    args = parser.parse_args()
    indices = [int(x) for x in args.indices.split(',')]
    assert indices and len(set(indices)) == len(indices) and all(3 <= m <= 18 for m in indices)
    outdir = args.output
    outdir = outdir.resolve()
    outdir.mkdir(parents=True, exist_ok=False)
    started, cpu_started = time.monotonic(), time.process_time()
    code_pin = file_pin(Path(__file__).resolve())
    files, summaries = [], []
    m3_C = None
    for m in indices:
        wall0, cpu0 = time.monotonic(), time.process_time()
        d, common = 3 * m + 3, 12 * factorial(3 * m + 3)
        W, J, Wparts, Jparts, term_counts = cap_moments(m, common)
        lower = cone_field(m, 'lower', W, J, common)
        upper = cone_field(m, 'upper', W, J, common)
        controls = local_controls(m, lower, upper, Wparts, Jparts, common)
        fields = {'schema': 'a84-independent-primary-full-fields/v1', 'm': m, 'degree': d, 'monomial_order': 'rows[k][j] is coefficient of a^(k-j)*b^j, 0<=j<=k; explicit zeros retained', 'source_comparison': 'NOT_PERFORMED', 'lower': reduced_bi(lower[0], common), 'upper': reduced_bi(upper[0], common), 'lower_report': lower[7], 'upper_report': upper[7], 'W': reduced_uni(W, common), 'J': reduced_uni(J, common), 'W_cap_parts': [reduced_uni(p, common) for p in Wparts], 'J_cap_parts': [reduced_uni(p, common) for p in Jparts], 'controls': controls}
        path = outdir / f'full-fields-m{m:02d}.json'
        write_json(path, fields)
        files.append(file_pin(path))
        if m in (3, 6):
            component_fields = {'m': m, 'degree': d, 'source_comparison': 'NOT_PERFORMED'}
            for name, field in (('lower', lower), ('upper', upper)):
                component_fields[name] = {'signed_components': {k: reduced_bi(v, common) for k, v in field[1].items()}, 'full_forward_Phi': {k: reduced_bi(v, common) for k, v in field[2].items()}}
            path = outdir / f'full-components-m{m:02d}.json'
            write_json(path, component_fields)
            files.append(file_pin(path))
        if m == 3:
            m3_C = [F(x, common) for x in ray(lower[0], 1, 0)]
        summary = {'m': m, 'degree': d, 'slots_both_cones': sum(field[7]['slots'] for field in (lower, upper)), 'exact_J_term_counts': term_counts, 'auxiliary_moment_controls': controls['moment_control_count'], 'wall_seconds': time.monotonic() - wall0, 'cpu_seconds': time.process_time() - cpu0, 'maximum_rss_platform_units': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
        summaries.append(summary)
        print(json.dumps({'completed_m': m, **summary}), flush=True)
    if args.include_reserve:
        G19 = reserve(19)
        assert len(G19) == 61 and all(x > 0 for x in G19)
        reserve_fields = {'schema': 'a84-independent-primary-entire-G19/v1', 'm': 19, 'degree': 60, 'source_comparison': 'NOT_PERFORMED', 'G19': fraction_array(G19), 'positive': sum(x > 0 for x in G19), 'zeros': sum(x == 0 for x in G19), 'negative': sum(x < 0 for x in G19)}
        path = outdir / 'full-G19.json'
        write_json(path, reserve_fields)
        files.append(file_pin(path))
        G3 = reserve(3)
        assert any(x < 0 for x in G3)
        negative_fields = {'schema': 'a84-independent-primary-auxiliary-negative/v1', 'm': 3, 'degree': 12, 'source_comparison': 'NOT_PERFORMED', 'G3': fraction_array(G3), 'negative_degrees': [k for k, x in enumerate(G3) if x < 0], 'meaning': 'Failure of the sufficient auxiliary bound only; no LR candidate.'}
        if m3_C is not None:
            compensation = [c - g for c, g in zip(m3_C, G3)]
            assert all(x >= 0 for x in compensation)
            assert all(x > 0 for x in m3_C)
            negative_fields['C3_lower_boundary_S=U'] = fraction_array(m3_C)
            negative_fields['entire_C3_minus_G3'] = fraction_array(compensation)
        path = outdir / 'full-G3-negative-control.json'
        write_json(path, negative_fields)
        files.append(file_pin(path))
    freeze = {'schema': 'a84-independent-primary-precomparison-freeze/v1', 'frozen_utc': datetime.now(timezone.utc).isoformat(), 'code': code_pin, 'written_math_source_pin': file_pin(SOURCE), 'source_reading_boundary': 'Curated A84 mathematical proof and inherited A82 geometry; no provider code or coefficient arrays are imported or executed.', 'scientific_domain': 'Formal complete lower-band polynomials reconstructed from written math; no new LR original or scalar/backend/Sage execution, no canonical adoption.', 'indices': indices, 'slot_total': sum(x['slots_both_cones'] for x in summaries), 'files': files, 'measurements': summaries, 'total_wall_seconds': time.monotonic() - started, 'total_cpu_seconds': time.process_time() - cpu_started, 'source_or_peer_comparison': 'NONE', 'controls': 'All complete field signs/shapes/degrees/constants; all complete knot vectors; strict cap/Phi shifts and births; supported A2; whole uncapped J identity; pair omissions; direct small auxiliary moments; optional G3 negative with entire complete-polynomial compensation.'}
    write_json(outdir / 'FROZEN.json', freeze)
    print(json.dumps({'frozen': str(outdir / 'FROZEN.json'), 'slot_total': freeze['slot_total'], 'wall_seconds': freeze['total_wall_seconds'], 'cpu_seconds': freeze['total_cpu_seconds']}), flush=True)


if __name__ == '__main__':
    main()
