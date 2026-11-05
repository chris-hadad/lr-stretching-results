"""Read back only this lane's frozen outputs; no provider/peer coefficient input."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path



def read(path):
    return json.loads(path.read_text())


def pin(path):
    body = path.read_bytes()
    return {'path': str(path), 'bytes': len(body), 'sha256': hashlib.sha256(body).hexdigest()}


def expand_bi(p, degree):
    den = int(p['denominator'])
    assert den > 0 and len(p['rows']) == degree + 1
    assert [len(row) for row in p['rows']] == list(range(1, degree + 2))
    return [[Fraction(int(x), den) for x in row] for row in p['rows']]


def expand_uni(p, degree):
    den = int(p['denominator'])
    assert den > 0 and len(p['numerators']) == degree + 1
    out = [Fraction(int(x), den) for x in p['numerators']]
    if 'fractions' in p:
        assert out == [Fraction(x) for x in p['fractions']]
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--freeze', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    freeze = read(args.freeze)
    assert freeze['indices'] == list(range(3, 19)) and freeze['slot_total'] == 23792
    assert freeze['source_or_peer_comparison'] == 'NONE'
    code_path = Path(freeze['code']['path'])
    assert pin(code_path) == freeze['code']
    pins = freeze['files']
    for expected in pins:
        path = Path(expected['path'])
        assert pin(path) == expected
    checks, slots, auxiliary = [], 0, 0
    for m in range(3, 19):
        d = 3 * m + 3
        field_path = args.freeze.parent / f'full-fields-m{m:02d}.json'
        fields = read(field_path)
        assert fields['m'] == m and fields['degree'] == d
        assert fields['source_comparison'] == 'NOT_PERFORMED'
        lower, upper = (expand_bi(fields[name], d) for name in ('lower', 'upper'))
        for name, field in (('lower', lower), ('upper', upper)):
            assert field[0] == [Fraction(1)]
            assert all(x > 0 for row in field for x in row)
            count = sum(len(row) for row in field)
            assert count == (d + 1) * (d + 2) // 2
            slots += count
            assert fields[f'{name}_report']['slots'] == count
            assert fields[f'{name}_report']['positive'] == count
            assert fields[f'{name}_report']['actual_degree'] == d
        assert [row[-1] for row in lower] == [row[0] for row in upper]
        boundaries = fields['controls']['boundary_arrays']
        assert expand_uni(boundaries['S=U'], d) == [row[0] for row in lower]
        assert expand_uni(boundaries['2U=3S'], d) == [row[-1] for row in lower]
        assert expand_uni(boundaries['U=2S'], d) == [row[-1] for row in upper]
        W, J = expand_uni(fields['W'], d - 1), expand_uni(fields['J'], d)
        assert W[0] == 1 and W[-1] > 0 and J[0] == 0
        aux = fields['controls']['direct_auxiliary_moment_controls']
        assert len(aux) == fields['controls']['moment_control_count'] == 35
        assert all(int(x['moment']) == 0 for x in aux if x['v'] in (0, 1))
        auxiliary += len(aux)
        checks.append({'m': m, 'degree': d, 'slots': 2 * (d + 1) * (d + 2) // 2})
    assert slots == 23792 and auxiliary == 560
    g19 = read(args.freeze.parent / 'full-G19.json')
    G19 = expand_uni(g19['G19'], 60)
    assert len(G19) == 61 and all(x > 0 for x in G19)
    assert g19['degree'] == 60 and g19['positive'] == 61
    g3 = read(args.freeze.parent / 'full-G3-negative-control.json')
    G3 = expand_uni(g3['G3'], 12)
    C3 = expand_uni(g3['C3_lower_boundary_S=U'], 12)
    paid = expand_uni(g3['entire_C3_minus_G3'], 12)
    negatives = [k for k, x in enumerate(G3) if x < 0]
    assert negatives and negatives == g3['negative_degrees']
    assert all(x > 0 for x in C3) and all(x >= 0 for x in paid)
    assert paid == [x - y for x, y in zip(C3, G3)]
    report = {
        'schema': 'a84-primary-frozen-readback/v1',
        'status': 'PASS',
        'freeze': pin(args.freeze),
        'readback_code': pin(Path(__file__).resolve()),
        'full_fields': checks,
        'coefficient_slots': slots,
        'auxiliary_moment_controls': auxiliary,
        'hashed_outputs': len(pins),
        'G19_slots': len(G19),
        'G19_degree': 60,
        'G3_negative_degrees': negatives,
        'G3_quadratic': str(G3[2]),
        'C3_same_quadratic': str(C3[2]),
        'same_coefficient_compensation': str(paid[2]),
        'source_or_peer_comparison': 'NONE',
        'new_LR_scalar_or_backend_calls': 0,
    }
    with args.output.open('x') as out:
        json.dump(report, out, indent=2, sort_keys=True)
        out.write('\n')
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
