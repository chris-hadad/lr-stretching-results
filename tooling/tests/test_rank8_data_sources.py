"""Failure controls for the rank-eight edition inventory and source pins."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from check_rank8_data import RANK8_PROJECTIONS, historical_projections, verify_source_map


class Rank8DataSourceTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name) / "tooling"
        (self.root / "proofs/data").mkdir(parents=True)
        (self.root / "CURRENT-SOURCES.md").write_bytes(b"current")
        self.history = []
        for rel in sorted(RANK8_PROJECTIONS):
            raw = rel.encode("utf-8")
            (self.root / rel).write_bytes(raw)
            self.history.append({"path": rel, "bytes": len(raw),
                                 "sha256": hashlib.sha256(raw).hexdigest()})
        self.history.append({"path": "CURRENT-SOURCES.md", "bytes": 5,
                             "sha256": hashlib.sha256(b"older").hexdigest()})
        self.write_history()
        self.write_inventory()

    def write_history(self):
        (self.root / "SOURCE-UPDATE.json").write_text(json.dumps({
            "schema": "tooling-source-update-v1",
            "files": self.history,
        }), encoding="utf-8")

    def write_inventory(self):
        rows = []
        for path in sorted(self.root.rglob("*")):
            if path.is_file():
                raw = path.read_bytes()
                rows.append({"path": "tooling/" + path.relative_to(self.root).as_posix(),
                             "included_bytes": len(raw),
                             "included_sha256": hashlib.sha256(raw).hexdigest()})
        (self.root.parent / "SOURCE-MAP.json").write_text(json.dumps({
            "schema": "curated-repository-source-map-v2",
            "mathematical_files": rows,
        }), encoding="utf-8")

    def test_accepts_only_current_editorial_bytes(self):
        inventory = verify_source_map(self.root)
        self.assertEqual(historical_projections(self.root, inventory).keys(), RANK8_PROJECTIONS)
        (self.root / "CURRENT-SOURCES.md").write_bytes(b"older")
        with self.assertRaisesRegex(ValueError, r"stale or changed .* CURRENT-SOURCES\.md"):
            verify_source_map(self.root)

    def test_rejects_unlisted_tooling(self):
        (self.root / "unexpected.py").touch()
        with self.assertRaisesRegex(ValueError, r"unmapped or missing tooling file"):
            verify_source_map(self.root)

    def test_rejects_projection_repin_that_disagrees_with_history(self):
        rel = "proofs/data/rank8-independent-grid.json"
        (self.root / rel).write_bytes(b"replacement")
        self.write_inventory()
        inventory = verify_source_map(self.root)
        with self.assertRaisesRegex(ValueError, r"current projection differs from historical"):
            historical_projections(self.root, inventory)

    def test_rejects_missing_historical_projection(self):
        del self.history[0]
        self.write_history()
        self.write_inventory()
        inventory = verify_source_map(self.root)
        with self.assertRaisesRegex(ValueError, r"incomplete historical projection roster"):
            historical_projections(self.root, inventory)


if __name__ == "__main__":
    unittest.main()
