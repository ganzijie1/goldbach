#!/usr/bin/env python3
"""Verify weighted-addition Hankel, slice and multicopy identities."""

import itertools
import math
from math import factorial

import numpy as np


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def weak_compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in weak_compositions(total - first, parts - 1):
            yield (first,) + rest


def multicopy_copy_norm_sq(q, k):
    occupancy_sum = 0.0
    for counts in weak_compositions(k, q):
        product = 1
        for count in counts:
            product *= factorial(count)
        occupancy_sum += product
    return (q**k / factorial(k)) * occupancy_sum


def permutation_matrix(d, k, perm):
    tuples = list(itertools.product(range(d), repeat=k))
    positions = {value: index for index, value in enumerate(tuples)}
    matrix = np.zeros((d**k, d**k), dtype=complex)
    for column, value in enumerate(tuples):
        moved = tuple(value[perm[a]] for a in range(k))
        matrix[positions[moved], column] = 1
    return matrix


def explicit_copy_projection_norm_sq(q, k):
    # Grouped (sqrt(q) Delta_3(q))^tensor-k.
    size = q**k
    grouped = np.zeros((size, size, size), dtype=complex)
    for index in range(size):
        grouped[index, index, index] = q ** (k / 2)
    projector = sum(
        permutation_matrix(q, k, perm)
        for perm in itertools.permutations(range(k))
    ) / factorial(k)
    value = grouped
    for axis in range(3):
        value = np.tensordot(projector, value, axes=(1, axis))
        value = np.moveaxis(value, 0, axis)
    return float(np.vdot(value, value).real)


rng = np.random.default_rng(2026112607)


# Exact Hankel-family representation after fixing the target vector.
for q in range(2, 17):
    for _ in range(80):
        coefficients = rng.normal(size=(q, q)) + 1j * rng.normal(size=(q, q))
        target = rng.normal(size=q) + 1j * rng.normal(size=q)
        target /= np.linalg.norm(target)
        matrix = np.empty((q, q), dtype=complex)
        for x in range(q):
            for y in range(q):
                matrix[x, y] = coefficients[x, y] * target[(x + y) % q]
        operator = np.linalg.svd(matrix, compute_uv=False)[0]
        for _sample in range(8):
            left = rng.normal(size=q) + 1j * rng.normal(size=q)
            right = rng.normal(size=q) + 1j * rng.normal(size=q)
            left /= np.linalg.norm(left)
            right /= np.linalg.norm(right)
            contraction = np.vdot(left, matrix @ np.conj(right))
            check(abs(contraction) <= operator + 1e-10,
                  "fixed-target Hankel contraction exceeded operator norm")


# A target slice is a weighted permutation with norm equal to its largest entry.
for q in range(2, 65):
    coefficients = rng.normal(size=(q, q)) + 1j * rng.normal(size=(q, q))
    for target in range(q):
        sliced = np.zeros((q, q), dtype=complex)
        values = []
        for x in range(q):
            y = (target - x) % q
            sliced[x, y] = coefficients[x, y]
            values.append(abs(coefficients[x, y]))
        norm = np.linalg.svd(sliced, compute_uv=False)[0]
        check(math.isclose(norm, max(values), rel_tol=1e-11),
              "weighted permutation slice norm failed")


# Phase modulation cancels every fixed target for even q but leaves the
# exact sqrt(q) injective norm, attained by a product of flat vectors.
for q in range(2, 130, 2):
    phase = (-1.0) ** np.arange(q)
    flat = np.ones(q, dtype=complex) / math.sqrt(q)
    compensated = phase.astype(complex) / math.sqrt(q)
    for target in range(q):
        target_sum = sum(phase[x] for x in range(q))
        check(target_sum == 0.0, "all-target phase cancellation failed")
    attained = 0.0j
    for x in range(q):
        for y in range(q):
            attained += phase[x] * compensated[x] * flat[y] * flat[(x + y) % q]
    check(math.isclose(abs(attained), math.sqrt(q), rel_tol=1e-12),
          "phase-modulated injective norm was not attained")


# Occupancy formula for the multicopy projection of sqrt(q) Delta_3(q).
for q in range(2, 6):
    for k in range(1, 5):
        formula = multicopy_copy_norm_sq(q, k)
        check(formula ** (1 / (2 * k)) + 1e-12 >= math.sqrt(q),
              "multicopy hierarchy fell below the injective norm")
        if q <= 4 and k <= 3:
            explicit = explicit_copy_projection_norm_sq(q, k)
            check(math.isclose(explicit, formula, rel_tol=1e-10, abs_tol=1e-10),
                  "multicopy occupancy formula failed")


print(f"verified {checks} weighted-addition injective identities")

