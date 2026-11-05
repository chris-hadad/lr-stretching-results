"""Distinguishing controls for the zero-valued facet-event repair."""
from fractions import Fraction
import json
from pathlib import Path
import unittest

from geometry import affected_configurations, atlas, correction, dot, lattice_index, sparse_rows


class ZeroFacetEvents(unittest.TestCase):
    def test_exact_failed_source_record_keeps_all_four_events(self):
        fixture = json.loads(Path(__file__).with_name("C13-ZERO-EVENT-FIXTURE.json").read_text())
        model = atlas(fixture["rank"])
        record = fixture["record"]
        ids = tuple(record["ids"])
        supports = {}
        for source in fixture["supports"]:
            facet = tuple(source["ids"])
            rows = [model["sparse"][i] for i in facet]
            vector = {i: Fraction(x) for i, x in enumerate(source["vector"]) if Fraction(x)}
            self.assertLessEqual(set(vector), set().union(*(set(row) for row in rows)))
            self.assertTrue(all(dot(vector, row) == 0 for row in rows))
            index = lattice_index(rows)
            self.assertEqual(index, source["index"])
            supports[facet] = {"vector": vector, "index": index, "template": source["template"]}
        index, delta, events = correction(model, ids, supports)
        self.assertEqual(index, 1)
        self.assertEqual(delta, Fraction(2618423243, 1000000000000))
        self.assertEqual(Fraction(record["raw"]) + delta, Fraction(record["corrected"]))
        self.assertEqual(events, sorted(record["events"]))
        self.assertIn([[0, 1, 3], 4, "1", "0", 0], events)
        self.assertEqual(len(events), 4)

    def test_zero_delta_retains_an_index_three_primitive_divisor(self):
        rows = sparse_rows([[1, 1, 0, 0], [1, -1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1]])
        supports = {(0, 1, 3): {"vector": {}, "index": 1, "template": 99}}
        index, delta, events = correction({"sparse": rows}, (0, 1, 2, 3), supports)
        self.assertEqual((index, delta), (3, 0))
        self.assertEqual(events, [[[0, 1, 3], 2, "3", "0", 99]])

    def test_zero_events_do_not_create_affected_configurations(self):
        rows = [{i: 1, 4: 1} for i in range(4)]
        supports = {(0, 1, 2): {"vector": {}, "index": 1, "template": 0}}
        self.assertEqual(affected_configurations({"sparse": rows}, supports), [])

    def test_cancelled_nonzero_changes_and_zero_facet_all_survive(self):
        rows = [{i: 1, 4: 1} for i in range(4)]
        supports = {}
        for facet, sign in (((0, 1, 2), 1), ((0, 1, 3), -1)):
            vector = {i: Fraction(-sign) for i in facet}
            vector[4] = Fraction(sign)
            supports[facet] = {"vector": vector, "index": 1, "template": len(supports)}
        supports[(0, 2, 3)] = {"vector": {}, "index": 1, "template": 2}
        self.assertEqual(affected_configurations({"sparse": rows}, supports), [(0, 1, 2, 3)])
        _, delta, events = correction({"sparse": rows}, (0, 1, 2, 3), supports)
        self.assertEqual(delta, 0)
        self.assertEqual(len(events), 3)
        self.assertEqual(sum(Fraction(event[3]) == 0 for event in events), 1)


if __name__ == "__main__":
    unittest.main()
