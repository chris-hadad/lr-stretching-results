"""Separate A84 middle-band endpoints and entire derivative identity.

Uses only written formulas and this lane's precomparison-frozen arrays.
No provider or peer arrays, scalar LR calls or backend execution.
"""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse
from fractions import Fraction as F
import hashlib
import json
from math import factorial
from pathlib import Path
import time
import reconstruct_v1 as core


def derivative_U(p):
    out = core.zeros(len(p) - 2)
    for k, row in enumerate(p):
        for j in range(1, len(row)):
            out[k - 1][j - 1] += j * row[j]
    return out


def scaled_numerators(p, common):
    den = int(p['denominator'])
    assert common % den == 0
    return [int(x) * (common // den) for x in p['numerators']]


def middle(m, S, U, W, J, beta, common):
    n, d = 3 * m + 2, 3 * m + 3
    q = (3 * S[0] - U[0], 3 * S[1] - U[1])
    H = (U[0], U[1], 1)
    C = core.zeros(d)
    core.badd(C, core.bmul_linear(core.embed_univariate(W, S), *H))
    core.badd(C, core.embed_univariate(J, S), -4)
    # Full b_n(q) including its literal q=0 zero and every shifted factor.
    factors = core.bbin_factors(q, n - 1, n) + [H]
    core.badd_scaled(C, core.bproduct(factors), -2, 3 * factorial(n), common)
    return C


def derivative_formula(m, S, U, W, beta, common):
    n = 3 * m + 2
    q = (3 * S[0] - U[0], 3 * S[1] - U[1])
    out = core.zeros(n)
    core.badd(out, core.embed_univariate(W, S))
    # β_j q^(j-1) [(jU-q) + j] before the physical-ray outer t.
    for j in range(1, n + 1):
        factors = [(q[0], q[1], 0)] * (j - 1)
        factors += [(j * U[0] - q[0], j * U[1] - q[1], j)]
        p = core.bproduct(factors)
        assert beta[j] % 3 == 0
        core.badd(out, p, 2 * (beta[j] // 3))
    return out


def write_json(path, body):
    with path.open('x') as out:
        json.dump(body, out, indent=2, sort_keys=True)
        out.write('\n')


def run_m(m, freeze_root):
    n, d, common = 3 * m + 2, 3 * m + 3, 12 * factorial(3 * m + 3)
    saved_path = freeze_root / f'full-fields-m{m:02d}.json'
    saved = json.loads(saved_path.read_text())
    W = scaled_numerators(saved['W'], common)
    J = scaled_numerators(saved['J'], common)
    # Build complete b_n independently as a product, then differentiate/expand.
    raw = core.uproduct(core.bin_factors(1, n - 1, n))
    beta = [x * (common // factorial(n)) for x in raw]
    assert beta[0] == 0 and all(x > 0 for x in beta[1:])
    C = middle(m, (1, 0), (0, 1), W, J, beta, common)
    actual = derivative_U(C)
    expected = derivative_formula(m, (1, 0), (0, 1), W, beta, common)
    assert actual == expected, 'Entire free S,U derivative identity'
    at2 = core.ray(C, 1, 2)
    upper = saved['upper']
    den = int(upper['denominator'])
    frozen_at2 = [F(int(row[-1]), den) for row in upper['rows']]
    assert [F(x, common) for x in at2] == frozen_at2
    at3 = core.ray(C, 1, 3)
    affine_at3 = [0] * (d + 1)
    affine = core.umul_linear(W, 3, 1)
    for k in range(d + 1):
        affine_at3[k] = affine[k] - 4 * J[k]
    assert at3 == affine_at3, 'Full U=3S join'
    cone_derivative = derivative_formula(m, (1, 1), (2, 3), W, beta, common)
    assert all(x > 0 for row in cone_derivative for x in row)
    ray_outputs = []
    for s, u in ((1, 2), (2, 5), (1, 3)):
        q = 3 * s - u
        assert 0 <= q <= s and 2 * s <= u <= 3 * s and u >= q
        actual_physical = [0] + core.ray(actual, s, u)
        expected_physical = [0] * (d + 1)
        for k, x in enumerate(W):
            expected_physical[k + 1] += x * s ** k
        j_parts = []
        for j in range(1, n + 1):
            # q^0=1, including q=0, is essential for the j=1 boundary.
            qpower = q ** (j - 1)
            low = F(2, 3) * beta[j] * qpower * j
            high = F(2, 3) * beta[j] * qpower * (j * u - q)
            assert low.denominator == high.denominator == 1
            assert low >= 0 and high >= 0
            expected_physical[j] += int(low)
            expected_physical[j + 1] += int(high)
            j_parts.append({'j': j, 'coefficient_t_to_j': str(F(low, common)), 'coefficient_t_to_j_plus1': str(F(high, common))})
        assert actual_physical == expected_physical
        assert actual_physical[0] == 0 and all(x > 0 for x in actual_physical[1:])
        ray_outputs.append({'s': s, 'u': u, 'q': q, 'formal_physical_derivative': core.reduced_uni(actual_physical, common), 'whole_beta_decomposition': j_parts})
    return {
        'schema': 'a84-primary-middle-endpoints/v1', 'm': m, 'degree': d,
        'source_or_peer_comparison': 'NONE',
        'formula': 'C=(U+1)W-4J-(2/3)(U+1)b_n(3S-U); dC/dU=W+(2/3)[(U+1)b_nprime(3S-U)-b_n(3S-U)]',
        'boundary_source': core.file_pin(saved_path),
        'middle_full_in_S_U': core.reduced_bi(C, common),
        'entire_derivative_in_S_U': core.reduced_bi(actual, common),
        'entire_beta_decomposition_in_S_U': core.reduced_bi(expected, common),
        'middle_cone': 'S=a+b,U=2a+3b,q=a',
        'entire_derivative_middle_cone': core.reduced_bi(cone_derivative, common),
        'U=2S_entire_boundary': core.reduced_uni(at2, common),
        'U=3S_entire_boundary': core.reduced_uni(at3, common),
        'formal_physical_derivative_rays': ray_outputs,
        'all_grade_endpoint_U2_matches_frozen_lower_band': True,
        'all_grade_endpoint_U3_matches_affine_formula': True,
        'full_derivative_identity_and_nonnegative_beta_partners': True,
        'q0_j1_factor_preserved': True,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--freeze', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    saved_freeze = json.loads(args.freeze.read_text())
    saved_pin = core.file_pin(args.freeze)
    started = time.monotonic()
    files = []
    for m in (3, 6):
        out = args.output / f'middle-endpoints-m{m:02d}.json'
        write_json(out, run_m(m, args.freeze.parent))
        files.append(core.file_pin(out))
    assert core.file_pin(args.freeze) == saved_pin
    for expected in saved_freeze['files']:
        assert core.file_pin(Path(expected['path'])) == expected, 'Original v1 freeze changed'
    report = {'schema': 'a84-primary-middle-endpoints-freeze/v1', 'status': 'PASS', 'indices': [3, 6], 'code': core.file_pin(Path(__file__).resolve()), 'own_helper_code': core.file_pin(Path(core.__file__).resolve()), 'unchanged_original_freeze': saved_pin, 'files': files, 'source_or_peer_comparison': 'NONE', 'new_LR_scalar_backend_calls': 0, 'formal_ray_count': 6, 'q0_formal_ray_count': 2, 'complete_beta_partner_count': 2 * (3 * 3 + 2) * 3 + 2 * (3 * 6 + 2) * 3, 'wall_seconds': time.monotonic() - started}
    write_json(args.output / 'FROZEN.json', report)
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
