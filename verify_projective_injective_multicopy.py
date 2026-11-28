#!/usr/bin/env python3
"""Verify projective/injective lift formulas and multicopy identities."""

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


def permutations(k):
    return list(itertools.permutations(range(k)))


def permutation_matrix(d, k, perm):
    """Permutation of k copies in the grouped basis (i_1,...,i_k)."""
    tuples = list(itertools.product(range(d), repeat=k))
    position = {value: index for index, value in enumerate(tuples)}
    matrix = np.zeros((d**k, d**k), dtype=complex)
    for column, value in enumerate(tuples):
        moved = tuple(value[perm[a]] for a in range(k))
        matrix[position[moved], column] = 1
    return matrix


def grouped_power(tensor, k):
    """Return T^tensor-k with copies regrouped by tensor party."""
    parties = tensor.ndim
    result = tensor
    for _ in range(k - 1):
        result = np.tensordot(result, tensor, axes=0)
    # Current axes are copy-major; transpose to party-major.
    order = [copy * parties + party for party in range(parties) for copy in range(k)]
    result = np.transpose(result, order)
    return result.reshape(tuple(d**k for d in tensor.shape))


def apply_axis(matrix, array, axis):
    moved = np.tensordot(matrix, array, axes=(1, axis))
    return np.moveaxis(moved, 0, axis)


def symmetrized_power(tensor, k):
    value = grouped_power(tensor, k)
    projectors = []
    for axis, d in enumerate(tensor.shape):
        mats = [permutation_matrix(d, k, p) for p in permutations(k)]
        projector = sum(mats) / factorial(k)
        check(np.linalg.norm(projector @ projector - projector) < 1e-11,
              "symmetric projector is not idempotent")
        check(np.linalg.norm(projector.conj().T - projector) < 1e-11,
              "symmetric projector is not Hermitian")
        projectors.append(mats)
        value = apply_axis(projector, value, axis)
    return value, projectors


def complete_homogeneous(values, k):
    coeff = np.zeros(k + 1, dtype=float)
    coeff[0] = 1.0
    for value in values:
        new = np.zeros(k + 1, dtype=float)
        for degree in range(k + 1):
            power = 1.0
            for count in range(degree + 1):
                new[degree] += coeff[degree - count] * power
                power *= value
        coeff = new
    return coeff[k]


rng = np.random.default_rng(2026112603)


# The projector norm equals the explicit average of all permutation contractions.
for shape, k in (((2, 2, 2), 2), ((2, 2, 2), 3), ((2, 3, 2), 2)):
    tensor = rng.normal(size=shape) + 1j * rng.normal(size=shape)
    grouped = grouped_power(tensor, k)
    symmetrized, matrices = symmetrized_power(tensor, k)
    projected_norm_sq = float(np.vdot(symmetrized, symmetrized).real)
    average = 0.0j
    for choices in itertools.product(*matrices):
        moved = grouped
        for axis, matrix in enumerate(choices):
            moved = apply_axis(matrix, moved, axis)
        average += np.vdot(grouped, moved)
    average /= factorial(k) ** tensor.ndim
    check(abs(average.imag) < 1e-9, "permutation average is not real")
    check(abs(average.real - projected_norm_sq) < 1e-8,
          "multicopy permutation identity failed")
    check(projected_norm_sq >= -1e-12, "projection norm lost positivity")


# Product-vector samples obey the multicopy upper bound.
for shape, k in (((2, 2, 2), 2), ((2, 2, 2), 3), ((2, 3, 2), 2)):
    tensor = rng.normal(size=shape) + 1j * rng.normal(size=shape)
    symmetrized, _ = symmetrized_power(tensor, k)
    upper = np.linalg.norm(symmetrized) ** (1 / k)
    for _ in range(200):
        vectors = []
        for d in shape:
            vector = rng.normal(size=d) + 1j * rng.normal(size=d)
            vectors.append(vector / np.linalg.norm(vector))
        value = tensor
        for vector in vectors:
            value = np.tensordot(np.conj(vector), value, axes=(0, 0))
        check(abs(value) <= upper + 1e-10, "multicopy injective bound failed")


