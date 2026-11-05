"""Strict data readers and exclusive, hash-bound stage results."""
from __future__ import annotations

import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import signal
import sys
import time
import zipfile

from geometry import require


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON key: " + key)
        result[key] = value
    return result


DECODER = json.JSONDecoder(object_pairs_hook=unique_object,
                           parse_constant=lambda value: (_ for _ in ()).throw(
                               ValueError("non-finite JSON number: " + value)))


def loads(value):
    if isinstance(value, bytes):
        value = value.decode("utf-8")
    result, end = DECODER.raw_decode(value, len(value) - len(value.lstrip()))
    require(not value[end:].strip(), "trailing JSON content")
    return result


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return {"bytes": Path(path).stat().st_size, "sha256": h.hexdigest()}


def bytes_digest(value):
    return {"bytes": len(value), "sha256": hashlib.sha256(value).hexdigest()}


def serialized(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


class Inputs:
    def __init__(self, manifest):
        self.path = Path(manifest).resolve()
        self.manifest = loads(self.path.read_bytes())
        self.identity = digest(self.path)["sha256"]
        self.used = {}
        for name, expected in self.manifest["code"].items():
            require(digest(Path(__file__).parent / name) == expected,
                    "changed frozen verifier code: " + name)

    def path_for(self, role):
        item = self.manifest["files"][role]
        path = Path(item["path"])
        if not path.is_absolute():
            path = self.path.parent / path
        require(digest(path) == {k: item[k] for k in ("bytes", "sha256")},
                "input hash mismatch: " + role)
        self.used[role] = item["sha256"]
        return path

    def read(self, role):
        if role in self.manifest["files"]:
            return self.path_for(role).read_bytes()
        item = self.manifest["members"][role]
        path = self.path_for(item["archive"])
        with zipfile.ZipFile(path) as archive:
            names = [entry.filename for entry in archive.infolist()]
            require(names.count(item["member"]) == 1, "missing/duplicate ZIP member")
            value = archive.read(item["member"])
        require(bytes_digest(value) == {k: item[k] for k in ("bytes", "sha256")},
                "ZIP member binding mismatch: " + role)
        self.used[role] = item["sha256"]
        return value

    def data(self, role):
        value = self.read(role)
        item = self.manifest["files"].get(role, self.manifest["members"].get(role))
        if item.get("gzip"):
            value = gzip.decompress(value)
        return loads(value)


class JSONStream:
    """Incremental strict top-level object reader, streaming named arrays.

    No regular expression or bracket splitting is used. JSONDecoder handles
    strings/escapes/nested objects; explicit delimiters reject truncated tails.
    """
    def __init__(self, stream):
        self.stream = stream
        self.buffer = ""
        self.pos = 0
        self.eof = False

    def fill(self):
        self.buffer = self.buffer[self.pos:]
        self.pos = 0
        block = self.stream.read(65536)
        if not block:
            self.eof = True
        self.buffer += block

    def peek(self):
        while True:
            while self.pos < len(self.buffer) and self.buffer[self.pos].isspace():
                self.pos += 1
            if self.pos < len(self.buffer):
                return self.buffer[self.pos]
            if self.eof:
                return ""
            self.fill()

    def token(self, expected):
        require(self.peek() == expected, "expected JSON delimiter " + expected)
        self.pos += 1

    def value(self):
        require(bool(self.peek()), "missing JSON value")
        while True:
            try:
                result, end = DECODER.raw_decode(self.buffer, self.pos)
                # A number token may be split across buffer boundaries.
                if end == len(self.buffer) and not self.eof:
                    self.fill()
                    continue
                self.pos = end
                return result
            except json.JSONDecodeError:
                if self.eof:
                    raise
                self.fill()

    def object_items(self, streamed=("records", "dependent")):
        self.token("{")
        seen = set()
        first = True
        while self.peek() != "}":
            if not first:
                self.token(",")
            first = False
            key = self.value()
            require(isinstance(key, str) and key not in seen, "duplicate/bad top-level key")
            seen.add(key)
            self.token(":")
            if key not in streamed:
                yield key, None, self.value()
                continue
            self.token("[")
            ordinal = 0
            if self.peek() != "]":
                while True:
                    yield key, ordinal, self.value()
                    ordinal += 1
                    if self.peek() == "]":
                        break
                    self.token(",")
            self.token("]")
            yield key + "_count", None, ordinal
        self.token("}")
        require(self.peek() == "", "trailing stream entries")


def jsonlines(path):
    with Path(path).open(encoding="utf-8") as stream:
        for line in stream:
            require(bool(line.strip()), "empty JSONL entry")
            yield loads(line)


class Result:
    def __init__(self, output, stage, inputs, seconds):
        self.path = Path(output).resolve()
        self.path.mkdir(parents=True, exist_ok=False)
        self.stage = stage
        self.inputs = inputs
        self.started = time.monotonic()
        self.seconds = seconds
        self.handles = []
        self.write("START.json", {"stage": stage, "manifest_sha256": inputs.identity,
                                  "seconds": seconds, "pid": os.getpid(),
                                  "python_executable": sys.executable, "python_version": sys.version})
        signal.signal(signal.SIGALRM, self.timeout)
        signal.setitimer(signal.ITIMER_REAL, seconds)

    def timeout(self, *_):
        raise TimeoutError("stage wall deadline exceeded")

    def write(self, name, value):
        with (self.path / name).open("x", encoding="utf-8") as stream:
            stream.write(serialized(value) + "\n")
            stream.flush()
            os.fsync(stream.fileno())

    def journal(self, name):
        stream = (self.path / name).open("x", encoding="utf-8")
        self.handles.append(stream)
        return stream

    def observe(self, stream, value, durable=False):
        stream.write(serialized(value) + "\n")
        if durable:
            stream.flush()
            os.fsync(stream.fileno())

    def flush(self):
        for stream in self.handles:
            if not stream.closed:
                stream.flush()
                os.fsync(stream.fileno())
                stream.close()

    def finish(self, verdict, details):
        self.flush()
        signal.setitimer(signal.ITIMER_REAL, 0)
        files = {p.name: digest(p) for p in sorted(self.path.iterdir()) if p.is_file()}
        receipt = {"status": verdict, "stage": self.stage,
                   "manifest_sha256": self.inputs.identity,
                   "input_bindings": self.inputs.used,
                   "elapsed_seconds": time.monotonic() - self.started,
                   "files": files, "details": details}
        self.write("RESULT.json", receipt)
        return receipt


def read_result(path, inputs, expected_stage):
    path = Path(path)
    receipt = loads((path / "RESULT.json").read_bytes())
    require(receipt["status"] == "PASS", "upstream stage did not pass")
    require(receipt["manifest_sha256"] == inputs.identity, "stale result manifest")
    require(receipt["stage"] == expected_stage, "wrong result stage")
    for name, expected in receipt["files"].items():
        require(Path(name).name == name, "nonlocal result artifact")
        require(digest(path / name) == expected, "changed upstream artifact: " + name)
    expected_names = set(receipt["files"]) | {"RESULT.json"}
    require({p.name for p in path.iterdir()} == expected_names,
            "unknown/missing upstream result artifacts")
    return receipt
