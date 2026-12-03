"""Regression checks for a nested source map's membership and byte pins."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_recent_sources import verify


class RecentSourceMapTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.supplement = self.root / "methods-current/SOURCE-MAP.json"
        self.supplement.parent.mkdir()
        proof = self.root / "PROOF.md"
        proof.write_bytes(b"proof")
        self.supplement.write_bytes(b'{"files":[]}')
        self.manifest = {
            "files": [self.pin(proof)],
            "current_supplement_map": self.pin(self.supplement),
        }
        self.write_manifest()

    def pin(self, path):
        raw = path.read_bytes()
        return {"path": path.relative_to(self.root).as_posix(), "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest()}

    def write_manifest(self):
        (self.root / "SOURCE-MAP.json").write_text(json.dumps(self.manifest), encoding="utf-8")

    def test_declared_supplement_counts_toward_membership(self):
        self.assertEqual(verify(self.root), 2)

    def test_rejects_missing_supplement(self):
        self.supplement.unlink()
        with self.assertRaisesRegex(
                ValueError, r"omitted or unexpected.*methods-current/SOURCE-MAP\.json"):
            verify(self.root)

    def test_rejects_unlisted_nested_source_map(self):
        del self.manifest["current_supplement_map"]
        self.write_manifest()
        with self.assertRaisesRegex(
                ValueError, r"omitted or unexpected.*methods-current/SOURCE-MAP\.json"):
            verify(self.root)

    def test_rejects_unlisted_dangling_symlink(self):
        (self.root / "dangling").symlink_to("absent")
        with self.assertRaisesRegex(ValueError, "module symlink: dangling"):
            verify(self.root)

    def test_rejects_unlisted_directory_symlink(self):
        (self.root / "extra").symlink_to(self.supplement.parent, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "module symlink: extra"):
            verify(self.root)

    def test_rejects_declared_file_symlink_even_with_matching_pin(self):
        proof = self.root / "PROOF.md"
        proof.unlink()
        proof.symlink_to(self.supplement)
        self.manifest["files"] = [self.pin(proof)]
        self.write_manifest()
        with self.assertRaisesRegex(ValueError, r"module symlink: PROOF\.md"):
            verify(self.root)

    def test_rejects_symlinked_source_map_before_reading_it(self):
        manifest = self.root / "SOURCE-MAP.json"
        kept = self.root / "original.json"
        manifest.rename(kept)
        manifest.symlink_to(kept)
        with self.assertRaisesRegex(ValueError, "source map is a symlink"):
            verify(self.root)

    def test_rejects_same_size_supplement_change(self):
        self.supplement.write_bytes(b'{"other":[]}')
        with self.assertRaisesRegex(
                ValueError, r"file size/hash mismatch: methods-current/SOURCE-MAP\.json"):
            verify(self.root)

    def test_rejects_wrong_supplement_size_pin(self):
        self.manifest["current_supplement_map"]["bytes"] += 1
        self.write_manifest()
        with self.assertRaisesRegex(
                ValueError, r"file size/hash mismatch: methods-current/SOURCE-MAP\.json"):
            verify(self.root)


if __name__ == "__main__":
    unittest.main()
