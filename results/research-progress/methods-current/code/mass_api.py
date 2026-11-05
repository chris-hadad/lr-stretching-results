"""Exact source-function closure; no old roster execution or private file input."""
from __future__ import annotations

import argparse

import copy

import hashlib

import itertools

import json

import math

from pathlib import Path

import resource

import time

from collections import Counter, defaultdict

from fractions import Fraction

class Refusal(ValueError):
    pass

def need(ok, reason):
    if not ok:
        raise Refusal(reason)

def encoded(obj):
    return (json.dumps(obj, sort_keys=True, separators=(',', ':')) + '\n').encode()

def mass(n):
    return sum(max(x, 0) for x in n), sum(max(-x, 0) for x in n)

def admissible(n, primitive=True, bound=2):
    return max(mass(n)) <= bound and (not primitive or math.gcd(*n) == 1)

def extended(n):
    return (*n, -sum(n))

def l1(n):
    return sum(abs(x) for x in n)

def alphabet_pairs(alphabet, primitive):
    buckets = defaultdict(list)
    for n in alphabet:
        need(admissible(n, primitive=primitive), 'complete finite alphabet member')
        need(l1(extended(n)) == 2 * max(mass(n)) <= 4, 'extended zero-sum mass identity')
        buckets[tuple(x % 4 for x in n)].append(n)
    counts = Counter()
    equality = []
    chain = hashlib.sha256()
    for residue in sorted(buckets):
        opposite = tuple((-x) % 4 for x in residue)
        if opposite not in buckets or residue > opposite:
            continue
        left, right = buckets[residue], buckets[opposite]
        pairs = itertools.combinations_with_replacement(left, 2) if residue == opposite else itertools.product(left, right)
        for n, m in pairs:
            total = tuple(a+b for a, b in zip(n, m))
            need(all(x % 4 == 0 for x in total), 'full residue bucket pair property')
            u = tuple(x // 4 for x in total)
            counts['all_divisible_pairs_with_replacement'] += 1
            chain.update(encoded([n, m, u]))
            if not any(u):
                counts['zero_sum_pairs'] += 1
                continue
            counts['nonzero_divisible_pairs'] += 1
            need(n == m == tuple(2*x for x in u), 'stronger equality classification n=m=2u')
            nu, mu, uu = extended(n), extended(m), extended(u)
            need(l1(nu) == l1(mu) == 4 and l1(uu) == 2 and
                 sorted(x for x in uu if x) == [-1, 1], 'entire extended triangle equality chain')
            need(math.gcd(*n) == math.gcd(*m) == 2, 'nonprimitive equality witnesses')
            equality.append(dict(n=n, m=m, u=u))
            need(not primitive, 'primitive forbidden pair cannot occur')
    counts['nonzero_divisible_pairs'] += 0
    return dict(alphabet_size=len(alphabet), residue_buckets=len(buckets), pair_counts=dict(counts),
        all_unordered_pairs_with_replacement=math.comb(len(alphabet)+1, 2),
        distinct_nonzero_divisible_pairs=0, ordered_bucket_pairs_sha256=chain.hexdigest(),
        equality_witnesses=equality)
