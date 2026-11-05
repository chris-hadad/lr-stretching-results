"""Exact source-function closure; no old roster execution or private file input."""
from __future__ import annotations

import argparse

from collections import Counter, deque

from fractions import Fraction as Q

from functools import lru_cache

import hashlib

from itertools import combinations, permutations

import json

from math import factorial, gcd, lcm, prod

import os

from pathlib import Path

import re

import sys

import time

class Invalid(ValueError):
    pass

class Nongeneric(Invalid):
    pass

def need(condition, message):
    if not condition:
        raise Invalid(message)

def integer(x):
    need(type(x) is int, "Expected integer, excluding bool")
    return x

def rational(x):
    need(type(x) is int or isinstance(x, str) and re.fullmatch(r"[+-]?\d+(?:/[1-9]\d*)?", x),
         "Expected exact rational string or integer")
    return Q(x)

def ivec(v, n=None):
    need(isinstance(v, (list, tuple)) and (n is None or len(v) == n), "Integer vector shape mismatch")
    return tuple(integer(x) for x in v)

def imat(a, m, n):
    need(isinstance(a, (list, tuple)) and len(a) == m, "Integer matrix height mismatch")
    return tuple(ivec(row, n) for row in a)

def dot(a, b):
    need(len(a) == len(b), "Dot product shape mismatch")
    return sum(x * y for x, y in zip(a, b))

def transpose(a):
    return tuple(zip(*a))

def multiply(a, b):
    return tuple(tuple(dot(row, col) for col in transpose(b)) for row in a)

def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))

def det(a):
    n = len(a)
    need(all(len(row) == n for row in a), "Determinant requires a square matrix")
    if n == 0:
        return 1
    if n == 1:
        return a[0][0]
    if n == 2:
        return a[0][0] * a[1][1] - a[0][1] * a[1][0]
    return sum((-1) ** j * a[0][j] * det([row[:j] + row[j + 1:] for row in a[1:]]) for j in range(n))

def inverse(a):
    n = len(a)
    need(n and all(len(row) == n for row in a), "Inverse requires a nonempty square matrix")
    work = [[Q(x) for x in row] + [Q(i == j) for j in range(n)] for i, row in enumerate(a)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if work[i][j]), None)
        need(pivot is not None, "Singular matrix")
        work[j], work[pivot] = work[pivot], work[j]
        divisor = work[j][j]
        work[j] = [x / divisor for x in work[j]]
        for i in range(n):
            if i != j and work[i][j]:
                multiplier = work[i][j]
                work[i] = [x - multiplier * y for x, y in zip(work[i], work[j])]
    return tuple(tuple(row[n:]) for row in work)

def exact_integers(a):
    need(all(Q(x).denominator == 1 for row in a for x in row), "Expected integral coordinates")
    return tuple(tuple(int(x) for x in row) for row in a)

def index(rows):
    k, n = len(rows), len(rows[0])
    return gcd(*(det(tuple(tuple(row[j] for j in cols) for row in rows)) for cols in combinations(range(n), k)))

