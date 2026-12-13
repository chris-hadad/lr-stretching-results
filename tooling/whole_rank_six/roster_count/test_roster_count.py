#!/usr/bin/env python3
"""Checks of the roster count: the full run, its controls, an independent small enumeration, refusals.

Run from the repository root: python3 -B tooling/whole_rank_six/roster_count/test_roster_count.py
It runs the counting program three times (the full check, the perturbed-geometry
control and the weakened-identity control), under two minutes on the publication host.
"""
from __future__ import annotations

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
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
VERIFY = HERE / 'verify.py'
spec = importlib.util.spec_from_file_location('roster_count_verify', VERIFY)
driver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(driver)


def run_wrapper(*arguments, env=None, timeout=3600):
    """Run verify.py as a reader would, returning the completed process."""
    return subprocess.run([sys.executable, '-B', str(VERIFY), *map(str, arguments)],
                          capture_output=True, text=True, timeout=timeout,
                          env=os.environ.copy() if env is None else env)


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

    def test_changed_expected_number_fails_naming_it(self):
        values = driver.computed_numbers(self.record)
        for name in ('orbits.q7', 'literal.q8', 'literal.q9', 'closure.retained_upper', 'dependent.q3'):
            with self.subTest(name=name):
                expected = dict(driver.EXPECTED)
                value, source = expected[name]
                expected[name] = (value + 1, source)
                message = driver.mismatch_message(driver.compare(values, expected))
                self.assertIn(f'{name} computed {value} but the package records {value + 1}', message)
                self.assertEqual(message.count(' computed '), 1)

    def test_changed_expected_number_fails_end_to_end(self):
        """The whole wrapper, with the accepted run's program output replayed, refuses one changed number."""
        record_bytes = self.record_bytes

        def replay(command, stdout, stderr, timeout, env):
            if Path(command[0]).name == 'roster_count':
                stdout.write(record_bytes)
            return {'argv': command, 'exit': 0, 'owned_process_group_exited': True}

        expected = dict(driver.EXPECTED)
        expected['orbits.q7'] = (2999564, expected['orbits.q7'][1])
        handlers = {sig: signal.getsignal(sig) for sig in (signal.SIGTERM, signal.SIGINT)}
        with tempfile.TemporaryDirectory() as scratch:
            out = Path(scratch) / 'changed'
            try:
                with patch.object(driver, 'run_owned', side_effect=replay), \
                        patch.object(driver, 'EXPECTED', expected), \
                        patch.object(sys, 'argv', ['verify.py', '--out', str(out)]), \
                        patch('builtins.print'):
                    with self.assertRaisesRegex(ValueError, 'orbits.q7 computed 2999563 but the package records 2999564'):
                        driver.main()
            finally:
                for sig, handler in handlers.items():
                    signal.signal(sig, handler)
            result = json.loads((out / 'RESULT.json').read_text(encoding='utf-8'))
            self.assertEqual(result['status'], 'FAILED')
            self.assertEqual(result['part_one_status'], 'DISAGREES')
            self.assertEqual(result['part_two_status'], 'AGREES')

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

        def replay(command, stdout, stderr, timeout, env):
            if Path(command[0]).name == 'roster_count':
                stdout.write(record_bytes)
            return {'argv': command, 'exit': 0, 'owned_process_group_exited': True}

        handlers = {sig: signal.getsignal(sig) for sig in (signal.SIGTERM, signal.SIGINT)}
        with tempfile.TemporaryDirectory() as scratch:
            out = Path(scratch) / 'weakened'
            try:
                with patch.object(driver, 'run_owned', side_effect=replay), \
                        patch.object(sys, 'argv', ['verify.py', '--out', str(out)]), \
                        patch('builtins.print'):
                    with self.assertRaises(ValueError) as caught:
                        driver.main()
            finally:
                for sig, handler in handlers.items():
                    signal.signal(sig, handler)
            message = str(caught.exception)
            self.assertIn('closure.retained_lower computed', message)
            self.assertIn('closure.branch_disagreements computed', message)
            self.assertIn('first disagreement of the two closure bounds: ' + json.dumps(first), message)
            result = json.loads((out / 'RESULT.json').read_text(encoding='utf-8'))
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
                self.assertEqual(small['literal'][q], counts['literal'][q - 1])
                self.assertEqual(small['orbits'][q], counts['orbits'][q - 1])


class Controls(unittest.TestCase):
    def test_perturbed_geometry_fails(self):
        with tempfile.TemporaryDirectory() as scratch:
            out = Path(scratch) / 'perturbed'
            process = run_wrapper('--out', out, '--control', 'perturb-row')
            self.assertNotEqual(process.returncode, 0)
            self.assertIn('mismatch:', process.stderr)
            result = json.loads((out / 'RESULT.json').read_text(encoding='utf-8'))
            self.assertEqual(result['status'], 'FAILED')
            self.assertEqual(result['control'], 'perturb-row')
            rows = {row['name']: row for row in result['part_one_counts_from_definitions']}
            self.assertFalse(rows['geometry.rows_match_paper_formulas']['agrees'])
            self.assertFalse(rows['geometry.group_acts_on_rows']['agrees'])
            # The literal counts themselves move: the comparison is not vacuous.
            for q in (2, 3, 4, 7, 8, 9):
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

    def test_changed_certificate_refused(self):
        with tempfile.TemporaryDirectory() as scratch:
            out = Path(scratch) / 'out'
            with patch.object(driver, 'CERTIFICATE_SHA256', '0' * 64), \
                    patch.object(sys, 'argv', ['verify.py', '--out', str(out)]):
                with self.assertRaisesRegex(ValueError, 'closure certificate differs from the recorded SHA-256'):
                    driver.main()
            self.assertFalse(out.exists())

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
