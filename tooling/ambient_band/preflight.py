#!/usr/bin/env python3
"""One fixed pricing slice: B13 primary [0,45), first 256 constructors only."""
from __future__ import annotations

import argparse
from fractions import Fraction
import gzip
import io
from itertools import islice
import time

from evidence import Inputs, Result
from geometry import (PERMS, atlas, determinant, gram, require, signed_word)
from verify import RECORD, binary_records, capture_binary, dictionary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    started = time.monotonic()
    inputs = Inputs(args.manifest)
    result = Result(args.output, "preflight-b13-first-256", inputs, 14)
    try:
        model = atlas(13)
        types, _ = dictionary(inputs)
        data = inputs.read("b13-000-045-binary")
        with gzip.GzipFile(fileobj=io.BytesIO(data)) as stream:
            prefix = stream.read(256 * RECORD.size)
        require(len(prefix) == 256 * RECORD.size, "short declared preflight slice")
        from geometry import connected_fours
        expected = islice(connected_fours(model["adjacency"], 0, 45), 256)
        g = gram(model["sparse"])
        journal = result.journal("raw-observations.jsonl")
        def observe(value, durable):
            result.observe(journal, value, durable=durable)
        independent = dependent = negatives = 0
        loop_start = time.monotonic()
        capture_binary(io.BytesIO(prefix), types, observe)
        result.flush()
        for ids, type_id, permutation, raw in binary_records(io.BytesIO(prefix), expected, types, lambda *_: None):
            det = determinant([[g[i][j] for j in ids] for i in ids])
            if type_id == 65535:
                require(det == 0, "preflight dependent mismatch")
                dependent += 1
            else:
                require(det > 0, "preflight independence mismatch")
                require(signed_word([model["sparse"][i] for i in ids], PERMS[permutation]) ==
                        tuple(types[type_id]["word"]), "preflight lattice witness mismatch")
                independent += 1
                negatives += Fraction(raw) <= 0
        loop_seconds = time.monotonic() - loop_start
        details = {"slice": "B13 primary [0,45), binary ordinals [0,256)",
                   "constructors": independent + dependent, "independent": independent,
                   "dependent": dependent, "raw_nonpositive": negatives,
                   "loop_seconds": loop_seconds, "seconds_per_constructor": loop_seconds / 256,
                   "total_seconds_before_receipt": time.monotonic() - started,
                   "linear_300000_constructor_projection_seconds": loop_seconds * 300000 / 256,
                   "projection_limit": "Prefix and filesystem costs vary; not a full-shard timing guarantee",
                   "not_executed": ["full source dictionary audit", "all B12 occurrences",
                                    "C support/incidence rosters", "complete B13/B14 streams", "rank5 preimages"],
                   "gate_acceptance": False}
        result.finish("PASS_PREFLIGHT_ONLY", details)
        print(details)
        return 0
    except Exception as error:
        result.finish("FAIL", {"error_type": type(error).__name__, "message": str(error)})
        raise


if __name__ == "__main__":
    raise SystemExit(main())
