"""Source-only independent diagonal checker; no centered-moment implementation.

This pilot consumes authenticated EXISTING complete native traces. Its geometry
premise is the pinned prior complete baseline checker, not this arithmetic code.
No production scalar or whole-population acceptance follows from its output.
Importing the module performs no file read, control, benchmark or execution.
"""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import factorial, gcd, prod
from pathlib import Path
import json

FILE_CAP = 64 * 2**20
H = (Q(1), Q(-1, 2), Q(1, 12), Q(0), Q(-1, 720), Q(0), Q(1, 30240))


def require(ok, why):
    if not ok:
        raise ValueError(why)


def integer(x):
    require(type(x) is int, 'Integer literal required')
    return x


def rational(x):
    require(type(x) is str, 'Canonical rational string required')
    v = Q(x)
    require(str(v) == x, 'Noncanonical rational string')
    return v


def exact_json(body):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, 'Duplicate JSON key')
            result[key] = value
        return result
    def refuse(_):
        raise ValueError('Inexact JSON literal')
    return json.loads(body, object_pairs_hook=pairs, parse_float=refuse,
                      parse_constant=refuse)


def matrix(rows, height, width):
    require(type(rows) is list and len(rows) == height, 'Matrix height')
    require(all(type(row) is list and len(row) == width for row in rows), 'Matrix width')
    return [[integer(x) for x in row] for row in rows]


def determinant(rows):
    n = len(rows)
    require(all(len(row) == n for row in rows), 'Square determinant')
    if n == 0:
        return 1
    a = [list(row) for row in rows]
    previous, sign = 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value = p * a[i][j] - a[i][k] * a[k][j]
                require(value % previous == 0, 'Bareiss division not integral')
                a[i][j] = value // previous
            a[i][k] = 0
        previous = p
    return sign * a[-1][-1]


def full_index(rows):
    if not rows:
        return 1
    q, width = len(rows), len(rows[0])
    require(all(len(row) == width for row in rows) and q <= width, 'Index dimensions')
    index = 0
    for columns in combinations(range(width), q):
        index = gcd(index, determinant([[row[c] for c in columns] for row in rows]))
    return index


def convolve(a, b, degree):
    return [sum((a[i] * b[k - i] for i in range(k + 1)
                 if i < len(a) and k - i < len(b)), Q(0))
            for k in range(degree + 1)]


def raw_coefficient(pairings, phases, degree):
    """[t^degree] t^q S, by explicit Bernoulli polynomial convolution.

    Phases may be arbitrary rational values, including translated point phases.
    That arithmetic support does not assert a translated-apex BV recurrence.
    """
    require(type(degree) is int and 0 <= degree <= 6, 'Degree outside 0..6')
    require(all(type(a) is Q and a != 0 for a in pairings), 'Nonzero rational pairings')
    require(all(type(b) is Q for b in phases), 'Rational point phases')
    numerator = [sum((b**k for b in phases), Q(0)) / factorial(k)
                 for k in range(degree + 1)]
    polynomial = numerator
    for a in pairings:
        factor = [H[k] * a**k for k in range(degree + 1)]
        polynomial = convolve(polynomial, factor, degree)
    return Q((-1)**len(pairings), 1) * polynomial[degree] / prod(pairings, start=Q(1))


def diagonal_recurrence(d, raw, edges):
    """All masks and all strict-superset edges are mandatory, including zeros."""
    require(type(d) is int and 0 <= d <= 6, 'Dimension outside 0..6')
    full = (1 << d) - 1
    require(set(raw) == set(range(full)), 'Missing or extra raw face mask')
    require(set(edges) == set(range(full)), 'Missing or extra transition parent')
    values = {full: Q(1) if d == 0 else Q(0)}
    for mask in sorted(raw, key=lambda m: (-m.bit_count(), m)):
        expected = {g for g in range(full + 1) if g != mask and (g & mask) == mask}
        require(set(edges[mask]) == expected, 'Missing, repeated or extra child mask')
        require(type(raw[mask]) is Q and all(type(x) is Q for x in edges[mask].values()),
                'Exact scalar recurrence values')
        values[mask] = raw[mask] - sum((edges[mask][g] * values[g] for g in expected), Q(0))
    return values


def ids(value, d):
    require(type(value) is list and all(type(x) is int for x in value), 'Integer face IDs')
    require(value == sorted(set(value)) and all(0 <= x < d for x in value), 'Ordered distinct face IDs')
    return value


def face_mask(value):
    return sum(1 << i for i in value)


