"""Coefficient-level support and integrity controls on our already frozen fields.

Reads only the independently authored secondary arrays. No provider or peer
implementation, expected numeric arrays, LR oracle, or external scalar input.
"""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import comb
from pathlib import Path
import json
import sys



def pin(p):
    b = p.read_bytes()
    return dict(bytes=len(b), sha256=sha256(b).hexdigest())


def write(p, x):
    p.write_text(json.dumps(x, sort_keys=True, indent=2)+'\n')


def parse_rows(rows, d):
    assert len(rows) == d+1
    assert all(len(row) == k+1 for k, row in enumerate(rows))
    return {(k-j, j): F(x) for k, row in enumerate(rows)
            for j, x in enumerate(row) if F(x)}


def clean(p):
    return {key: value for key, value in p.items() if value}


def add(*polys):
    out = defaultdict(F)
    for p in polys:
        for key, value in p.items():
            out[key] += value
    return clean(out)


def v_restriction(p, c):
    out = defaultdict(F)
    for (s, v), x in p.items():
        out[s] += x*c**v
    return clean(out)


def w_restriction(p, c):
    # Set S=2v-c, retaining the complete univariate v polynomial.
    out = defaultdict(F)
    for (s, v), x in p.items():
        for k in range(s+1):
            out[k+v] += x*comb(s, k)*2**k*(-c)**(s-k)
    return clean(out)


def substitute(p, sa, sb, va, vb):
    out = defaultdict(F)
    for (s, v), x in p.items():
        for i in range(s+1):
            sc = comb(s, i)*sa**(s-i)*sb**i
            if sc:
                for j in range(v+1):
                    vc = comb(v, j)*va**(v-j)*vb**j
                    if vc:
                        out[s+v-i-j, i+j] += x*sc*vc
    return clean(out)


def up_value(p, c):
    return sum(F(x)*c**i for i, x in enumerate(p))


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    SOURCE, OUT = args.input.resolve(), args.output.resolve()
    frozen = json.loads((SOURCE/'FREEZE.json').read_text())
    for name, expected in frozen['files'].items():
        assert pin(SOURCE/name) == expected, name
    OUT.mkdir(exist_ok=False)
    reports = []
    checks, slots = 0, 0
    for m in range(3, 19):
        field = json.loads((SOURCE/f'bridge-m{m:02d}.json').read_text())
        aux = json.loads((SOURCE/f'components-m{m:02d}.json').read_text())
        d = 3*m+3
        full = {name: parse_rows(z['rows'], d) for name, z in aux['full_S_v'].items()}
        parts = ['H_W', 'minus4_J', 'minus2H_over3_B',
                 'plus2mH_over3_Pcap', 'plus4_X', 'plus6_E']
        base = add(*(full[name] for name in parts))
        assert base == full['C_upper_S_v']
        assert add(base, full['H_A2_on_w_nonnegative']) == full['C_lower_S_v']
        zero_births = []
        for name in ('Pcap', 'X0', 'X1', 'E0', 'E1', 'E2', 'X', 'E'):
            for birth in (0, 1):
                assert not v_restriction(full[name], birth), (m, name, birth)
                zero_births.append([name, birth])
                checks += 1
        for birth in (0, 1):
            assert not w_restriction(full['A2_on_w_nonnegative'], birth)
            assert not w_restriction(full['H_A2_on_w_nonnegative'], birth)
            checks += 2
        lower = parse_rows(field['lower']['rows'], d)
        upper = parse_rows(field['upper']['rows'], d)
        assert substitute(full['C_lower_S_v'], 1, 2, 1, 1) == lower
        assert substitute(base, 2, 1, 1, 0) == upper
        slots += (d+1)*(d+2)
        # Continuing the on-w>=0 polynomial into w=-b must be detected.
        forbidden_continuation = substitute(full['H_A2_on_w_nonnegative'], 2, 1, 1, 0)
        assert forbidden_continuation
        assert add(upper, forbidden_continuation) != upper
        assert forbidden_continuation.get((0, 0), F(0)) == 0
        u = aux['univariate_S']
        assert up_value(u['W_one_specified_signed'], 0) == 0
        assert up_value(u['W_two_specified_signed'], 0) == 0
        assert up_value(u['W_two_specified_signed'], 1) == 0
        assert up_value(u['J1'], 0) == 0
        assert up_value(u['J2'], 0) == 0
        assert up_value(u['J2'], 1) == 0
        # The saturated-origin field uses every signed partner, not a quotient.
        assert full['H_W'].get((0, 0), F(0)) == 1
        assert all(full[name].get((0, 0), F(0)) == 0 for name in parts[1:])
        assert lower.get((0, 0)) == upper.get((0, 0)) == 1
        reports.append({'m': m, 'degree': d, 'full_v_birth_coefficient_checks': zero_births,
            'full_w0_w1_restrictions_zero': True,
            'all_signed_partners_join_back_exactly': True,
            'both_full_chamber_transforms_agree': True,
            'wrong_negative_w_continuation_detected': True,
            'strict_unweighted_and_moment_cap_births': True,
            'saturated_origin_constant_one': True})
    result = {'schema': 'a84-secondary-full-coefficient-controls/v1',
        'frozen_input': pin(SOURCE/'FREEZE.json'), 'heights': list(range(3, 19)),
        'all_23792_serialized_cone_slots_checked': slots,
        'full_birth_polynomial_restrictions': checks,
        'reports': reports, 'no_original_scalar_or_LR_oracle_calls': True,
        'source_or_peer_arrays_or_code_read': False,
        'helper_sha256': sha256(Path(__file__).read_bytes()).hexdigest()}
    p = OUT/'FULL-SUPPORT-CONTROLS.json'
    write(p, result)
    write(OUT/'FREEZE.json', {'schema': 'a84-secondary-frozen-fields/v1',
        'files': {p.name: pin(p)}, 'helper_sha256': result['helper_sha256'],
        'frozen_input': result['frozen_input'],
        'before_external_or_other_lane_comparison': True})
    print(json.dumps({'full_cone_slots': slots, 'full_birth_restrictions': checks,
                      'heights': len(reports), 'result': 'PASS'}), flush=True)


if __name__ == '__main__':
    main()
