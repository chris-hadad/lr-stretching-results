#!/usr/bin/env python3
"""Bounded independent Pro029 B13/B14 finite-gate verifier; stdlib only."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import gzip
import io
from itertools import combinations
import os
from pathlib import Path
import struct
import sys

from evidence import Inputs, JSONStream, Result, jsonlines, loads, read_result
from geometry import (EPSILON, PERMS, UNTOUCHED, affected_configurations, atlas,
                      canonical_word, connected, connected_fours, correction,
                      decode_word, determinant, dot, explicit_coordinate_map,
                      gram, lattice_index, matching_supports, require,
                      rhombus_preimages, signed_word, sparse_rows,
                      validate_templates)


SOURCE_COUNT = 440532
PART_SIZE = 10000
PARTS = (SOURCE_COUNT + PART_SIZE - 1) // PART_SIZE
INTERVALS = {13: ((0, 45), (45, 90), (90, 135), (135, 180), (180, 225), (225, 231)),
             14: ((0, 45), (45, 90), (90, 135), (135, 180), (180, 225), (225, 270))}
RECORD = struct.Struct("<5HB")


def ids_checked(value, q, size):
    require(isinstance(value, list) and len(value) == q, "wrong ID tuple length")
    require(all(type(i) is int and 0 <= i < size for i in value), "invalid normal ID")
    require(value == sorted(set(value)), "duplicate/unordered normal IDs")
    return tuple(value)


def check_atlas(body, model):
    require(body["rank"] == model["rank"], "source atlas rank")
    require(body["points"] == list(map(list, model["points"])), "source coordinate chart")
    require(body["normals"] == list(map(list, model["normals"])), "source direction atlas")


def save_geometry(result, model):
    result.write("geometry.json", {"rank": model["rank"], "points": model["points"],
                                   "normals": model["normals"], "full_rhombi": model["full"],
                                   "full_boundary_vertices_retained": True})


def dictionary(inputs):
    body = inputs.data("types")
    types = body["types"]
    require(len(types) == 5227, "source dictionary type count")
    require(body["source_sha256"] == inputs.manifest["members"]["b12"]["sha256"],
            "dictionary/source numerical body binding")
    require([item["id"] for item in types] == list(range(len(types))), "dictionary ID order")
    words = [tuple(item["word"]) for item in types]
    require(words == sorted(set(words)), "duplicate/unordered source class words")
    return types, dict((word, i) for i, word in enumerate(words))


def check_source_occurrence(item, ordinal, model, types, lookup):
    require(set(item) == {"ids", "index", "raw", "corrected", "type_source", "events"},
            "unknown/missing B12 record field")
    ids = ids_checked(item["ids"], 4, len(model["normals"]))
    rows = [model["sparse"][i] for i in ids]
    word, permutation = canonical_word(rows)
    require(word in lookup, "B12 source class absent from dictionary")
    type_id = lookup[word]
    source = types[type_id]
    require(signed_word(rows, PERMS[permutation]) == tuple(source["word"]),
            "B12 source isometry equation")
    require(Fraction(item["raw"]) == Fraction(source["raw"]), "B12 repeated raw mismatch")
    require(type(item["index"]) is int and item["index"] == source["index"],
            "B12 repeated index mismatch")
    is_representative = ordinal == source["source_ordinal"]
    if is_representative:
        require(item["ids"] == source["source_ids"], "source representative ordinal/IDs")
        require(item["type_source"] == source["source_type_reference"], "source type reference")
    return type_id, permutation, is_representative


def prepare(args, inputs, result):
    """One strict source-body pass; materialize immutable bounded data slices."""
    raw = inputs.read("b12")
    metadata = {}
    source_part = None
    adverse = result.journal("raw-adverse.jsonl")
    dependents = []
    previous = None
    negative = 0
    with io.TextIOWrapper(gzip.GzipFile(fileobj=io.BytesIO(raw)), encoding="utf-8") as stream:
        for key, ordinal, item in JSONStream(stream).object_items():
            if key == "records":
                if ordinal % PART_SIZE == 0:
                    if source_part is not None:
                        source_part.flush()
                        os.fsync(source_part.fileno())
                        source_part.close()
                    source_part = result.journal(f"source-{ordinal // PART_SIZE:03d}.jsonl")
                observation = {"ordinal": ordinal, "record": item}
                result.observe(source_part, observation)
                raw_value = Fraction(item["raw"])
                if raw_value <= 0:
                    result.observe(adverse, observation, durable=True)
                    negative += 1
                ids = ids_checked(item["ids"], 4, 195)
                require(previous is None or previous < ids, "duplicate/unordered B12 source occurrence")
                previous = ids
            elif key == "dependent":
                dependents.append(item)
            else:
                metadata[key] = item
    # All source raw observations are on disk before any geometry comparison.
    result.flush()
    model = atlas(12)
    save_geometry(result, model)
    check_atlas(metadata, model)
    require(set(metadata) == {"rank", "gate", "points", "normals", "supports",
                              "records_count", "dependent_count"}, "unknown/missing B12 top-level field")
    require(metadata["gate"] == "B", "source gate identity")
    require(metadata["records_count"] == SOURCE_COUNT, "complete B12 occurrence count")
    require(metadata["dependent_count"] == len(dependents) == 7095, "B12 dependent count")
    previous = None
    for item in dependents:
        ids = ids_checked(item, 4, len(model["normals"]))
        require(previous is None or previous < ids, "duplicate/unordered B12 dependent")
        previous = ids
        require(determinant(gram([model["sparse"][i] for i in ids])) == 0,
                "independent B12 dependent record")
    metadata["dependent"] = dependents
    result.write("source-metadata.json", metadata)
    return {"source_occurrences": SOURCE_COUNT, "parts": PARTS,
            "part_size": PART_SIZE, "dependent": len(dependents),
            "source_raw_nonpositive": negative,
            "numeric_scope": "Exact accepted B12 values; no Laurent recomputation"}


def verify_dictionary(args, inputs, result):
    types, lookup = dictionary(inputs)
    model = atlas(12)
    save_geometry(result, model)
    raw_journal = result.journal("raw-classes.jsonl")
    for item in types:
        result.observe(raw_journal, item, durable=Fraction(item["raw"]) <= 0)
    result.flush()
    journal = result.journal("classes.jsonl")
    histogram = Counter()
    source_ordinals = set()
    orbit_owner = {}
    for item in types:
        require(set(item) == {"word", "raw", "index", "source_ids", "source_ordinal",
                              "source_type_reference", "representative_normals", "id"},
                "unknown/missing source class field")
        canonical_rows = decode_word(item["word"])
        require(list(map(list, canonical_rows)) == item["representative_normals"],
                "source representative row/word mismatch")
        index = lattice_index(sparse_rows(canonical_rows))
        require(index > 0 and type(item["index"]) is int and index == item["index"],
                "source maximal-minor index")
        ids = ids_checked(item["source_ids"], 4, len(model["normals"]))
        rows = [model["sparse"][i] for i in ids]
        word, permutation = canonical_word(rows)
        require(word == tuple(item["word"]), "source original-row embedding")
        coordinate_map = explicit_coordinate_map(rows, PERMS[permutation], word)
        require(0 <= item["source_ordinal"] < SOURCE_COUNT and
                item["source_ordinal"] not in source_ordinals, "duplicate/bad representative ordinal")
        source_ordinals.add(item["source_ordinal"])
        require(isinstance(item["source_type_reference"], str) and item["source_type_reference"],
                "missing source provenance string")
        # A signed-coordinate cone can only own one dictionary ID.
        for p in PERMS:
            rotated = signed_word(sparse_rows(canonical_rows), p)
            require(rotated not in orbit_owner or orbit_owner[rotated] == item["id"],
                    "distinct IDs describe the same signed-coordinate class")
            orbit_owner[rotated] = item["id"]
        histogram[index] += 1
        result.observe(journal, {"kind": "checked-source-class", "type_id": item["id"],
                                "index": index, "source_permutation": permutation,
                                "coordinate_map": coordinate_map})
    require(histogram == Counter({1: 5133, 2: 91, 3: 3}), "source index spectrum")
    return {"classes": len(types), "index_histogram": dict(histogram),
            "representative_ordinals": len(source_ordinals),
            "ordinal_record_binding_pending": "all source stages"}


def verify_source(args, inputs, result):
    require(0 <= args.part < PARTS, "source part range")
    read_result(args.evidence / "prepare", inputs, "prepare")
    read_result(args.evidence / "dictionary", inputs, "dictionary")
    types, lookup = dictionary(inputs)
    model = atlas(12)
    start = args.part * PART_SIZE
    stop = min(start + PART_SIZE, SOURCE_COUNT)
    observed = result.journal("raw-and-bindings.jsonl")
    used, bound = set(), set()
    negatives = 0
    count = 0
    for entry in jsonlines(args.evidence / "prepare" / f"source-{args.part:03d}.jsonl"):
        result.observe(observed, {"kind": "raw", **entry},
                       durable=Fraction(entry["record"]["raw"]) <= 0)
        require(entry["ordinal"] == start + count and start + count < stop,
                "unknown/missing/duplicate/trailing source slice ordinal")
        type_id, permutation, representative = check_source_occurrence(
            entry["record"], entry["ordinal"], model, types, lookup)
        used.add(type_id)
        if representative:
            bound.add(type_id)
        negatives += Fraction(entry["record"]["raw"]) <= 0
        result.observe(observed, {"kind": "checked", "ordinal": entry["ordinal"],
                                "type_id": type_id, "permutation": permutation,
                                "representative": representative})
        count += 1
    require(count == stop - start, "missing source slice records")
    return {"part": args.part, "ordinal_interval": [start, stop], "count": count,
            "used_types": sorted(used), "bound_representatives": sorted(bound),
            "raw_nonpositive": negatives}


def audited_supports(inputs, model, body):
    templates = validate_templates(inputs.data("templates"), inputs.data("functionals"))
    supports = matching_supports(model, templates)
    require(len(supports) == 381, "complete matching-support count")
    supplied = {}
    for support in body["supports"]:
        require(set(support) == {"ids", "vector", "index", "template"}, "source support fields")
        ids = ids_checked(support["ids"], 3, len(model["normals"]))
        require(ids not in supplied, "duplicate supplied support")
        require(len(support["vector"]) == len(model["points"]), "supplied vector width")
        supplied[ids] = {"vector": dict((i, Fraction(x)) for i, x in enumerate(support["vector"])
                                        if Fraction(x)),
                         "index": support["index"], "template": support["template"]}
    require(supplied == supports, "missing/extra/mismatched geometric template match")
    return supports


def verify_affected(args, inputs, result):
    read_result(args.evidence / "dictionary", inputs, "dictionary")
    model = atlas(args.rank)
    save_geometry(result, model)
    body = inputs.data(f"c{args.rank}")
    raw_journal = result.journal("raw-observations.jsonl")
    for record in body["records"]:
        result.observe(raw_journal, record, durable=Fraction(record["raw"]) <= 0)
    result.flush()
    require(set(body) == {"rank", "gate", "points", "normals", "supports", "records", "dependent"},
            "unknown/missing C body field")
    require(body["gate"] == "C", "wrong C source gate")
    check_atlas(body, model)
    supports = audited_supports(inputs, model, body)
    expected = affected_configurations(model, supports)
    require(not body["dependent"], "unexpected dependent C source entry")
    supplied = {}
    for record in body["records"]:
        require(set(record) == {"ids", "index", "raw", "corrected", "type_source", "events"},
                "unknown/missing C record field")
        ids = ids_checked(record["ids"], 4, len(model["normals"]))
        require(ids not in supplied, "duplicate C affected occurrence")
        supplied[ids] = record
    require(list(supplied) == expected, "missing/extra/unordered complete affected occurrence")
    types, lookup = dictionary(inputs)
    checked = result.journal("checked.jsonl")
    incidences = 0
    connected_count = 0
    raw_nonpositive = 0
    raw_positive = 0
    zero_total_changes = 0
    minimum = None
    quotient_histogram = Counter()
    for ids in expected:
        record = supplied[ids]
        index, delta, events = correction(model, ids, supports)
        require(index == record["index"], "affected index mismatch")
        require(events == sorted(record["events"]), "missing/extra/wrong primitive facet event")
        raw = Fraction(record["raw"])
        corrected = raw + delta
        require(corrected == Fraction(record["corrected"]), "affected corrected rational mismatch")
        is_connected = connected(ids, model["adjacency"])
        type_id = None
        permutation = None
        if is_connected:
            word, permutation = canonical_word([model["sparse"][i] for i in ids])
            require(word in lookup, "affected connected source class missing")
            type_id = lookup[word]
            require(raw == Fraction(types[type_id]["raw"]) and index == types[type_id]["index"],
                    "affected connected source value/index mismatch")
        result.observe(checked, {"ids": list(ids), "raw": str(raw), "corrected": str(corrected),
                                 "index": index, "connected": is_connected, "events": events,
                                 "type_id": type_id, "permutation": permutation}, durable=corrected <= 0)
        require(corrected > 0, "nonpositive fully corrected affected cone")
        minimum = corrected if minimum is None else min(minimum, corrected)
        connected_count += is_connected
        incidences += len(events)
        raw_nonpositive += raw <= 0
        raw_positive += raw > 0
        zero_total_changes += delta == 0
        quotient_histogram.update(event[2] for event in events)
    require(len(expected) == 5808 and connected_count == 5436 and incidences == 7377,
            "complete affected/facet counts")
    require(minimum == EPSILON, "affected minimum mismatch")
    return {"rank": args.rank, "supports": len(supports), "affected": len(expected),
            "connected": connected_count, "disconnected": len(expected) - connected_count,
            "facet_incidences": incidences, "minimum_corrected": str(minimum),
            "raw_nonpositive": raw_nonpositive, "raw_positive": raw_positive,
            "zero_total_changes_retained": zero_total_changes,
            "primitive_quotient_histogram": dict(quotient_histogram)}


def capture_binary(stream, types, observe):
    """Persist every source-valued raw observation before the comparison pass."""
    offset = 0
    while True:
        data = stream.read(RECORD.size)
        if not data:
            return
        if len(data) != RECORD.size:
            observe({"offset": offset, "partial_hex": data.hex()}, True)
            return
        values = RECORD.unpack(data)
        type_id = values[4]
        raw = types[type_id]["raw"] if type_id < len(types) else None
        observe({"offset": offset, "ids": list(values[:4]), "type_id": type_id,
                 "permutation": values[5], "raw": raw},
                type_id == 65534 or raw is not None and Fraction(raw) <= 0)
        offset += RECORD.size


def binary_records(stream, expected, types, observe):
    """Strict record-by-record ordered stream contract, including both tails."""
    count = 0
    for ids in expected:
        data = stream.read(RECORD.size)
        if len(data) != RECORD.size:
            observe({"offset": count * RECORD.size, "partial_hex": data.hex()}, True)
            raise ValueError("missing or truncated binary record")
        values = RECORD.unpack(data)
        actual, type_id, permutation = values[:4], values[4], values[5]
        raw = types[type_id]["raw"] if type_id < len(types) else None
        observation = {"offset": count * RECORD.size, "ids": list(actual),
                       "type_id": type_id, "permutation": permutation, "raw": raw}
        observe(observation, type_id == 65534 or raw is not None and Fraction(raw) <= 0)
        require(actual == ids, "missing/extra/duplicate/unordered binary tuple")
        require(type_id == 65535 or 0 <= type_id < len(types), "unknown binary source type")
        require(0 <= permutation < 24, "invalid binary generator permutation")
        yield ids, type_id, permutation, raw
        count += 1
    extra = stream.read()
    if extra:
        observe({"offset": count * RECORD.size, "trailing_bytes": len(extra),
                 "trailing_prefix_hex": extra[:100].hex()}, True)
    require(not extra, "trailing binary stream entry or byte")


def verify_b(args, inputs, result):
    require((args.low, args.high) in INTERVALS[args.rank], "not one of the twelve frozen shards")
    read_result(args.evidence / "dictionary", inputs, "dictionary")
    read_result(args.evidence / f"c{args.rank}", inputs, f"c{args.rank}")
    model = atlas(args.rank)
    types, lookup = dictionary(inputs)
    affected = {}
    for record in jsonlines(args.evidence / f"c{args.rank}" / "checked.jsonl"):
        affected[tuple(record["ids"])] = record
    label = f"b{args.rank}-{args.low:03d}-{args.high:03d}"
    primary = inputs.data(label + "-metadata")
    require(inputs.read(label + "-unknown") == b"", "nonempty provider unknown stream")
    stream_bytes = inputs.read(label + "-binary")
    raw_journal = result.journal("raw-observations.jsonl")
    adverse = result.journal("raw-adverse.jsonl")
    gram_matrix = gram(model["sparse"])
    counts = Counter()
    used = set()
    own_adverse = []
    minimum_raw = minimum_untouched = minimum_corrected = None
    witness_untouched = witness_corrected = None
    expected = connected_fours(model["adjacency"], args.low, args.high)

    def observe(value, durable):
        result.observe(raw_journal, value, durable=durable)
        if value.get("raw") is not None and Fraction(value["raw"]) <= 0:
            result.observe(adverse, value, durable=True)

    with gzip.GzipFile(fileobj=io.BytesIO(stream_bytes)) as stream:
        capture_binary(stream, types, observe)
    result.flush()
    with gzip.GzipFile(fileobj=io.BytesIO(stream_bytes)) as stream:
        for ids, type_id, permutation, raw_text in binary_records(stream, expected, types, lambda *_: None):
            counts["constructors"] += 1
            det = determinant([[gram_matrix[i][j] for j in ids] for i in ids])
            if type_id == 65535:
                require(det == 0, "independent constructor labeled dependent")
                require(ids not in affected, "dependent affected entry")
                counts["dependent"] += 1
                continue
            require(det > 0, "dependent constructor labeled independent")
            rows = [model["sparse"][i] for i in ids]
            # Equality includes every repeated column and gives an integer
            # signed-coordinate bijection to the checked original B12 class.
            require(signed_word(rows, PERMS[permutation]) == tuple(types[type_id]["word"]),
                    "stored signed-coordinate lattice-isometry witness fails")
            counts["independent"] += 1
            used.add(type_id)
            raw = Fraction(raw_text)
            minimum_raw = raw if minimum_raw is None else min(minimum_raw, raw)
            if raw <= 0:
                counts["raw_nonpositive_occurrences"] += 1
                own_adverse.append((ids, type_id, raw))
                require(ids in affected, "untouched nonpositive raw cone")
            if ids in affected:
                c = affected[ids]
                require(Fraction(c["raw"]) == raw and c["index"] == types[type_id]["index"],
                        "B/C raw source value/index disagreement")
                require(c["connected"], "connected B tuple flagged disconnected in C")
                corrected = Fraction(c["corrected"])
                counts["affected_connected"] += 1
            else:
                corrected = raw
                counts["untouched_independent"] += 1
                if minimum_untouched is None or raw < minimum_untouched:
                    minimum_untouched = raw
                    witness_untouched = {"ids": list(ids), "type_id": type_id, "raw": str(raw)}
            if minimum_corrected is None or corrected < minimum_corrected:
                minimum_corrected = corrected
                witness_corrected = {"ids": list(ids), "type_id": type_id, "corrected": str(corrected)}
            require(corrected >= EPSILON, "corrected value below claimed exact minimum")
    # Persist every own raw record before loading/comparing provider adverse data.
    provider_adverse = []
    for line in inputs.read(label + "-adverse").decode("utf-8").splitlines():
        entry = loads(line)
        require(entry["rank"] == args.rank and entry["original_lattice_dimension"] == len(model["points"]),
                "provider adverse object identity")
        provider_adverse.append((tuple(entry["ids"]), entry["type_id"], Fraction(entry["raw"])))
    require(provider_adverse == own_adverse, "missing/duplicate/extra provider adverse observation")
    require(primary["rank"] == args.rank and primary["min_id_interval"] == [args.low, args.high],
            "primary shard identity")
    for key in ("constructors", "independent", "dependent", "raw_nonpositive_occurrences"):
        require(primary[key] == counts[key], "primary count mismatch: " + key)
    require(primary["unknown"] == 0 and primary["record_bytes"] == RECORD.size, "primary unknown/width")
    require(primary["used_type_ids"] == sorted(used), "primary class-use roster")
    require(Fraction(primary["minimum_raw"]) == minimum_raw, "primary minimum raw")
    result.write("minimum-witnesses.json", {"untouched": witness_untouched, "corrected": witness_corrected})
    return {"rank": args.rank, "min_id_interval": [args.low, args.high],
            **dict(counts), "used_types": sorted(used),
            "minimum_raw": str(minimum_raw) if minimum_raw is not None else None,
            "minimum_untouched": str(minimum_untouched) if minimum_untouched is not None else None,
            "minimum_corrected": str(minimum_corrected) if minimum_corrected is not None else None,
            "isometry_checks": counts["independent"]}


def verify_rank5(args, inputs, result):
    model = atlas(5)
    save_geometry(result, model)
    body = inputs.data("rank5")
    raw = result.journal("source-raw-exceptions.jsonl")
    for record in body["checks"]:
        result.observe(raw, record, durable=True)
    result.flush()
    supplied = {}
    values = {}
    for record in body["checks"]:
        ids = ids_checked(record["ids"], 4, len(model["normals"]))
        value = Fraction(record["raw"])
        require(value < 0, "nonnegative source exception")
        require(ids not in values or values[ids] == value, "inconsistent source exception raw")
        values[ids] = value
        key = (ids, tuple(tuple(tuple(vertex) for vertex in row) for row in record["full_rhombi"]))
        require(key not in supplied, "duplicate source full-rhombus preimage")
        supplied[key] = tuple(record["boundary_gaps"])
    derived = {}
    checked = result.journal("checked-preimages.jsonl")
    for ids in sorted(values):
        require(connected(ids, model["adjacency"]), "disconnected source exception")
        require(determinant(gram([model["sparse"][i] for i in ids])) > 0, "dependent exception")
        for full_rows, gaps in rhombus_preimages(model, ids):
            derived[(ids, full_rows)] = gaps
            result.observe(checked, {"ids": list(ids), "full_rhombi": full_rows, "gaps": gaps})
            require(max(gaps) <= 1, "liftable cap-two exception preimage")
    require(derived == supplied, "missing/extra/mismatched full-rhombus preimage")
    require(len(values) == 132 and len(derived) == 192, "rank-five exception coverage")
    return {"negative_source_tuples": len(values), "full_preimages": len(derived),
            "maximum_gap": max(max(gaps) for gaps in derived.values()),
            "scope": "Complete preimages of accepted source exceptions; no new BV sign census"}


def aggregate(args, inputs, result):
    expected = ["prepare", "dictionary", "rank5", "c13", "c14"]
    expected += [f"source-{i:03d}" for i in range(PARTS)]
    expected += [f"b{n}-{lo:03d}-{hi:03d}" for n in (13, 14) for lo, hi in INTERVALS[n]]
    receipts = {}
    for name in expected:
        receipts[name] = read_result(args.evidence / name, inputs, name)
    source = [receipts[f"source-{i:03d}"]["details"] for i in range(PARTS)]
    for i, entry in enumerate(source):
        require(entry["part"] == i and entry["ordinal_interval"] ==
                [i * PART_SIZE, min((i + 1) * PART_SIZE, SOURCE_COUNT)], "source slice cover")
    require(sum(x["count"] for x in source) == SOURCE_COUNT, "source total coverage")
    bound = [i for entry in source for i in entry["bound_representatives"]]
    require(sorted(bound) == list(range(5227)), "incomplete/duplicate source representative bindings")
    require(set().union(*(set(x["used_types"]) for x in source)) == set(range(5227)),
            "source dictionary has unused classes")
    require(sum(x["raw_nonpositive"] for x in source) == 132, "source adverse coverage")
    ranks = []
    for n in (13, 14):
        shards = [receipts[f"b{n}-{lo:03d}-{hi:03d}"]["details"] for lo, hi in INTERVALS[n]]
        for (lo, hi), item in zip(INTERVALS[n], shards):
            require(item["rank"] == n and item["min_id_interval"] == [lo, hi], "B shard disjoint cover")
        totals = {key: sum(x.get(key, 0) for x in shards) for key in
                  ("constructors", "independent", "dependent", "untouched_independent",
                   "affected_connected", "raw_nonpositive_occurrences", "isometry_checks")}
        expected_totals = ((564252, 556314, 7938, 550878) if n == 13 else
                           (694377, 685593, 8784, 680157))
        require(tuple(totals[k] for k in ("constructors", "independent", "dependent", "untouched_independent"))
                == expected_totals, "B full-rank count mismatch")
        require(totals["affected_connected"] == 5436 and totals["raw_nonpositive_occurrences"] == 132,
                "B affected/adverse full-rank count")
        require(totals["isometry_checks"] == totals["independent"], "missing isometry occurrence")
        require(set().union(*(set(x["used_types"]) for x in shards)) == set(range(5227)),
                "not all B12 classes used")
        untouched = min(Fraction(x["minimum_untouched"]) for x in shards if x["minimum_untouched"] is not None)
        corrected = min(Fraction(x["minimum_corrected"]) for x in shards if x["minimum_corrected"] is not None)
        require(untouched == UNTOUCHED and corrected == EPSILON, "full-rank exact minima")
        ranks.append({"rank": n, **totals, "minimum_untouched": str(untouched),
                      "minimum_corrected": str(corrected)})
    require(UNTOUCHED - EPSILON == Fraction(1, 492187500000), "exact minimum separation")
    result.write("required-stage-bindings.json", {
        name: {"files": receipt["files"], "details": receipt["details"]}
        for name, receipt in receipts.items()})
    return {"finite_gate_predicates": "PASS", "ranks": ranks, "required_stages": len(expected),
            "source_boundary": "Accepted complete B12/C numerical values; no Laurent recomputation",
            "claim_boundary": "Finite normal gate only. Root owns analytic proof and claim integration."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("prepare", "dictionary", "source", "affected", "b", "rank5", "aggregate"))
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--seconds", type=float, default=110)
    parser.add_argument("--part", type=int)
    parser.add_argument("--rank", type=int, choices=(13, 14))
    parser.add_argument("--low", type=int)
    parser.add_argument("--high", type=int)
    args = parser.parse_args()
    require(0 < args.seconds <= 115, "child stage limit must be at most 115 seconds")
    if args.stage in ("source", "affected", "b", "aggregate"):
        require(args.evidence is not None, "--evidence required")
    if args.stage in ("affected", "b"):
        require(args.rank is not None, "--rank required")
    if args.stage == "source":
        require(args.part is not None, "--part required")
    if args.stage == "b":
        require(args.low is not None and args.high is not None, "--low and --high required")
    stage_id = args.stage
    if args.stage == "source":
        stage_id = f"source-{args.part:03d}"
    elif args.stage == "affected":
        stage_id = f"c{args.rank}"
    elif args.stage == "b":
        stage_id = f"b{args.rank}-{args.low:03d}-{args.high:03d}"
    inputs = Inputs(args.manifest)
    result = Result(args.output, stage_id, inputs, args.seconds)
    try:
        operation = {"prepare": prepare, "dictionary": verify_dictionary, "source": verify_source,
                     "affected": verify_affected, "b": verify_b, "rank5": verify_rank5,
                     "aggregate": aggregate}[args.stage]
        details = operation(args, inputs, result)
        receipt = result.finish("PASS", details)
    except Exception as error:
        receipt = result.finish("FAIL", {"error_type": type(error).__name__, "message": str(error)})
        print(receipt["details"], file=sys.stderr)
        return 1
    print({"stage": stage_id, "status": receipt["status"], "elapsed_seconds": receipt["elapsed_seconds"]})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