def primitive(v):
    divisor = gcd(*v)
    need(divisor > 0, "Zero vector has no primitive direction")
    return tuple(x // divisor for x in v)

def normal_list(value, dimension=4):
    need(isinstance(value, list) and value, "Empty normal list")
    normals = tuple(ivec(v, dimension) for v in value)
    need(normals == tuple(sorted(set(normals))), "Normals must be distinct and lexicographically ordered")
    need(all(gcd(*v) == 1 for v in normals), "A normal is zero or nonprimitive")
    return normals

def primitive_row_reduction(v):
    """Euclidean column subtraction/exchange: v * P = (1,0,...,0)."""
    need(gcd(*v) == 1, "Primitive row required")
    n = len(v)
    values, p = list(v), [list(row) for row in eye(n)]
    for j in range(1, n):
        while values[j]:
            quotient = values[0] // values[j]
            for row in p:
                row[0] -= quotient * row[j]
                row[0], row[j] = row[j], row[0]
            values[0], values[j] = values[j], values[0] - quotient * values[j]
    if values[0] < 0:
        values[0] = -values[0]
        for row in p:
            row[0] = -row[0]
    p = tuple(map(tuple, p))
    need(tuple(dot(v, col) for col in transpose(p)) == (1,) + (0,) * (n - 1), "Integer reduction identity failed")
    need(abs(det(p)) == 1, "Integer reduction is not unimodular")
    return p

def kernel_basis(v):
    basis = transpose(primitive_row_reduction(v))[1:]
    need(index(basis) == 1 and all(dot(v, row) == 0 for row in basis), "Kernel basis is not saturated")
    return basis

def coordinates(rows, basis):
    dimension = len(basis)
    cols = next((cols for cols in combinations(range(len(basis[0])), dimension)
                 if det(tuple(tuple(row[j] for j in cols) for row in basis))), None)
    need(cols is not None, "Dependent lattice basis")
    square = tuple(tuple(row[j] for j in cols) for row in basis)
    restricted = tuple(tuple(row[j] for j in cols) for row in rows)
    result = exact_integers(multiply(restricted, inverse(square)))
    need(multiply(result, basis) == rows, "Integer basis does not represent the original rows")
    return result

def primitive_dual_rays(a):
    rays = []
    for column in transpose(inverse(a)):
        denominator = lcm(*(x.denominator for x in column))
        rays.append(primitive(tuple(int(x * denominator) for x in column)))
    rays = tuple(rays)
    scales = tuple(dot(a[i], rays[i]) for i in range(len(a)))
    need(all(k > 0 for k in scales), "Wrong primitive tangent-ray orientation")
    need(all(dot(a[i], rays[j]) == (scales[i] if i == j else 0)
             for i in range(len(a)) for j in range(len(a))), "Tangent rays are not dual to the normals")
    return rays, scales

def parallelepiped(rays):
    """Enumerate the entire finite quotient using unit-coordinate generators.

    The residues are R^-1 Z^d modulo Z^d. Closure under all standard lattice
    generators, together with the determinant index, certifies completeness.
    This uses no geometric bounding-box scan and no returned point roster.
    """
    dimension = len(rays)
    r = transpose(rays)
    volume = abs(det(r))
    need(type(volume) is int and 0 < volume <= 100000, "Parallelepiped index outside supported finite domain")
    generators = transpose(inverse(r))
    zero = (Q(0),) * dimension
    seen, queue = {zero}, deque([zero])
    while queue:
        residue = queue.popleft()
        for generator in generators:
            candidate = tuple((x + y) % 1 for x, y in zip(residue, generator))
            if candidate not in seen:
                seen.add(candidate)
                queue.append(candidate)
                need(len(seen) <= volume, "Finite quotient exceeds its determinant index")
    need(len(seen) == volume, "Incomplete parallelepiped residue group")
    points = exact_integers(tuple(tuple(dot(row, residue) for row in r) for residue in seen))
    need(len(set(points)) == volume, "Duplicated parallelepiped lattice point")
    return tuple(sorted(points))

def laurent_coefficient(rays, points, covector, power):
    """Expand the full numerator times z^d / product(1-exp(z*a_i))."""
    degree = len(rays) + power
    need(0 <= degree <= 3, "Laurent request exceeds the independently implemented degree-three expansion")
    denominator = [Q(1)] + [Q(0)] * degree
    for ray in rays:
        a = dot(covector, ray)
        if not a:
            raise Nongeneric("Covector vanishes on a generating ray")
        factor = [-Q(1) / a, Q(1, 2), -Q(a) / 12, Q(0)]
        denominator = [sum((denominator[j] * factor[k - j] for j in range(k + 1)), Q(0))
                       for k in range(degree + 1)]
    numerator = [sum((Q(dot(covector, point)) ** k for point in points), Q(0)) / factorial(k)
                 for k in range(degree + 1)]
    return sum((numerator[k] * denominator[degree - k] for k in range(degree + 1)), Q(0))

def metric_gram(rows, weights):
    need(len(weights) == 5 and all(x > 0 for x in weights[:4]) and weights[4] >= 0,
         "Metric must have four positive diagonal weights and nonnegative common weight")
    return tuple(tuple(sum(weights[k] * u[k] * v[k] for k in range(4)) +
                       weights[4] * sum(u) * sum(v) for v in rows) for u in rows)

def metric_dot(a, metric, b):
    return dot(a, tuple(dot(row, b) for row in metric))

def edge_quotient(ray, others):
    # If ray * P=e_0, then V=P^-T has primitive ray as its first column.
    p = primitive_row_reduction(ray)
    v = exact_integers(transpose(inverse(p)))
    need(transpose(v)[0] == ray, "Primitive-ray completion failed")
    inverse_v = transpose(p)
    projected = tuple(primitive(tuple(dot(row, other) for row in inverse_v[1:])) for other in others)
    return v, projected, parallelepiped(projected)

def cone_geometry(normals):
    need(len(normals) == 3 and all(len(row) == 4 and gcd(*row) == 1 for row in normals),
         "Expected three primitive normals in Z^4")
    normal_index = index(normals)
    need(normal_index > 0, "Dependent normal triple")
    annihilator = primitive(tuple((-1) ** j * det(tuple(tuple(row[k] for k in range(4) if k != j)
                                                        for row in normals)) for j in range(4)))
    basis = kernel_basis(annihilator)
    a = coordinates(normals, basis)
    rays, scales = primitive_dual_rays(a)
    need(abs(det(a)) == normal_index, "Normal-lattice index mismatch")
    for i in range(3):
        pair_index = index(tuple(normals[j] for j in range(3) if j != i))
        need(normal_index % pair_index == 0 and scales[i] == normal_index // pair_index,
             "Primitive tangent-ray scale/index identity failed")
    facets = {pair: index(tuple(rays[i] for i in pair)) for pair in combinations(range(3), 2)}
    need(all(normal_index * qij == scales[i] * scales[j] for (i, j), qij in facets.items()),
         "Primitive tangent facet index identity failed")
    return {"normal_index": normal_index, "basis": basis, "normal_coordinates": a,
            "rays": rays, "scales": scales, "points": parallelepiped(rays), "facet_indices": facets,
            "edges": [edge_quotient(rays[i], tuple(rays[j] for j in range(3) if j != i)) for i in range(3)]}

def cone_constant(geometry, metric, covector):
    rays, points = geometry["rays"], geometry["points"]
    s0 = laurent_coefficient(rays, points, covector, 0)
    edge_sum = Q(0)
    for i, (v, projected, quotient_points) in enumerate(geometry["edges"]):
        a = dot(covector, rays[i])
        if not a:
            raise Nongeneric("Covector vanishes on an edge")
        rotated = multiply(multiply(transpose(v), metric), v)
        xi_basis = tuple(dot(covector, col) for col in transpose(v))
        quotient_xi = tuple(xi_basis[j] - xi_basis[0] * rotated[0][j] / rotated[0][0] for j in (1, 2))
        # The first BV jet of this full 2-cone equals its first discrete jet:
        # the transverse ray's quadratic Bernoulli coefficient is zero.
        first_jet = laurent_coefficient(projected, quotient_points, quotient_xi, 1)
        expected_jet = -sum((dot(quotient_xi, ray) for ray in projected), Q(0)) / 24
        need(first_jet == expected_jet, "Indexed two-cone first-jet identity failed")
        edge_sum += -first_jet / a
    # Facet contributions need the zero quadratic ray coefficient; the full
    # cone integral is homogeneous of degree -3 and contributes no constant.
    value = s0 - edge_sum
    a = tuple(dot(covector, ray) for ray in rays)
    metricless_edges = sum((Q(a[j]) / (24 * geometry["facet_indices"][tuple(sorted((i, j)))] * a[i])
                            for i in range(3) for j in range(3) if i != j), Q(0))
    return value, s0 - metricless_edges

def generic_cone_values(geometry, metric):
    values = []
    for k in range(2, 201):
        xi = (1, k, k * k)
        try:
            value, constant = cone_constant(geometry, metric, xi)
        except Nongeneric:
            continue
        values.append((xi, value, constant))
        if len(values) == 2:
            break
    need(len(values) == 2, "No two generic covectors within the supported search window")
    need(values[0][1:] == values[1][1:], "Cone constant depends on the generic covector")
    return values