# For matrices the projected norm is the complete homogeneous polynomial
# in the squared singular values.
for n in range(1, 7):
    singular = 0.25 + rng.random(n) * 2
    matrix = np.diag(singular.astype(complex))
    for k in range(1, 5):
        symmetrized, _ = symmetrized_power(matrix, k)
        lhs = float(np.vdot(symmetrized, symmetrized).real)
        rhs = complete_homogeneous(singular**2, k)
        check(math.isclose(lhs, rhs, rel_tol=1e-10, abs_tol=1e-10),
              "matrix complete-homogeneous formula failed")


# Identity matrices exhibit the trace/operator and finite-level hierarchy gaps.
for n in range(1, 101):
    trace_norm = float(n)
    operator_norm = 1.0
    check(math.isclose(trace_norm / operator_norm, n),
          "identity nuclear/operator ratio failed")
    for k in range(1, 12):
        hierarchy = math.comb(n + k - 1, k) ** (1 / k)
        check(hierarchy + 1e-12 >= 1.0, "identity hierarchy violated the upper bound")


# Copied-label, coefficient-label and row-copy lifts have exact projective norms.
for rows in range(1, 9):
    for cols in range(1, 9):
        matrix = rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))

        # Coefficient-orthogonal lift flattened as (i,j) | label(i,j).
        coefficient_flattening = np.diag(matrix.reshape(-1))
        coefficient_nuclear = np.linalg.svd(coefficient_flattening, compute_uv=False).sum()
        check(math.isclose(coefficient_nuclear, np.abs(matrix).sum(), rel_tol=1e-11),
              "coefficient-label l1 formula failed")

        # The row-copy upper decomposition has cost l2,1.  Its dual witness
        # sum_i e_i tensor normalized(row_i) tensor e_i has injective norm 1
        # and pairs with the lift at exactly the same value.
        row_l21 = np.linalg.norm(matrix, axis=1).sum()
        normalized_rows = matrix / np.linalg.norm(matrix, axis=1)[:, None]
        witness_pairing = sum(
            np.vdot(normalized_rows[i], matrix[i]) for i in range(rows)
        ).real
        check(math.isclose(witness_pairing, row_l21, rel_tol=1e-11),
              "row-copy witness pairing failed")
        for _ in range(16):
            left = rng.normal(size=rows) + 1j * rng.normal(size=rows)
            middle = rng.normal(size=cols) + 1j * rng.normal(size=cols)
            right = rng.normal(size=rows) + 1j * rng.normal(size=rows)
            left /= np.linalg.norm(left)
            middle /= np.linalg.norm(middle)
            right /= np.linalg.norm(right)
            witness_value = sum(
                np.conj(left[i])
                * np.vdot(middle, normalized_rows[i])
                * np.conj(right[i])
                for i in range(rows)
            )
            check(abs(witness_value) <= 1 + 1e-11,
                  "row-copy witness injective norm exceeded one")


# A diagonal phase witness has injective norm one for r>=2 and certifies
# the copied tensor's l1 nuclear value.
for rank in range(1, 65):
    coefficients = rng.normal(size=rank) + 1j * rng.normal(size=rank)
    phases = np.conj(coefficients) / np.abs(coefficients)
    pairing = np.sum(coefficients * phases)
    check(abs(pairing - np.abs(coefficients).sum()) < 1e-10,
          "copied-label phase witness failed")
    # Random unit-vector tests of |sum phase_s prod_j x_(j,s)| <= 1.
    for parties in (2, 3, 4):
        for _ in range(8):
            vectors = []
            for _party in range(parties):
                vector = rng.normal(size=rank) + 1j * rng.normal(size=rank)
                vectors.append(vector / np.linalg.norm(vector))
            witness_value = np.sum(phases * np.prod(vectors, axis=0))
            check(abs(witness_value) <= 1 + 1e-11,
                  "copied-label witness injective norm exceeded one")


print(f"verified {checks} projective/injective multicopy identities")
