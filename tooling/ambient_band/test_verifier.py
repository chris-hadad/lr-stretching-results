"""Tiny controls only; this suite never launches B12/B13/B14 full rosters."""
from __future__ import annotations

from fractions import Fraction
import io
from itertools import combinations, permutations
import json
from pathlib import Path
import tempfile
import unittest

from evidence import JSONStream, loads, read_result, Result
from geometry import (PERMS, affected_configurations, atlas, canonical_word,
                      connected, connected_fours, correction, determinant,
                      explicit_coordinate_map, gram, lattice_index,
                      matching_supports, signed_word, sparse_rows)
from verify import binary_records, capture_binary, check_source_occurrence, RECORD


class MathControls(unittest.TestCase):
    def test_two_full_rhombus_constructions(self):
        directions = (((1, 0), (0, 1)), ((1, 0), (1, -1)), ((0, 1), (-1, 1)))
        for n in (3, 4, 5):
            literal = set()
            for i in range(n + 1):
                for j in range(n + 1 - i):
                    for (a, b), (c, d) in directions:
                        row = ((i, j, -1), (i + a, j + b, 1),
                               (i + c, j + d, 1), (i + a + c, j + b + d, -1))
                        if all(x >= 0 and y >= 0 and x + y <= n for x, y, _ in row):
                            literal.add(tuple(sorted(row)))
            model = atlas(n)
            self.assertEqual(literal, set(model["full"]))
        # Duplicate full-rhombus preimages and zero interior rows survive.
        self.assertLess(len(atlas(3)["normals"]), len(atlas(3)["full"]))

    def test_complete_small_roster_against_all_subsets(self):
        adjacency = atlas(4)["adjacency"]
        brute = [ids for ids in combinations(range(len(adjacency)), 4) if connected(ids, adjacency)]
        self.assertEqual(list(connected_fours(adjacency)), brute)
        split = list(connected_fours(adjacency, 0, 3)) + list(connected_fours(adjacency, 3, len(adjacency)))
        self.assertEqual(split, brute)
        self.assertEqual(len(brute), 1227)

    def test_disconnected_initial_triple_is_completed(self):
        adjacency = [8, 8, 8, 7]
        self.assertEqual(list(connected_fours(adjacency)), [(0, 1, 2, 3)])

    def test_bareiss_matches_leibniz_and_zero_rank(self):
        matrices = [((0, 1), (2, 3)), ((1, 1, 0), (1, -1, 1), (0, 1, 1)),
                    ((1, 2, 3), (2, 4, 6), (0, 1, 0))]
        for matrix in matrices:
            total = 0
            for p in permutations(range(len(matrix))):
                sign = (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
                value = sign
                for i, j in enumerate(p):
                    value *= matrix[i][j]
                total += value
            self.assertEqual(determinant(matrix), total)

    def test_same_gram_index_false_merge_is_rejected(self):
        # Literal accepted Pro027 proof029 falsifier, used only as a control.
        u = sparse_rows([[0, 0, 1, 1, 1], [0, 1, -1, -1, 0],
                         [1, -1, 0, 1, 0], [-1, 0, 0, 1, 1]])
        v = sparse_rows([[0, 0, 1, 1, 1], [0, 0, -1, -1, 1],
                         [0, 1, -1, -1, 0], [1, 0, -1, 0, -1]])
        def gram_key(rows):
            g = gram(rows)
            return min(tuple(g[i][j] for i in p for j in p) for p in PERMS)
        self.assertEqual(gram_key(u), gram_key(v))
        self.assertEqual(lattice_index(u), 2)
        self.assertEqual(lattice_index(v), 2)
        self.assertNotEqual(canonical_word(u)[0], canonical_word(v)[0])
        with self.assertRaisesRegex(ValueError, "bijection"):
            explicit_coordinate_map(u, PERMS[0], canonical_word(v)[0])

    def test_signed_coordinate_isometry_and_forbidden_generator_flip(self):
        rows = sparse_rows([[1, 1, 0, 0, 0], [0, 1, 1, 0, 0],
                            [0, 0, 1, 1, 0], [0, 0, 0, 1, 1]])
        word, p = canonical_word(rows)
        self.assertEqual(len(explicit_coordinate_map(rows, PERMS[p], word)), 5)
        transformed = [{4 - c: (-1 if c % 2 else 1) * value for c, value in row.items()}
                       for row in reversed(rows)]
        self.assertEqual(canonical_word(transformed)[0], word)
        flipped = [{c: -v for c, v in rows[0].items()}] + rows[1:]
        self.assertNotEqual(canonical_word(flipped)[0], word)

    def test_index_three_primitive_quotient(self):
        rows = sparse_rows([[1, 1, 0, 0], [1, -1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1]])
        self.assertEqual(lattice_index(rows), 3)
        self.assertEqual(lattice_index([rows[i] for i in (0, 1, 3)]), 1)
        model = {"sparse": rows}
        supports = {(0, 1, 3): {"vector": {0: Fraction(1), 1: Fraction(-1), 2: Fraction(-2)},
                                "index": 1, "template": 0}}
        index, delta, events = correction(model, (0, 1, 2, 3), supports)
        self.assertEqual((index, delta), (3, -1))
        self.assertEqual(events[0][2], "3")

    def test_positive_affected_with_cancelling_changes_is_retained(self):
        rows = [{i: 1, 4: 1} for i in range(4)]
        model = {"sparse": rows}
        supports = {}
        for facet, sign in (((0, 1, 2), 1), ((0, 1, 3), -1)):
            vector = {i: Fraction(-sign) for i in facet}
            vector[4] = Fraction(sign)
            supports[facet] = {"vector": vector, "index": 1, "template": len(supports)}
        self.assertEqual(affected_configurations(model, supports), [(0, 1, 2, 3)])
        _, delta, events = correction(model, (0, 1, 2, 3), supports)
        self.assertEqual(delta, 0)
        self.assertEqual(len(events), 2)
        self.assertGreater(Fraction(1, 10) + delta, 0)

    def test_template_translation_matches_brute_geometry_and_boundary_flags(self):
        model = atlas(5)
        points = model["points"]
        def key(ids):
            positions = sorted(set().union(*(set(model["sparse"][i]) for i in ids)))
            actual = [points[i] for i in positions]
            a, b = min(p[0] for p in actual), min(p[1] for p in actual)
            normalized = tuple((i - a, j - b) for i, j in actual)
            flags = (int(any(i == 1 for i, j in actual)), int(any(j == 1 for i, j in actual)),
                     int(any(i + j == 4 for i, j in actual)))
            rows = sorted(tuple(model["sparse"][i].get(j, 0) for j in positions) for i in ids)
            return flags, normalized, rows
        template = key((0, 1, 3))
        patterns = [(*template, (Fraction(0),) * len(template[1]))]
        actual = set(matching_supports(model, patterns))
        expected = {ids for ids in combinations(range(len(model["normals"])), 3) if key(ids) == template}
        self.assertEqual(actual, expected)
        self.assertIn((0, 1, 3), actual)
        altered = (tuple(1 - x for x in template[0]), template[1], template[2], patterns[0][3])
        self.assertNotIn((0, 1, 3), matching_supports(model, [altered]))


class StreamControls(unittest.TestCase):
    def test_json_reader_handles_delimiters_inside_strings(self):
        value = {"records": [{"x": '],"records":[\\"'}], "dependent": [], "rank": 12}
        actual = list(JSONStream(io.StringIO(json.dumps(value))).object_items())
        self.assertEqual(actual[0], ("records", 0, value["records"][0]))
        self.assertEqual(actual[-1], ("rank", None, 12))

    def test_json_duplicate_trailing_and_truncated_fail(self):
        for raw in ('{"records":[],"records":[]}', '{"records":[{"x":1,"x":2}]}',
                    '{"records":[]} garbage', '{"records":[{}', '{"records":[{},]}'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                list(JSONStream(io.StringIO(raw)).object_items())
        with self.assertRaises(ValueError):
            loads('{"a": 1, "a": 2}')

    def run_binary(self, payload, expected):
        observed = []
        def observe(row, durable):
            observed.append((row, durable))
        try:
            list(binary_records(io.BytesIO(payload), expected, [{"raw": "-1/2"}], observe))
        finally:
            self.observed = observed

    def test_binary_negative_is_recorded_before_mismatch(self):
        data = RECORD.pack(0, 1, 2, 4, 0, 0)
        with self.assertRaisesRegex(ValueError, "tuple"):
            self.run_binary(data, [(0, 1, 2, 3)])
        self.assertEqual(self.observed[0][0]["raw"], "-1/2")
        self.assertTrue(self.observed[0][1])

    def test_full_raw_pass_preserves_positive_unknown_and_partial_entries(self):
        seen = []
        payload = RECORD.pack(0, 1, 2, 3, 0, 0) + RECORD.pack(0, 1, 2, 4, 65534, 0) + b"x"
        capture_binary(io.BytesIO(payload), [{"raw": "1/2"}], lambda row, durable: seen.append((row, durable)))
        self.assertEqual(seen[0][0]["raw"], "1/2")
        self.assertEqual(seen[1][0]["type_id"], 65534)
        self.assertTrue(seen[1][1])
        self.assertEqual(seen[2][0]["partial_hex"], "78")

    def test_binary_missing_duplicate_extra_unknown_and_bad_witness_fail(self):
        good = RECORD.pack(0, 1, 2, 3, 0, 0)
        cases = [b"", good[:-1], good + b"x", good + good,
                 RECORD.pack(0, 1, 2, 3, 65534, 0), RECORD.pack(0, 1, 2, 3, 1, 0),
                 RECORD.pack(0, 1, 2, 3, 0, 24)]
        for data in cases:
            with self.subTest(data=data), self.assertRaises(ValueError):
                self.run_binary(data, [(0, 1, 2, 3)])
        with self.assertRaises(ValueError):
            self.run_binary(good + good, [(0, 1, 2, 3), (0, 1, 2, 4)])

    def test_source_value_index_and_representative_bindings_fail_closed(self):
        rows = sparse_rows([[1, 1, 0, 0], [1, -1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1]])
        word, _ = canonical_word(rows)
        model = {"normals": [None] * 4, "sparse": rows}
        source = {"word": word, "raw": "1/7", "index": 3, "source_ordinal": 4,
                  "source_ids": [0, 1, 2, 3], "source_type_reference": "accepted-reference"}
        item = {"ids": [0, 1, 2, 3], "index": 3, "raw": "1/7", "corrected": "1/7",
                "type_source": "accepted-reference", "events": []}
        self.assertTrue(check_source_occurrence(item, 4, model, [source], {word: 0})[2])
        for field, value in (("raw", "1/8"), ("index", 1), ("type_source", "wrong")):
            bad = dict(item, **{field: value})
            with self.subTest(field=field), self.assertRaises(ValueError):
                check_source_occurrence(bad, 4, model, [source], {word: 0})
        with self.assertRaises(ValueError):
            check_source_occurrence(dict(item, unexpected=True), 4, model, [source], {word: 0})

    def test_missing_stale_and_changed_result_fail(self):
        class FakeInputs:
            identity = "fixture"
            used = {}
        with tempfile.TemporaryDirectory(prefix="pro029-control-", dir="/private/tmp") as temporary:
            path = Path(temporary) / "stage"
            result = Result(path, "fixture", FakeInputs(), 5)
            result.write("raw.json", {"raw": "-1/2"})
            result.finish("PASS", {"tiny": True})
            read_result(path, FakeInputs(), "fixture")
            with self.assertRaises(ValueError):
                read_result(path, FakeInputs(), "other")
            (path / "raw.json").write_text("{}", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_result(path, FakeInputs(), "fixture")


if __name__ == "__main__":
    unittest.main()
