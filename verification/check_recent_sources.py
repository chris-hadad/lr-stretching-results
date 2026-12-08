"""Check the bytes and complete file membership of one curated module."""
import argparse
import hashlib
import json
from pathlib import Path

MODULES = (
    "two-row-inner", "transportation-developments", "overlap-families", "root-square",
    "four-letter", "research-progress", "numerator-counterexample", "classical-stretching",
    "compensation-examples", "hive-identification", "near-highest", "research-record",
    "external-counterexample-check",
)


def verify(root, manifest=None):
    manifest_path = root / "SOURCE-MAP.json"
    if root.is_symlink() or manifest_path.is_symlink():
        raise ValueError("module root or source map is a symlink")
    if manifest is None:
        manifest = json.loads(manifest_path.read_bytes())
    rows = list(manifest["files"])
    if "current_supplement_map" in manifest:
        rows.append(manifest["current_supplement_map"])
    names = {row["path"] for row in rows}
    if len(names) != len(rows):
        raise ValueError("duplicate manifest member")

    actual = set()
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if path.is_symlink():
            raise ValueError("module symlink: " + relative.as_posix())
        if path.is_file() and path != manifest_path and "__pycache__" not in relative.parts:
            actual.add(relative.as_posix())
    if names != actual:
        raise ValueError("omitted or unexpected module file: " + repr(sorted(names ^ actual)))

    for row in rows:
        rel = Path(row["path"])
        if rel.is_absolute() or ".." in rel.parts:
            raise ValueError("unsafe manifest member")
        path = root / rel
        if path.is_symlink():
            raise ValueError("module symlink")
        raw = path.read_bytes()
        if len(raw) != row["bytes"] or hashlib.sha256(raw).hexdigest() != row["sha256"]:
            raise ValueError("file size/hash mismatch: " + row["path"])
    return len(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--module", choices=MODULES, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1] / "results" / args.module
    print(json.dumps(dict(status="PASS", module=args.module, files=verify(root),
                          scope="bytes and complete membership only")))