def check_laurent(trace, *, max_points=1000000):
    """Check the diagonal only. Prior full baseline verification is external."""
    d = len(trace['tangent_rays'])
    require(1 <= d <= 6, 'Historical positive-dimensional trace required')
    full = (1 << d) - 1
    rays = matrix(trace['tangent_rays'], d, d)
    require(determinant(rays) != 0 and all(gcd(*row) == 1 for row in rays), 'Independent primitive root rays')
    require(trace['full_face'] == {'face': list(range(d)), 'quotient_dimension': 0,
                                 'fundamental_points': [[]], 'S_series': {'0': '1'},
                                 'mu_series': {'0': '1'}}, 'Exact full-face terminal')
    require(type(trace['faces']) is list and len(trace['faces']) == full, 'Complete proper-face count')
    raw, edges, old_diagonal = {}, {}, {}
    point_count = event_count = 0
    summaries = []
    for face in trace['faces']:
        selected = ids(face['face'], d)
        mask = face_mask(selected)
        require(mask < full and mask not in raw, 'Duplicate or full proper face')
        rest = [i for i in range(d) if i not in selected]
        q = len(rest)
        basis = matrix(face['quotient_basis'], d, q)
        projected = matrix(face['projected_rays'], q, q)
        require(full_index([list(column) for column in zip(*basis)]) == 1, 'Unsaturated quotient columns')
        for i in selected:
            require(all(sum(rays[i][k] * basis[k][j] for k in range(d)) == 0
                        for j in range(q)), 'Quotient kernel annihilation')
        divisors = []
        for position, original in enumerate(rest):
            v = [sum(rays[original][k] * basis[k][j] for k in range(d)) for j in range(q)]
            divisor = gcd(*v)
            require(divisor > 0, 'Zero projected primitive divisor')
            divisors.append(divisor)
            require([x // divisor for x in v] == projected[position], 'Projected primitive ray mismatch')
        require(face['projected_primitive_divisors'] == divisors, 'Recorded primitive divisors changed')
        require(len(face['covector']) == q, 'Full projected covector width')
        covector = [rational(x) for x in face['covector']]
        pairings = [sum((Q(x) * y for x, y in zip(row, covector)), Q(0)) for row in projected]
        require(all(pairings), 'Nongeneric projected pairing')
        require([rational(x) for x in face['ray_pairings']] == pairings, 'Recorded ray pairing mismatch')
        population = abs(determinant(projected))
        require(0 < population <= max_points - point_count, 'Positive bounded total point population')
        points = matrix(face['fundamental_points'], population, q)
        require(len({tuple(p) for p in points}) == population, 'Repeated point')
        # Complete half-open membership and metric/covector derivation are
        # inherited ONLY from the authenticated prior complete baseline check.
        phases = [sum((Q(x) * y for x, y in zip(point, covector)), Q(0)) for point in points]
        raw[mask] = raw_coefficient(pairings, phases, d)
        exponent = str(d - q)
        require(raw[mask] == rational(face['S_series'][exponent]), 'Independent raw diagonal mismatch')
        old_diagonal[mask] = rational(face['mu_series'][exponent])
        require(integer(face['numerator_degree']) == d and
                integer(face['denominator_exponential_through']) == d + 1, 'Fixed original jet order')
        recorded = face['face_subtractions']
        wanted = [(local, sorted(selected + [rest[j] for j in local]))
                  for size in range(1, q + 1) for local in combinations(range(q), size)]
        require(len(recorded) == len(wanted), 'Complete face-transition count')
        edges[mask] = {}
        for event, (local, global_ids) in zip(recorded, wanted):
            require(set(event) == {'local_face', 'global_face', 'index', 'integral_prefactor'}, 'Transition fields')
            require(ids(event['local_face'], q) == list(local) and
                    ids(event['global_face'], d) == global_ids, 'Complete local/global transition identity')
            # Independent direct maximal-minor index, not a recorded index and
            # not the new generator's quotient-index arithmetic.
            index = full_index([projected[j] for j in local])
            require(index > 0 and integer(event['index']) == index, 'Direct primitive face index mismatch')
            coefficient = Q((-1)**len(local) * index, 1) / prod((pairings[j] for j in local), start=Q(1))
            require(rational(event['integral_prefactor']) == coefficient, 'Independent signed transition prefactor mismatch')
            child = face_mask(global_ids)
            require(child not in edges[mask], 'Duplicate child edge')
            edges[mask][child] = coefficient
        point_count += population
        event_count += len(recorded)
        summaries.append({'mask': mask, 'quotient_dimension': q, 'points': population,
                          'raw_diagonal': str(raw[mask]), 'baseline_diagonal': str(old_diagonal[mask])})
    values = diagonal_recurrence(d, raw, edges)
    require(all(values[m] == old_diagonal[m] for m in raw), 'Independent child diagonal recurrence mismatch')
    require(event_count == 3**d - 2**d, 'Complete transition census')
    require(values[0] == rational(trace['alpha']), 'Root scalar mismatch')
    return {'dimension': d, 'alpha': str(values[0]), 'positive_quotient_faces': full,
            'proper_face_subtractions': event_count, 'fundamental_points': point_count,
            'selected_coefficient_index': d, 'face_diagonals': sorted(summaries, key=lambda row: row['mask']),
            'all_child_diagonals_equal': True, 'numerical_poles_checked': False,
            'geometry_premise': 'Authenticated prior complete baseline trace verification required.'}


def pinned_bytes(pin):
    require(set(pin) == {'path', 'bytes', 'sha256'}, 'Exact FilePin fields')
    path = Path(pin['path'])
    size = integer(pin['bytes'])
    require(path.is_absolute() and 0 <= size < FILE_CAP, 'Bounded absolute FilePin')
    require(path.stat().st_size == size, 'Changed pinned file size')
    body = path.read_bytes()
    require(len(body) == size and sha256(body).hexdigest() == pin['sha256'], 'Changed pinned bytes')
    return body


def check_authenticated_trace(checker_pin, local_ordinal, expected_id, *, max_points=1000000):
    """Read one exact selected row from a root-pinned complete baseline report.

    The caller must freeze the allowed checker pins, IDs, ordinals, count and
    resource/stop limits. A freely supplied new report is not acceptance.
    """
    require(type(local_ordinal) is int and local_ordinal >= 0 and type(expected_id) is str, 'Literal selection')
    checked = exact_json(pinned_bytes(checker_pin))
    require(checked['status'] == 'COMPLETE_EXACT_NATIVE_SHARDED_ROSTER_CHECK' and
            checked['complete_generation_roster_checked'] is True, 'Complete historical baseline check required')
    generated = exact_json(pinned_bytes(checked['input']))
    require(generated['status'] == 'COMPLETE_NATIVE_SHARDED_TRACE_GENERATION' and
            generated['all_declared_cones_generated'] is True, 'Complete historical generation')
    count = integer(generated['declared_cones'])
    require(generated['completed_cones'] == checked['checked_cones'] == count and
            len(generated['results']) == len(checked['results']) == count and local_ordinal < count,
            'Bound complete baseline roster')
    storage = generated['trace_storage']
    require(storage == checked['checked_trace_storage'] and storage['complete'] is True and
            storage['cone_count'] == count, 'Baseline physical-storage equality')
    grow, crow = generated['results'][local_ordinal], checked['results'][local_ordinal]
    require(grow['ordinal'] == crow['ordinal'] == local_ordinal and
            grow['id'] == crow['id'] == expected_id and crow['status'] == 'EXACT_TRACE_VERIFIED',
            'Selected baseline literal identity and verdict')
    span = grow['trace']
    require(span == crow['trace'] and span['schema'] == 'a91-native-jsonl-trace-span/v1', 'Same verified physical span')
    shard_number = integer(span['shard_ordinal'])
    require(0 <= shard_number < len(storage['shards']), 'Selected shard index')
    shard = storage['shards'][shard_number]
    require(shard['ordinal'] == shard_number and shard['sealed'] is True and
            shard['trailing_unindexed_bytes'] == 0, 'Sealed selected physical shard')
    body = pinned_bytes({key: shard[key] for key in ('path', 'bytes', 'sha256')})
    offset, length, line_number = (integer(span[k]) for k in ('offset', 'length', 'line'))
    require(0 <= offset < len(body) and 0 < length <= len(body) - offset and
            (offset == 0 or body[offset - 1:offset] == b'\n'), 'Exact selected line boundary')
    line = body[offset:offset + length]
    require(line.endswith(b'\n') and b'\n' not in line[:-1] and b'\r' not in line and
            body[:offset].count(b'\n') == line_number and
            shard['first_cone_ordinal'] + line_number == local_ordinal and
            sha256(line).hexdigest() == span['sha256'], 'Selected physical line/ordinal/hash')
    record = exact_json(line)
    require(record['trace_schema'] == 'a91-full-ambient7-hnf-laurent-trace/v1' and
            record['ambient_dimension'] == 7 and record['kind'] == 'signed_ambient', 'Historical literal homogeneous trace')
    require(record['canonical_normals'] == record['representative_normals'], 'Literal normal binding')
    result = check_laurent(record['full_laurent']['laurent'], max_points=max_points)
    d = result['dimension']
    populations = {'positive_quotient_faces': 2**d - 1, 'cancelled_poles': d * 2**(d - 1),
                   'proper_face_subtractions': 3**d - 2**d, 'numerator_jet_degree': d,
                   'denominator_exponential_through': d + 1}
    detail = crow['checker']
    require(record['complete_populations'] == grow['complete_populations'] ==
            detail['complete_populations'] == populations, 'Baseline complete population binding')
    require(result['alpha'] == record['alpha'] == grow['alpha'] == detail['alpha'] and
            result['fundamental_points'] == grow['fundamental_points'] == detail['fundamental_points'],
            'All selected scalar/point counts equal baseline')
    require(d == len(record['representative_normals']) == grow['q'] == detail['q'] and
            record['normal_index'] == grow['normal_index'] == detail['index'] and
            result['positive_quotient_faces'] == grow['proper_faces'] == detail['proper_faces'] and
            result['proper_face_subtractions'] == grow['subtractions'] == detail['subtractions'],
            'Selected dimension/index/event binding')
    result.update(id=expected_id, local_ordinal=local_ordinal, checker_pin=checker_pin,
                  generation_pin=checked['input'], trace_span=span,
                  status='PILOT_EXACT_DIAGONAL_MATCHES_AUTHENTICATED_COMPLETE_BASELINE',
                  scientific_adoption=False)
    return result


def unit_controls():
    """Explicit opt-in synthetic arithmetic controls; never run on import."""
    # Orthogonal products give independent analytic values for EVERY child jet.
    checked_children = 0
    for d in range(7):
        full = (1 << d) - 1
        a = [Q((-1)**j * (j + 1), j + 2) for j in range(d)]
        raw, edges = {}, {}
        for mask in range(full):
            rest = [j for j in range(d) if not mask & (1 << j)]
            raw[mask] = raw_coefficient([a[j] for j in rest], [Q(0)], d)
            edges[mask] = {}
            for size in range(1, len(rest) + 1):
                for selected in combinations(rest, size):
                    child = mask | sum(1 << j for j in selected)
                    edges[mask][child] = Q((-1)**size) / prod((a[j] for j in selected), start=Q(1))
        values = diagonal_recurrence(d, raw, edges)
        require(values[0] == Q(1, 2**d), 'Orthogonal root scalar control')
        for mask in range(full):
            rest = [j for j in range(d) if not mask & (1 << j)]
            order = d - len(rest)
            polynomial = [Q(1)]
            for j in rest:
                v = a[j]
                germ = [Q(1, 2), -v / 12, Q(0), v**3 / 720, Q(0), -v**5 / 30240, Q(0)]
                polynomial = convolve(polynomial, germ, order)
            require(values[mask] == polynomial[order], 'High child-jet product control')
            checked_children += 1
    # This reference uses formal reciprocals, not Bernoulli coefficients or the
    # new generator's centered formula; nonzero numerator translations remain.
    shifted_cases = 0
    for d in range(7):
        for pairings in ([], [Q(2, 3)], [Q(-3, 2), Q(5, 7)], [Q(-1), Q(2), Q(4, 3)]):
            phases = [Q(-5, 3), Q(0), Q(7, 2)]
            polynomial = [sum((b**k for b in phases), Q(0)) / factorial(k) for k in range(d + 1)]
            for a in pairings:
                denominator = [-a**(k + 1) / factorial(k + 1) for k in range(d + 1)]
                reciprocal = [1 / denominator[0]]
                for k in range(1, d + 1):
                    reciprocal.append(-sum((denominator[i] * reciprocal[k - i]
                                            for i in range(1, k + 1)), Q(0)) / denominator[0])
                polynomial = convolve(polynomial, reciprocal, d)
            require(raw_coefficient(pairings, phases, d) == polynomial[d], 'Signed translated-phase convolution control')
            shifted_cases += 1
    for a in (Q(1), Q(-1)):
        require(raw_coefficient([a], [Q(0)], 6) == -a**5 / 30240, 'Required fifth-order half-line child')
    refused = False
    try:
        raw_coefficient([Q(0)], [Q(0)], 6)
    except ValueError:
        refused = True
    require(refused, 'Zero pairing was not refused')
    require(full_index([[1, 0], [1, 2]]) == 2 and full_index([[1]]) == 1 and
            full_index([[1, 0], [2, 0]]) == 0, 'Nontrivial and zero-index controls')
    return {'status': 'SYNTHETIC_ARITHMETIC_CONTROLS_PASS', 'dimensions': list(range(7)),
            'orthogonal_child_values': checked_children, 'signed_shifted_phase_cases': shifted_cases,
            'zero_pairing_refused': True, 'scientific_population_credit': False}
