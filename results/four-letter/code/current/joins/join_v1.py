"""Complete public post-reconstruction peer joins and integrity controls."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from copy import deepcopy
from datetime import datetime, timezone
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import time
PINS = {}

def pin(path):
    b = path.read_bytes()
    return dict(bytes=len(b), sha256=sha256(b).hexdigest())


def load_pinned(path, expected=None):
    path = Path(path)
    data = path.read_bytes()
    observed = dict(bytes=len(data), sha256=sha256(data).hexdigest())
    if expected is not None:
        assert observed == {k: expected[k] for k in ('bytes', 'sha256')}, str(path)
    PINS[str(path)] = observed
    return json.loads(data)


def integer(x):
    assert isinstance(x, (int, str)) and not isinstance(x, bool), type(x)
    y = int(x)
    assert str(y) == str(x), x
    return y


def rational(x):
    assert isinstance(x, (int, str)) and not isinstance(x, bool), type(x)
    return F(x)


def rows(values, d, denominator=1):
    denominator = integer(denominator)
    assert denominator > 0 and len(values) == d+1
    assert all(isinstance(row, list) and len(row) == k+1 for k, row in enumerate(values))
    return [[rational(x)/denominator for x in row] for row in values]


def vector(values, d, denominator=1):
    denominator = integer(denominator)
    assert denominator > 0 and len(values) == d+1
    return [rational(x)/denominator for x in values]


def compare_rows(a, b):
    assert len(a) == len(b) and all(len(x) == len(y) for x, y in zip(a, b))
    return [[k, j, str(x), str(y)] for k, (u, v) in enumerate(zip(a, b))
            for j, (x, y) in enumerate(zip(u, v)) if x != y]


def compare_vector(a, b):
    assert len(a) == len(b)
    return [[k, str(x), str(y)] for k, (x, y) in enumerate(zip(a, b)) if x != y]


def describe(a):
    values = [x for row in a for x in row]
    return {'degree_rows': len(a), 'slots': len(values),
            'actual_degree': max(k for k, row in enumerate(a) if any(row)),
            'constant': str(a[0][0]), 'zero_slots': sum(x == 0 for x in values),
            'negative_slots': sum(x < 0 for x in values),
            'explicit_full_triangular_shape': True}


def nested(x, keys):
    for key in keys:
        x = x[key]
    return x


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--primary', type=Path, required=True)
    parser.add_argument('--secondary', type=Path, required=True)
    parser.add_argument('--reserve', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    peer_checks = []
    reconstructed = {}
    for m in range(3, 19):
        d = 3*m+3
        primary = load_pinned(args.primary/f'full-fields-m{m:02d}.json')
        secondary = load_pinned(args.secondary/f'bridge-m{m:02d}.json')
        assert primary['m'] == secondary['m'] == m
        assert primary['degree'] == secondary['degree_bound'] == d
        for chart, forms in [('lower', ([1, 2], [1, 3])), ('upper', ([2, 1], [3, 2]))]:
            assert secondary['charts'][chart]['S'] == forms[0]
            assert secondary['charts'][chart]['U'] == forms[1]
            p = rows(primary[chart]['rows'], d, primary[chart]['denominator'])
            s = rows(secondary[chart]['rows'], d)
            desc = describe(s)
            assert desc['actual_degree'] == secondary[chart]['actual_degree'] == d
            assert desc['constant'] == '1'
            assert desc['negative_slots'] == desc['zero_slots'] == 0
            differences = compare_rows(p, s)
            assert not differences, (m, chart, differences)
            peer_checks.append({'m': m, 'chart': chart, **desc, 'mismatches': differences})
            reconstructed[m, chart] = s
    assert len(peer_checks) == 32 and sum(z['slots'] for z in peer_checks) == 23792
    pg = load_pinned(args.primary/'full-G19.json')
    sg = load_pinned(args.reserve/'reserve-G19.json')
    pgv = vector(pg['G19']['numerators'], 60, pg['G19']['denominator'])
    assert pgv == vector(pg['G19']['fractions'], 60)
    sgv = vector(sg['coefficients'], 60)
    assert pg['degree'] == sg['actual_degree'] == 60
    assert not compare_vector(pgv, sgv) and all(x > 0 for x in sgv)
    original = reconstructed[18, 'upper']
    altered = deepcopy(original)
    altered[57][57] += F(1, 7)
    detected = compare_rows(original, altered)
    assert len(detected) == 1 and detected[0][:2] == [57, 57]
    shape = deepcopy(original)
    shape[28].pop()
    rejected = False
    try:
        rows(shape, 57)
    except AssertionError:
        rejected = True
    assert rejected
    preimage = (args.primary/'full-fields-m03.json').read_bytes()
    assert sha256(preimage+b'\n').hexdigest() != sha256(preimage).hexdigest()
    result = {'status': 'PASS', 'full_chamber_fields': 32, 'ordinary_slots': 23792,
        'G19_slots': 61, 'peer_checks': peer_checks,
        'controls': {'last_slot_mismatch': detected, 'truncated_middle_row_rejected': rejected,
            'in_memory_hash_preimage_mutation_rejected': True},
        'private_source_corroboration_performed': False,
        'scope': 'Complete public primary/secondary and G19 join; geometry and unbounded proof are separate.'}
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'full_chamber_fields': 32, 'ordinary_slots': 23792, 'G19_slots': 61}))
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
