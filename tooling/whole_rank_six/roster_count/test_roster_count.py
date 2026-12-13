#!/usr/bin/env python3
"""Checks of the roster count: the full run, its controls, an independent small enumeration, refusals.

Run from the repository root: python3 -B tooling/whole_rank_six/roster_count/test_roster_count.py
It runs three full enumerations (the full check, the perturbed-geometry control
and the weakened-identity control) and nine short runs of the counting program
on malformed input, which it refuses before enumerating; under two minutes on
the publication host. The other wrapper tests replay a recorded report in
process.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
VERIFY = HERE / 'verify.py'
spec = importlib.util.spec_from_file_location('roster_count_verify', VERIFY)
driver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(driver)

# The wrapper allows 300 s to compile and 3,600 s to count; the outer deadline covers both and cleanup.
WRAPPER_DEADLINE = 300 + 3600 + 300


def child_groups(pid):
    """The process groups led by direct children of pid: the wrapper starts each child in its own session."""
    listing = subprocess.run(['ps', '-A', '-o', 'pid=,ppid=,pgid='], capture_output=True, text=True,
                             timeout=30, check=True).stdout
    groups = set()
    for line in listing.splitlines():
        fields = line.split()
        if len(fields) == 3 and int(fields[1]) == pid and fields[0] == fields[2]:
            groups.add(int(fields[2]))
    return groups


def group_alive(pgid):
    try:
        os.killpg(pgid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def supervise(argv, timeout, grace=60, env=None):
    """Run argv to completion, or stop it and every child group it started.

    At the deadline the process is sent SIGTERM, so that the wrapper stops its
    owned process group and writes its failed receipt. If it has not exited
    after the grace period, the groups led by its children are found, killed
    and confirmed gone before the process itself is killed, and the timeout is
    raised: no counting process outlives the test.
    """
    process = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                               env=os.environ.copy() if env is None else env)
    try:
        stdout, stderr = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        process.send_signal(signal.SIGTERM)
        try:
            process.communicate(timeout=grace)
        except subprocess.TimeoutExpired:
            groups = child_groups(process.pid)          # read before the children are reparented
            for pgid in groups:
                try:
                    os.killpg(pgid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            process.kill()
            process.communicate()
            deadline = time.monotonic() + 30
            while any(group_alive(pgid) for pgid in groups):
                if time.monotonic() > deadline:
                    raise RuntimeError('a child process group outlived the test: ' + repr(sorted(groups)))
                time.sleep(0.05)
        raise
    return subprocess.CompletedProcess(process.args, process.returncode, stdout, stderr)


def run_wrapper(*arguments, env=None, timeout=WRAPPER_DEADLINE):
    """Run verify.py as a reader would, returning the completed process."""
    return supervise([sys.executable, '-B', str(VERIFY), *map(str, arguments)], timeout, env=env)


def package_copy(root, without=()):
    """Copy the files verify.py reads below tooling/whole_rank_six into root, for patching PACKAGE."""
    for name in ('VERIFICATION.json', driver.MANIFEST_NAME, driver.SOURCE_NAME, driver.CERTIFICATE_NAME):
        if name in without:
            continue
        target = root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((driver.PACKAGE / name).read_bytes())
    return root


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_in_process(arguments, fake_run_owned, expected=None, inputs=None):
    """Run the wrapper's main() with its child processes replaced by fake_run_owned.

    Returns:
        The exception main() raised (or None) and the RESULT.json it wrote (or None).
    """
    handlers = {sig: signal.getsignal(sig) for sig in (signal.SIGTERM, signal.SIGINT)}
    patches = [patch.object(driver, 'run_owned', side_effect=fake_run_owned),
               patch.object(sys, 'argv', ['verify.py', *map(str, arguments)]), patch('builtins.print')]
    if expected is not None:
        patches.append(patch.object(driver, 'EXPECTED', expected))
    if inputs is not None:
        patches.append(patch.object(driver, 'INPUTS', inputs))
    error = None
    try:
        for p in patches:
            p.start()
        try:
            driver.main()
        except BaseException as caught:  # noqa: BLE001 - the test inspects it
            error = caught
    finally:
        for p in reversed(patches):
            p.stop()
        for sig, handler in handlers.items():
            signal.signal(sig, handler)
    out = Path(arguments[arguments.index('--out') + 1])
    result = json.loads((out / 'RESULT.json').read_text(encoding='utf-8')) if (out / 'RESULT.json').exists() else None
    return error, result


def replaying(record_bytes, compile_exit=0, count_exit=0, calls=None):
    """A fake run_owned: the compiler does nothing, the counter writes record_bytes."""
    def fake(command, stdout, stderr, timeout, env):
        name = Path(command[0]).name
        if calls is not None:
            calls.append(name)
        if name == 'roster_count':
            stdout.write(record_bytes)
            return {'argv': command, 'exit': count_exit, 'owned_process_group_exited': True}
        return {'argv': command, 'exit': compile_exit, 'owned_process_group_exited': True}
    return fake


class FullCheck(unittest.TestCase):
    """One accepted run, shared by the tests that read its output."""

    @classmethod
    def setUpClass(cls):
        cls.scratch = tempfile.TemporaryDirectory()
        cls.out = Path(cls.scratch.name) / 'accept'
        cls.process = run_wrapper('--out', cls.out)
        cls.result = json.loads((cls.out / 'RESULT.json').read_text(encoding='utf-8'))
        cls.record_bytes = (cls.out / 'count.stdout').read_bytes()
        cls.record = json.loads(cls.record_bytes)

    @classmethod
    def tearDownClass(cls):
        cls.scratch.cleanup()

    def test_full_check_passes(self):
        self.assertEqual(self.process.returncode, 0, self.process.stderr)
        self.assertEqual(self.process.stdout.strip().splitlines()[-1], 'PASS_COMPLETE_ROSTER_COUNT')
        self.assertEqual(self.result['status'], 'PASS_COMPLETE_ROSTER_COUNT')
        self.assertEqual((self.result['part_one_status'], self.result['part_two_status']), ('AGREES', 'AGREES'))
        rows = self.result['part_one_counts_from_definitions'] + self.result['part_two_retained_total_from_closure_certificate']
        self.assertEqual(len(rows), len(driver.EXPECTED) + 2)
        self.assertTrue(all(row['agrees'] for row in rows))
        self.assertTrue(self.result['all_completed_command_groups_exited'])
        pins = json.loads(driver.INPUTS.read_text(encoding='utf-8'))['files']
        self.assertEqual(self.result['verified_inputs'], pins)
        self.assertEqual(self.result['input_manifest'], {'path': driver.MANIFEST_NAME, 'sha256': sha256(driver.INPUTS)})
        compiled = list(self.out.glob('verified-source-*/roster_count.c'))
        self.assertEqual(len(compiled), 1)
        self.assertEqual(sha256(compiled[0]), pins[driver.SOURCE_NAME]['sha256'])

    def test_every_literal_and_orbit_total_is_gated(self):
        for q in range(1, 10):
            for kind in ('literal', 'orbits'):
                with self.subTest(name=f'{kind}.q{q}'):
                    self.assertIn(f'{kind}.q{q}', driver.EXPECTED)
        ungated = self.result['computed_without_public_record']
        self.assertFalse([k for k in ungated if k.startswith(('literal.', 'orbits.'))])

    def test_changed_expected_number_fails_naming_it(self):
        values = driver.computed_numbers(self.record)
        for name in ('orbits.q7', 'literal.q8', 'literal.q9', 'closure.retained_upper', 'dependent.q3',
                     'literal.q5', 'literal.q6', 'orbits.q4', 'orbits.q1'):
            with self.subTest(name=name):
                expected = dict(driver.EXPECTED)
                value, source = expected[name]
                expected[name] = (value + 1, source)
                message = driver.mismatch_message(driver.compare(values, expected))
                self.assertIn(f'{name} computed {value} but the package records {value + 1}', message)
                self.assertEqual(message.count(' computed '), 1)

    def test_changed_expected_number_fails_end_to_end(self):
        """The whole wrapper, with the accepted run's program output replayed, refuses one changed number."""
        for name in ('orbits.q7', 'literal.q5'):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as scratch:
                expected = dict(driver.EXPECTED)
                value, source = expected[name]
                expected[name] = (value + 1, source)
                error, result = run_in_process(['--out', Path(scratch) / 'changed'], replaying(self.record_bytes),
                                               expected=expected)
                self.assertIsInstance(error, ValueError)
                self.assertIn(f'{name} computed {value} but the package records {value + 1}', str(error))
                self.assertEqual(result['status'], 'FAILED')
                self.assertEqual((result['part_one_status'], result['part_two_status']), ('DISAGREES', 'AGREES'))

    def test_compiler_exiting_nonzero_refused_before_counting(self):
        calls = []
        with tempfile.TemporaryDirectory() as scratch:
            error, result = run_in_process(['--out', Path(scratch) / 'out'],
                                           replaying(self.record_bytes, compile_exit=1, calls=calls))
        self.assertIsInstance(error, ValueError)
        self.assertIn('component refused: compile', str(error))
        self.assertEqual(calls, ['cc'])
        self.assertEqual(result['status'], 'FAILED')
        self.assertEqual([c['label'] for c in result['commands']], ['compile'])

    def test_counter_crashing_after_output_refused(self):
        with tempfile.TemporaryDirectory() as scratch:
            error, result = run_in_process(['--out', Path(scratch) / 'out'],
                                           replaying(self.record_bytes, count_exit=-11))
        self.assertIsInstance(error, ValueError)
        self.assertIn('component refused: count', str(error))
        self.assertEqual(result['status'], 'FAILED')
        self.assertIsNone(result['part_one_status'])

    def test_truncated_counting_report_refused(self):
        with tempfile.TemporaryDirectory() as scratch:
            error, result = run_in_process(['--out', Path(scratch) / 'out'],
                                           replaying(self.record_bytes[:len(self.record_bytes) // 2]))
        self.assertIsInstance(error, json.JSONDecodeError)
        self.assertEqual(result['status'], 'FAILED')
        self.assertIsNone(result['part_one_status'])

    def test_undetected_control_is_named(self):
        """If the perturbed geometry agreed with part one, the control says so explicitly."""
        with tempfile.TemporaryDirectory() as scratch:
            error, result = run_in_process(['--out', Path(scratch) / 'out', '--control', 'perturb-row'],
                                           replaying(self.record_bytes))
        self.assertIsInstance(error, ValueError)
        self.assertIn('control undetected', str(error))
        self.assertEqual(result['status'], 'FAILED_CONTROL_UNDETECTED')
        self.assertEqual((result['part_one_status'], result['part_two_status']), ('AGREES', 'NOT_RUN'))

    def test_closure_reader_refuses_malformed_input(self):
        """The counting program's own reader refuses bad tokens, out-of-range values and trailing input."""
        lines = (self.out / 'closure-input.txt').read_text(encoding='utf-8').splitlines()
        first_point = lines.index('points 28') + 1
        cases = {
            'trailing input': (lines + ['7'], 'continues after its end marker'),
            'huge integer': (lines[:first_point] + ['99999999999999999999 0'] + lines[first_point + 1:], 'REFUSED: point'),
            'value beyond the input bound': (lines[:first_point] + ['2147483647 2147483647'] + lines[first_point + 1:], 'REFUSED: point'),
            'point outside the triangle': (lines[:first_point] + ['6 1'] + lines[first_point + 1:], 'points are not T_6'),
            'not a number': (lines[:first_point] + ['0 x'] + lines[first_point + 1:], 'REFUSED: point'),
            'height count out of range': ([('heights 100000' if l.startswith('heights ') else l) for l in lines], 'height count'),
        }
        text = '\n'.join(lines) + '\n'
        raw = {
            # One 32-byte token must stay one token: it is read as the single value 0, and the layout then fails.
            'a long token is not split': (text.replace('\n0 0\n', '\n' + '0' * 32 + '\n', 1).encode(), 'REFUSED:'),
            'a token over the length limit': (text.replace('\n0 0\n', '\n' + '0' * 64 + ' 0\n', 1).encode(), 'token too long'),
            'a NUL byte inside a token': (text[:-len('end\n')].encode() + b'end\x00junk\n', 'NUL or control byte'),
        }
        self.assertIn('\n0 0\n', text)
        with tempfile.TemporaryDirectory() as scratch:
            for label, (content, message) in [*((k, (('\n'.join(c) + '\n').encode(), m)) for k, (c, m) in cases.items()),
                                               *raw.items()]:
                with self.subTest(case=label):
                    path = Path(scratch) / 'closure.txt'
                    path.write_bytes(content)
                    process = subprocess.run([str(self.out / 'roster_count'), '--closure', str(path)],
                                             capture_output=True, text=True, timeout=60)
                    self.assertEqual(process.returncode, 2)
                    self.assertIn(message, process.stderr)
                    self.assertEqual(process.stdout, '')

    def test_weakened_lower_bound_reports_first_disagreement(self):
        """Without the six-row identity the identity closure is too small on some branches; the check must say where."""
        lines = (self.out / 'closure-input.txt').read_text(encoding='utf-8').splitlines()
        start = lines.index('identities 103')
        self.assertEqual(lines[start + 103].split()[0], '6')     # the displayed six-row identity is last
        weakened = lines[:start] + ['identities 102'] + lines[start + 1:start + 103] + ['end']
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / 'closure-102.txt'
            path.write_text('\n'.join(weakened) + '\n', encoding='utf-8')
            process = subprocess.run([str(self.out / 'roster_count'), '--closure', str(path)],
                                     capture_output=True, timeout=3600)
            self.assertEqual(process.returncode, 0, process.stderr)
            record_bytes = process.stdout
        closure = json.loads(record_bytes)['closure']
        self.assertGreater(closure['branch_disagreements'], 0)
        self.assertEqual(closure['retained_upper'], driver.EXPECTED['closure.retained_upper'][0])
        self.assertGreater(closure['retained_lower'], closure['retained_upper'])
        first = closure['first_disagreement']
        self.assertEqual((first['retained_upper'], first['retained_lower']), (False, True))
        with tempfile.TemporaryDirectory() as scratch:
            error, result = run_in_process(['--out', Path(scratch) / 'weakened'], replaying(record_bytes))
        message = str(error)
        self.assertIn('closure.retained_lower computed', message)
        self.assertIn('closure.branch_disagreements computed', message)
        self.assertIn('first disagreement of the two closure bounds: ' + json.dumps(first), message)
        self.assertEqual((result['part_one_status'], result['part_two_status']), ('AGREES', 'DISAGREES'))

    def test_small_cases_match_an_independent_enumeration(self):
        """q <= 3 by a slow Python enumeration, built from the paper's A, B, C formulas."""
        small = slow_small_enumeration()
        self.assertEqual(small['rows'], 45)
        self.assertEqual(small['directions'], 42)
        self.assertEqual(small['shared_directions'], 3)
        counts = self.record['counts']
        for q in (1, 2, 3):
            with self.subTest(q=q):
                self.assertEqual(small['literal'][q], driver.EXPECTED[f'literal.q{q}'][0])
                self.assertEqual(small['dependent'][q], driver.EXPECTED[f'dependent.q{q}'][0])
                self.assertEqual(small['orbits'][q], driver.EXPECTED[f'orbits.q{q}'][0])
                self.assertEqual(small['literal'][q], counts['literal'][q - 1])
                self.assertEqual(small['orbits'][q], counts['orbits'][q - 1])


class Controls(unittest.TestCase):
    def test_perturbed_geometry_fails(self):
        with tempfile.TemporaryDirectory() as scratch:
            out = Path(scratch) / 'perturbed'
            process = run_wrapper('--out', out, '--control', 'perturb-row')
            self.assertNotEqual(process.returncode, 0)
            self.assertIn('perturbed-geometry control, refused as it must be', process.stderr)
            result = json.loads((out / 'RESULT.json').read_text(encoding='utf-8'))
            self.assertEqual(result['status'], 'FAILED')
            self.assertEqual(result['control'], 'perturb-row')
            self.assertEqual((result['part_one_status'], result['part_two_status']), ('DISAGREES', 'NOT_RUN'))
            self.assertIsNone(result['part_two_retained_total_from_closure_certificate'])
            self.assertNotIn('closure.', result['reason'])
            rows = {row['name']: row for row in result['part_one_counts_from_definitions']}
            self.assertFalse(rows['geometry.rows_match_paper_formulas']['agrees'])
            self.assertFalse(rows['geometry.group_acts_on_rows']['agrees'])
            # The literal counts themselves move: the comparison is not vacuous.
            for q in (2, 3, 4, 5, 6, 7, 8, 9):
                with self.subTest(q=q):
                    self.assertFalse(rows[f'literal.q{q}']['agrees'])
                    self.assertIn(f'literal.q{q} computed', process.stderr)


class Refusals(unittest.TestCase):
    def test_optimized_python_refused(self):
        with tempfile.TemporaryDirectory() as scratch:
            for mode in ('-O', 'environment'):
                with self.subTest(mode=mode):
                    out = Path(scratch) / mode
                    env = os.environ.copy()
                    argv = [sys.executable, '-B']
                    if mode == '-O':
                        argv.append('-O')
                    else:
                        env['PYTHONOPTIMIZE'] = '1'
                    process = subprocess.run([*argv, str(VERIFY), '--out', str(out)], env=env,
                                             capture_output=True, text=True, timeout=60)
                    self.assertNotEqual(process.returncode, 0)
                    self.assertIn('Python assertions must be enabled', process.stderr)
                    self.assertFalse(out.exists())

    def test_existing_or_unparented_output_refused(self):
        with tempfile.TemporaryDirectory() as scratch:
            empty = Path(scratch) / 'empty'
            empty.mkdir()
            full = Path(scratch) / 'full'
            full.mkdir()
            (full / 'keep.txt').write_text('kept\n', encoding='utf-8')
            for out in (empty, full, Path(scratch) / 'missing' / 'out'):
                with self.subTest(out=out.name):
                    process = run_wrapper('--out', out, timeout=60)
                    self.assertNotEqual(process.returncode, 0)
                    self.assertIn('output must be a fresh directory with an existing parent', process.stderr)
            self.assertEqual(list(empty.iterdir()), [])
            self.assertEqual((full / 'keep.txt').read_text(encoding='utf-8'), 'kept\n')

    def test_output_inside_source_tree_refused(self):
        out = HERE / 'refused-output-for-test'
        self.assertFalse(out.exists())
        process = run_wrapper('--out', out, timeout=60)
        self.assertNotEqual(process.returncode, 0)
        self.assertIn('keep generated output outside the source tree', process.stderr)
        self.assertFalse(out.exists())

    def test_pins_bound_to_the_record(self):
        """Each layer of the pins refuses before anything is written or launched."""
        def edit_source(root):
            path = root / driver.SOURCE_NAME
            path.write_bytes(path.read_bytes() + b'\n')
            return path

        def set_pin(root, name, digest, size=None):
            manifest = root / driver.MANIFEST_NAME
            pins = json.loads(manifest.read_text(encoding='utf-8'))
            pins['files'][name]['sha256'] = digest
            if size is not None:
                pins['files'][name]['bytes'] = size
            manifest.write_text(json.dumps(pins, indent=2) + '\n', encoding='utf-8')

        def record_manifest(root):
            record = root / 'VERIFICATION.json'
            data = json.loads(record.read_text(encoding='utf-8'))
            data['roster_count']['source_sha256'][driver.MANIFEST_NAME] = sha256(root / driver.MANIFEST_NAME)
            record.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')

        def source_only(root):
            edit_source(root)

        def source_and_pin(root):
            path = edit_source(root)
            set_pin(root, driver.SOURCE_NAME, sha256(path), path.stat().st_size)

        def source_pin_and_manifest_record(root):
            source_and_pin(root)
            record_manifest(root)

        def certificate_pin(root):
            set_pin(root, driver.CERTIFICATE_NAME, '0' * 64)
            record_manifest(root)

        cases = {'source edited': (source_only, 'changed input: ' + driver.SOURCE_NAME),
                 'source and its pin edited': (source_and_pin, 'is not the manifest VERIFICATION.json records'),
                 'source, pin and recorded manifest digest edited': (source_pin_and_manifest_record, 'the source pin disagrees'),
                 'certificate pin edited': (certificate_pin, 'the certificate pin disagrees')}
        for label, (edit, message) in cases.items():
            with self.subTest(case=label), tempfile.TemporaryDirectory() as scratch:
                root = package_copy(Path(scratch) / 'package')
                edit(root)
                out = Path(scratch) / 'out'
                calls = []
                with patch.object(driver, 'PACKAGE', root), patch.object(driver, 'INPUTS', root / driver.MANIFEST_NAME), \
                        patch.object(driver, 'run_owned', side_effect=replaying(b'', calls=calls)), \
                        patch.object(sys, 'argv', ['verify.py', '--out', str(out)]):
                    with self.assertRaisesRegex(ValueError, message):
                        driver.main()
                self.assertFalse(out.exists())
                self.assertEqual(calls, [])

    def test_control_runs_without_the_certificate(self):
        """The geometry control needs only the source; the normal run needs the certificate too."""
        record = json.loads((Path(__file__).resolve().parent / 'INPUTS.json').read_text(encoding='utf-8'))
        self.assertIn(driver.CERTIFICATE_NAME, record['files'])
        perturbed = {'schema': 'rank-six-roster-count-v1',
                     'geometry': {'points': 28, 'rows': 45, 'rows_match_paper_formulas': False},
                     'counts': {'literal': [42, 850, 0, 0, 0, 0, 0, 0, 0], 'orbits': None,
                                'orbit_size_sums': None, 'stabilizer_sums': None}, 'closure': None}
        with tempfile.TemporaryDirectory() as scratch:
            root = package_copy(Path(scratch) / 'package', without=(driver.CERTIFICATE_NAME,))
            with patch.object(driver, 'PACKAGE', root), patch.object(driver, 'INPUTS', root / driver.MANIFEST_NAME):
                calls = []
                error, result = run_in_process(['--out', Path(scratch) / 'control', '--control', 'perturb-row'],
                                               replaying(json.dumps(perturbed).encode(), calls=calls))
                self.assertIn('refused as it must be', str(error))
                self.assertEqual(calls, ['cc', 'roster_count'])
                self.assertEqual((result['part_one_status'], result['part_two_status']), ('DISAGREES', 'NOT_RUN'))
                self.assertEqual(list(result['verified_inputs']), [driver.SOURCE_NAME])
                out = Path(scratch) / 'normal'
                with patch.object(sys, 'argv', ['verify.py', '--out', str(out)]):
                    with self.assertRaisesRegex(ValueError, 'missing or nonregular input: ' + driver.CERTIFICATE_NAME):
                        driver.main()
                self.assertFalse(out.exists())

    def test_hard_timeout_stops_the_child_group(self):
        """A supervised process that ignores SIGTERM: its child's own process group is killed and confirmed gone."""
        with tempfile.TemporaryDirectory() as scratch:
            pid_file = Path(scratch) / 'child.pid'
            script = ('import signal,subprocess,sys,time\n'
                      'signal.signal(signal.SIGTERM, signal.SIG_IGN)\n'
                      'child = subprocess.Popen(["sleep", "600"], start_new_session=True)\n'
                      'open(sys.argv[1], "w").write(str(child.pid))\n'
                      'time.sleep(600)\n')
            with self.assertRaises(subprocess.TimeoutExpired):
                supervise([sys.executable, '-B', '-c', script, str(pid_file)], timeout=3, grace=1)
            child = int(pid_file.read_text())
            self.assertFalse(group_alive(child))

    def test_missing_compiler_refused(self):
        with tempfile.TemporaryDirectory() as scratch:
            out = Path(scratch) / 'out'
            process = run_wrapper('--out', out, '--cc', Path(scratch) / 'no-such-compiler', timeout=60)
            self.assertNotEqual(process.returncode, 0)
            result = json.loads((out / 'RESULT.json').read_text(encoding='utf-8'))
            self.assertEqual(result['status'], 'FAILED')
            self.assertIsNone(result['part_one_status'])


def slow_small_enumeration():
    """Rebuild the 45 rows from the paper's explicit A, B, C rhombi and count q <= 3 directly.

    Rank is Gaussian elimination over the rationals on every subset; an orbit
    is counted at its least image under the six barycentric permutations.

    Returns:
        Row, direction and shared-direction counts, and per q the literal,
        dependent and orbit counts.
    """
    n = 6
    points = [(i, j) for i in range(n + 1) for j in range(n + 1 - i)]
    index = {p: k for k, p in enumerate(points)}
    shapes = (((0, 0), (1, 0), (0, 1), (1, 1)),        # A_{i,j}
              ((0, 0), (0, 1), (-1, 1), (-1, 2)),      # B_{i,j}
              ((0, 0), (-1, 1), (-1, 0), (-2, 1)))     # C_{i,j}
    rows = []
    for shape in shapes:
        for i in range(-2, n + 3):
            for j in range(-2, n + 3):
                corners = [(i + a, j + b) for a, b in shape]
                if all(c in index for c in corners):
                    form = [0] * len(points)
                    for c, sign in zip(corners, (-1, 1, 1, -1)):
                        form[index[c]] += sign
                    rows.append(tuple(form))
    interior = [(1, 1), (1, 2), (1, 3), (1, 4), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1)]
    normals = [tuple(r[index[p]] for p in interior) for r in rows]
    directions = sorted(set(normals))
    position = {d: k for k, d in enumerate(directions)}

    def rank(vectors):
        matrix = [[Fraction(x) for x in v] for v in vectors]
        found = 0
        for column in range(len(interior)):
            pivot = next((r for r in range(found, len(matrix)) if matrix[r][column]), None)
            if pivot is None:
                continue
            matrix[found], matrix[pivot] = matrix[pivot], matrix[found]
            for r in range(len(matrix)):
                if r != found and matrix[r][column]:
                    factor = matrix[r][column] / matrix[found][column]
                    matrix[r] = [x - factor * y for x, y in zip(matrix[r], matrix[found])]
            found += 1
        return found

    actions = []
    for perm in permutations(range(3)):
        def move(p, perm=perm):
            b = (p[0], p[1], n - p[0] - p[1])
            return (b[perm[0]], b[perm[1]])
        target = [interior.index(move(p)) for p in interior]
        image = []
        for d in directions:
            v = [0] * len(interior)
            for c, x in enumerate(d):
                v[target[c]] = x
            image.append(position[tuple(v)])
        actions.append(image)

    literal, dependent, orbits = {}, {}, {}
    for q in (1, 2, 3):
        literal[q] = dependent[q] = orbits[q] = 0
        for subset in combinations(range(len(directions)), q):
            if rank([directions[k] for k in subset]) < q:
                dependent[q] += 1
                continue
            literal[q] += 1
            if all(tuple(sorted(a[k] for k in subset)) >= subset for a in actions):
                orbits[q] += 1
    preimages = [normals.count(d) for d in directions]
    return {'rows': len(rows), 'directions': len(directions),
            'shared_directions': preimages.count(2) if max(preimages) == 2 else None,
            'literal': literal, 'dependent': dependent, 'orbits': orbits}


if __name__ == '__main__':
    if sys.flags.optimize:
        raise SystemExit('Python assertions must be enabled; omit -O and PYTHONOPTIMIZE')
    unittest.main()
