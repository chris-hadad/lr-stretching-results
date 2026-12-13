#!/usr/bin/env python3
"""Count the rank-six support roster from the paper's definitions and compare.

Compiles roster_count.c with the system C compiler and runs it in a fresh
output directory. Part one builds the hive model from Section 2 of the paper,
reading no file, and counts the independent q-subsets of the 42 interior normal
directions and their orbits for q = 1..9. Part two reads one small file, the
repository's closure certificate, and counts the retained nine-normal orbits
with the closure bounded above by its feasible heights and below by its
positive identities. Every computed number is compared with the number the
public package rests on (EXPECTED below); any difference refuses. The source
and the certificate are checked against their pins in INPUTS.json before
anything runs, and only the verified bytes are compiled.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import resource
import signal
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACKAGE = HERE.parent
sys.path.insert(0, str(PACKAGE))
from runtime import run_owned  # noqa: E402

SOURCE_NAME = 'roster_count/roster_count.c'
CERTIFICATE_NAME = 'closure/CLOSURE-CERTIFICATE.json'
MANIFEST_NAME = 'roster_count/INPUTS.json'
# The pinned inputs, by path below tooling/whole_rank_six: the counting program's
# source and the closure certificate (whose SHA-256 VERIFICATION.json records as
# geometry.closure_certificate_sha256). Both are checked before anything runs.
INPUTS = HERE / 'INPUTS.json'
STATUS = 'PASS_COMPLETE_ROSTER_COUNT'

# Sources. "paper" is papers/rank-six/rank-six.tex with geometry-strengthening.tex,
# cited by section title and LaTeX label, which the amended edition keeps;
# "the table" is the table of finite sign domains in Section "Finite certificates
# and assembly" (sec:finite). VERIFICATION.json is tooling/whole_rank_six/VERIFICATION.json;
# COEFFICIENTS is results/rank-six-coefficients/VERIFICATION.json, the c4/c5 receipt.
# Each entry: the number the public package rests on, and where it is printed or required.
MODEL = 'paper, Section "Original hive, lattice, and local constants" (sec:model)'
PRUNING = 'paper, Section "Realizability pruning" (sec:pruning)'
LINEAR = 'paper, Section "Finite certificates and assembly", subsection "The linear certificate"'
HIGHER = 'paper, Section "Finite certificates and assembly", subsection "The higher certificates and a small strengthening"'
CALCULUS = 'paper, Theorem "Positive closure calculus" (thm:closure-calculus) and its proof'
FIRST_HERE = ('VERIFICATION.json roster_count.orbit_rows.{q}, first recorded by this check; '
              'test_roster_count.py confirms it by an independent Python enumeration')
EXPECTED = {
    # Part one: the hive model.
    'geometry.points': (28, MODEL + ': T_6 = {(i,j) : i+j <= 6}'),
    'geometry.rows': (45, MODEL + ': "All 45 inequalities are kept"; VERIFICATION.json geometry.physical_rows'),
    'geometry.interior_coordinates': (10, MODEL + ': the ten free coordinates'),
    'geometry.row_form_rank': (25, PRUNING + ': 28 heights, affine lineality three; VERIFICATION.json geometry.gauged_dimension'),
    'geometry.directions': (42, MODEL + ': "42 distinct oriented primitive normal directions"; VERIFICATION.json geometry.distinct_interior_normals'),
    'geometry.shared_directions': (3, MODEL + ': "Three directions have two physical row preimages"'),
    'geometry.max_rows_per_direction': (2, MODEL + ': two physical row preimages at most'),
    'geometry.group_order': (6, PRUNING + ': the six barycentric coordinate permutations; VERIFICATION.json geometry.integral_isometries'),
    'geometry.rows_match_paper_formulas': (True, 'paper, proof of Theorem "Legal realization" (thm:realization): the A, B, C rhombi'),
    'geometry.interior_order_matches_paper': (True, MODEL + ': (1,1),(1,2),(1,3),(1,4),(2,1),(2,2),(2,3),(3,1),(3,2),(4,1)'),
    'geometry.directions_primitive': (True, MODEL + ': primitive normal directions'),
    'geometry.group_closed': (True, PRUNING + ': a six-element group'),
    'geometry.group_distinct': (True, PRUNING + ': a six-element group'),
    'geometry.group_isometric': (True, PRUNING + ': the permutations preserve the lattice and its metric'),
    'geometry.group_acts_on_rows': (True, PRUNING + ': the permutations preserve physical rows'),
    # Part one: literal independent q-subsets of the 42 directions.
    'literal.q1': (42, HIGHER + ' and the table (c9); VERIFICATION.json c7_c8_c9.independent_literal_supports.c9'),
    'literal.q2': (849, HIGHER + ' and the table (c8); VERIFICATION.json c7_c8_c9.independent_literal_supports.c8'),
    'literal.q3': (10994, HIGHER + ' and the table (c7); VERIFICATION.json c7_c8_c9.independent_literal_supports.c7'),
    'literal.q4': (102297, 'the table (c6); VERIFICATION.json c6.independent_literal_supports; c6/verify.py:80; COEFFICIENTS topology.q5.independent_four_supports'),
    'literal.q5': (725697, 'COEFFICIENTS topology.q5.independent'),
    'literal.q6': (4050197, 'COEFFICIENTS topology.q6.independent'),
    'literal.q7': (17989332, 'lower/c3-core-field/field.json original_subsets_by_supplied_stabilizers'),
    'literal.q8': (62868270, 'c1.py:91 original_q8; VERIFICATION.json c1.q8_original_supports'),
    'literal.q9': (163364983, 'c1.py:91 original_q9; VERIFICATION.json c1.q9_original_supports'),
    # Part one: dependent q-subsets, C(42,q) minus the literal count.
    'dependent.q1': (0, HIGHER + '; VERIFICATION.json c7_c8_c9.dependent_complements.q1'),
    'dependent.q2': (12, HIGHER + '; VERIFICATION.json c7_c8_c9.dependent_complements.q2'),
    'dependent.q3': (486, HIGHER + '; VERIFICATION.json c7_c8_c9.dependent_complements.q3'),
    'dependent.q4': (9633, 'VERIFICATION.json c6.dependent_complement; c6/verify.py:80'),
    'dependent.q5': (124971, 'COEFFICIENTS topology.q5.dependent'),
    'dependent.q6': (1195589, 'COEFFICIENTS topology.q6.dependent'),
    # Part one: orbits under the six-element group.
    'orbits.q1': (9, FIRST_HERE.format(q='q1')),
    'orbits.q2': (153, FIRST_HERE.format(q='q2')),
    'orbits.q3': (1873, FIRST_HERE.format(q='q3')),
    'orbits.q4': (17165, 'COEFFICIENTS topology.q5.four_support_orbits and topology.matrix5.saturated_kernels_checked'),
    'orbits.q5': (121241, 'the table (c5); VERIFICATION.json c4_c5.orbit_domains.c5'),
    'orbits.q6': (675721, 'the table (c4); VERIFICATION.json c4_c5.orbit_domains.c4'),
    'orbits.q7': (2999563, 'the seven-normal roster: the table (c3); VERIFICATION.json c1.q7_orbit_rows; lower/replay.py:360-363'),
    'orbits.q8': (10480218, 'the table (c2); VERIFICATION.json c1.q8_orbit_rows'),
    'orbits.q9': (27230728, LINEAR + '; c1.py:87-88; VERIFICATION.json c1.orbit_domain_rows'),
    # Part two: the closure certificate and the retained total.
    'closure.heights': (166, CALCULUS + ': 166 feasible integral heights; VERIFICATION.json geometry.complete_rays'),
    'closure.slacks_checked': (7470, 'VERIFICATION.json geometry.feasible_height_slacks'),
    'closure.identities': (103, CALCULUS + '; VERIFICATION.json geometry.positive_identities'),
    'closure.identities_2_2': (30, CALCULUS + '; VERIFICATION.json geometry.short_identity_populations'),
    'closure.identities_3_3': (72, CALCULUS + '; VERIFICATION.json geometry.short_identity_populations'),
    'closure.identities_other': (1, CALCULUS + ': the displayed six-row identity'),
    'closure.identity_coordinate_checks': (2884, 'VERIFICATION.json geometry.identity_coordinate_checks'),
    'closure.horn_clauses': (564, CALCULUS + ': 564 single-conclusion Horn clauses; VERIFICATION.json geometry.Horn_clauses'),
    'closure.representatives': (27230728, LINEAR + '; VERIFICATION.json c1.orbit_domain_rows'),
    'closure.branches': (46327714, LINEAR + '; c1.py:87 branches_checked; VERIFICATION.json c1.physical_branches'),
    'closure.retained_upper': (13325662, 'the table (c1) and ' + LINEAR + '; c1.py:87,89; VERIFICATION.json c1.retained_orbit_rows'),
    'closure.retained_lower': (13325662, 'the table (c1) and ' + LINEAR + '; c1.py:87,89; VERIFICATION.json c1.retained_orbit_rows'),
    'closure.retained_originals_upper': (79940357, LINEAR + '; VERIFICATION.json c1.retained_original_supports'),
    'closure.retained_originals_lower': (79940357, LINEAR + '; VERIFICATION.json c1.retained_original_supports'),
    'closure.branch_disagreements': (0, CALCULUS + ': the two bounds must give the same retention decision'),
    'closure.orbit_disagreements': (0, CALCULUS + ': the two bounds must give the same retention decision'),
}
PART_TWO = 'closure.'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def computed_numbers(record):
    """Flatten the counting program's report into the keys of EXPECTED.

    Args:
        record: The JSON object roster_count printed.

    Returns:
        A dictionary from EXPECTED's keys to computed values, None where the
        program computed nothing, and the internal identities under 'internal.*'.
    """
    values = {}
    for key, value in record['geometry'].items():
        values['geometry.' + key] = value
    counts = record['counts']
    literal, orbits = counts['literal'], counts['orbits']
    for q in range(1, 10):
        values[f'literal.q{q}'] = literal[q - 1]
        values[f'dependent.q{q}'] = math.comb(42, q) - literal[q - 1]
        values[f'orbits.q{q}'] = None if orbits is None else orbits[q - 1]
    if orbits is not None:
        # Orbit-stabilizer and Burnside: each orbit has 6/|Stab| members, and
        # the stabilizer orders over all subsets sum to 6 times the orbit count.
        values['internal.orbit_sizes_sum_to_literal'] = counts['orbit_size_sums'] == literal
        values['internal.burnside'] = counts['stabilizer_sums'] == [6 * x for x in orbits]
    closure = record['closure']
    for key in EXPECTED:
        if key.startswith(PART_TWO):
            values[key] = None if closure is None else closure.get(key[len(PART_TWO):])
    values['closure.first_disagreement'] = None if closure is None else closure.get('first_disagreement')
    return values


def compare(values, expected=None, part_two=True):
    """Compare computed numbers with the recorded ones.

    Args:
        values: The output of computed_numbers.
        expected: The table to compare with; EXPECTED when omitted.
        part_two: Whether to compare the closure part (false for the geometry control).

    Returns:
        A list of rows, one per expected number, each with the computed value,
        the expected value, its public source and whether they agree.
    """
    expected = EXPECTED if expected is None else expected
    rows = []
    for key, (value, source) in expected.items():
        if not part_two and key.startswith(PART_TWO):
            continue
        got = values.get(key)
        rows.append({'name': key, 'computed': got, 'expected': value, 'source': source,
                     'agrees': got == value and type(got) is type(value)})
    for key in ('internal.orbit_sizes_sum_to_literal', 'internal.burnside'):
        rows.append({'name': key, 'computed': values.get(key), 'expected': True,
                     'source': 'orbit-stabilizer theorem and Burnside lemma, for every q',
                     'agrees': values.get(key) is True})
    return rows


def mismatch_message(rows):
    """Name every disagreement, the first disagreement of the two bounds included."""
    bad = [r for r in rows if not r['agrees']]
    return '; '.join(f"{r['name']} computed {r['computed']} but the package records {r['expected']} ({r['source']})"
                     for r in bad)


def verified_inputs(names, manifest=None):
    """Read the pinned inputs, refusing a manifest or an input the package's record does not bind.

    The manifest is bound to VERIFICATION.json, which every wrapper of this
    package treats as its record: the manifest's own SHA-256 and its source pin
    must equal roster_count.source_sha256, and its certificate pin must equal
    both roster_count.retained_total.closure_certificate_sha256 and
    geometry.closure_certificate_sha256. Then each named input is read once and
    must match its pin.

    Args:
        names: The inputs to read, by path below tooling/whole_rank_six.
        manifest: The pin file; INPUTS.json beside this wrapper when omitted.

    Returns:
        The verified bytes of each named input, and the manifest's SHA-256.

    Raises:
        ValueError: The manifest is incomplete or disagrees with the record, or
            an input is missing, not a regular file, or changed.
    """
    manifest_bytes = (INPUTS if manifest is None else manifest).read_bytes()
    manifest_sha256 = hashlib.sha256(manifest_bytes).hexdigest()
    pins = json.loads(manifest_bytes)
    need(type(pins) is dict and pins.get('schema') == 'rank-six-roster-count-inputs-v1'
         and set(pins.get('files', {})) == {SOURCE_NAME, CERTIFICATE_NAME}, 'complete roster-count input declaration')
    record = json.loads((PACKAGE / 'VERIFICATION.json').read_text(encoding='utf-8'))
    entry = record.get('roster_count', {})
    recorded = entry.get('source_sha256', {})
    need(manifest_sha256 == recorded.get(MANIFEST_NAME),
         MANIFEST_NAME + ' is not the manifest VERIFICATION.json records (roster_count.source_sha256)')
    need(pins['files'][SOURCE_NAME]['sha256'] == recorded.get(SOURCE_NAME),
         'the source pin disagrees with VERIFICATION.json roster_count.source_sha256')
    certificate_pin = pins['files'][CERTIFICATE_NAME]['sha256']
    need(certificate_pin == record.get('geometry', {}).get('closure_certificate_sha256')
         == entry.get('retained_total', {}).get('closure_certificate_sha256'),
         'the certificate pin disagrees with VERIFICATION.json geometry.closure_certificate_sha256')
    data = {}
    for name in names:
        pin = pins['files'][name]
        path = PACKAGE / name
        need(path.is_file() and not path.is_symlink(), 'missing or nonregular input: ' + name)
        raw = path.read_bytes()
        need(len(raw) == pin['bytes'] and hashlib.sha256(raw).hexdigest() == pin['sha256'], 'changed input: ' + name)
        data[name] = raw
    return data, manifest_sha256


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True, help='fresh output directory with an existing parent')
    parser.add_argument('--cc', default='cc', help='C compiler (default: cc)')
    parser.add_argument('--control', choices=['none', 'perturb-row'], default='none',
                        help='perturb-row: alter one rhombus row and compare part one only; the check must refuse')
    args = parser.parse_args()
    need(not sys.flags.optimize, 'Python assertions must be enabled; omit -O and PYTHONOPTIMIZE')
    out = args.out.resolve()
    need(not out.exists() and out.parent.is_dir(), 'output must be a fresh directory with an existing parent')
    need(out != HERE and HERE not in out.parents and out != PACKAGE and PACKAGE not in out.parents,
         'keep generated output outside the source tree')
    control = args.control != 'none'
    wrapper_sha256 = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    # The geometry control never reads the certificate, so it requires only the source.
    inputs, manifest_sha256 = verified_inputs([SOURCE_NAME] if control else [SOURCE_NAME, CERTIFICATE_NAME])
    out.mkdir()
    started = time.monotonic()
    records = []

    def stop(sig, frame):
        raise InterruptedError('received signal ' + str(sig))

    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, stop)

    def run(label, command, seconds):
        with (out / (label + '.stdout')).open('wb') as stdout, (out / (label + '.stderr')).open('wb') as stderr:
            record = run_owned(command, stdout=stdout, stderr=stderr, timeout=seconds,
                               env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'PYTHONOPTIMIZE': ''})
        record['label'] = label
        records.append(record)
        need(record['exit'] == 0, 'component refused: ' + label + '; see ' + str(out / (label + '.stderr')))

    status, reason, rows, values = 'FAILED', None, None, None
    try:
        # The compiler sees only the verified bytes, written to a new read-only
        # file in a private (mode 0700) directory and checked again after compiling.
        snapshot = Path(tempfile.mkdtemp(prefix='verified-source-', dir=out)) / 'roster_count.c'
        with os.fdopen(os.open(snapshot, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o400), 'wb') as handle:
            handle.write(inputs[SOURCE_NAME])
        command = [str(out / 'roster_count')]
        if control:
            command += ['--perturb-row', '0']
        else:
            _write_closure_input(json.loads(inputs[CERTIFICATE_NAME]), out / 'closure-input.txt')
            command += ['--closure', str(out / 'closure-input.txt')]
        run('compile', [args.cc, '-std=c99', '-O2', str(snapshot), '-o', str(out / 'roster_count')], 300)
        need(hashlib.sha256(snapshot.read_bytes()).hexdigest() == hashlib.sha256(inputs[SOURCE_NAME]).hexdigest(),
             'the verified source copy changed during compilation')
        run('count', command, 3600)
        record = json.loads((out / 'count.stdout').read_text(encoding='utf-8'))
        need(type(record) is dict and record.get('schema') == 'rank-six-roster-count-v1', 'unexpected counting report')
        values = computed_numbers(record)
        rows = compare(values, part_two=not control)
        message = mismatch_message(rows)
        if control:
            if not message:
                status = 'FAILED_CONTROL_UNDETECTED'
                raise ValueError('control undetected: the perturbed geometry agreed with every part-one number')
            raise ValueError('mismatch (perturbed-geometry control, refused as it must be): ' + message)
        if values.get('closure.first_disagreement'):
            message += '; first disagreement of the two closure bounds: ' + json.dumps(values['closure.first_disagreement'])
        need(not message, 'mismatch: ' + message)
        status = STATUS
    except BaseException as error:
        reason = repr(error)
        raise
    finally:
        usage = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss

        def part_status(two):
            if two and control:
                return 'NOT_RUN'
            if rows is None:
                return None
            agree = all(r['agrees'] for r in rows if r['name'].startswith(PART_TWO) == two)
            return 'AGREES' if agree else 'DISAGREES'

        result = {
            'schema': 'rank-six-roster-count-result-v1', 'status': status, 'reason': reason, 'control': args.control,
            'part_one_status': part_status(False), 'part_two_status': part_status(True),
            'scope': 'The rank-six hive model built from the paper\'s definitions with no stored data; exact counts of '
                     'the independent q-subsets of its 42 interior normal directions and of their orbits under the '
                     'six-element group, q = 1..9 (part one); and the retained nine-normal orbit total from the '
                     'closure certificate, bounded above by its feasible heights and below by its identities (part two). '
                     'It does not read or validate the roster files of the numerical data release.',
            'part_one_counts_from_definitions': None if rows is None else [r for r in rows if not r['name'].startswith(PART_TWO)],
            'part_two_retained_total_from_closure_certificate': None if rows is None or control else
                [r for r in rows if r['name'].startswith(PART_TWO)],
            'computed_without_public_record': None if values is None else
                {k: values[k] for k in sorted(values) if k.startswith(('literal.', 'orbits.', 'dependent.')) and k not in EXPECTED},
            'whole_rank_six_verified': False,
            'verified_inputs': {name: {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
                                for name, raw in inputs.items()},
            'input_manifest': {'path': MANIFEST_NAME, 'sha256': manifest_sha256},
            'compiled_source': 'verified-source-*/roster_count.c in this directory, a read-only copy of the verified bytes of ' + SOURCE_NAME,
            'wrapper_sha256': wrapper_sha256,
            'seconds': time.monotonic() - started,
            'largest_child_max_rss': usage, 'largest_child_max_rss_unit': 'bytes' if sys.platform == 'darwin' else 'kilobytes',
            'all_completed_command_groups_exited': all(r['owned_process_group_exited'] for r in records),
            'commands': records,
        }
        (out / 'RESULT.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(status)


def _write_closure_input(certificate, path):
    """Transcribe the certificate's points, rows, heights and identities as plain integers.

    Nothing is checked here beyond the layout; roster_count.c maps the points
    and rows onto its own model and checks every height and identity.
    """
    need(certificate.get('schema') == 'fr043-u04-portable-positive-closure-certificate/v1', 'closure certificate schema')
    points, rows = certificate['points'], certificate['rows']
    heights, identities = certificate['feasible_heights'], certificate['identities']
    need(all(type(x) is int for p in points + rows + heights for x in p), 'closure certificate integers')
    lines = ['ROSTER_COUNT_CLOSURE_V1', f'points {len(points)}']
    lines += [' '.join(map(str, p)) for p in points]
    lines.append(f'rows {len(rows)}')
    lines += [' '.join(map(str, r)) for r in rows]
    lines.append(f'heights {len(heights)}')
    lines += [' '.join(map(str, h)) for h in heights]
    lines.append(f'identities {len(identities)}')
    for identity in identities:
        sides = []
        for side in ('left', 'right'):
            terms = identity[side]
            need(all(type(v) is int and k.isdigit() for k, v in terms.items()), 'closure identity terms')
            sides.append(' '.join([str(len(terms))] + [f'{k} {v}' for k, v in terms.items()]))
        lines.append(' '.join(sides))
    lines.append('end')
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
