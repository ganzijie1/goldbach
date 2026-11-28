#!/usr/bin/env python3
"""Verify the matrix multicopy formula and centered-branch obstruction."""

import itertools
import math
from math import factorial

import numpy as np

from explore_hankel_compression import matrix_multicopy_upper


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def permutation_matrix(dimension, copies, permutation):
    tuples = list(itertools.product(range(dimension), repeat=copies))
    positions = {value: index for index, value in enumerate(tuples)}
    matrix = np.zeros((dimension**copies, dimension**copies))
    for column, value in enumerate(tuples):
        moved = tuple(value[permutation[index]] for index in range(copies))
        matrix[positions[moved], column] = 1.0
    return matrix


def symmetric_projector(dimension, copies):
    return sum(
        permutation_matrix(dimension, copies, permutation)
        for permutation in itertools.permutations(range(copies))
    ) / factorial(copies)


def grouped_matrix_power(matrix, copies):
    rows, columns = matrix.shape
    value = np.empty((rows**copies, columns**copies))
    for row_index, row_tuple in enumerate(
        itertools.product(range(rows), repeat=copies)
    ):
        for column_index, column_tuple in enumerate(
            itertools.product(range(columns), repeat=copies)
        ):
            value[row_index, column_index] = np.prod(
                [matrix[row_tuple[j], column_tuple[j]] for j in range(copies)]
            )
    return value


def direct_multicopy_upper(matrix, copies):
    row_projector = symmetric_projector(matrix.shape[0], copies)
    column_projector = symmetric_projector(matrix.shape[1], copies)
    projected = (
        row_projector @ grouped_matrix_power(matrix, copies) @ column_projector
    )
    return np.linalg.norm(projected) ** (1.0 / copies)


rng = np.random.default_rng(2026112607)


# Compare the singular-value formula against independently constructed
# symmetric projectors on both tensor legs.
for shape in ((1, 1), (2, 2), (2, 3), (3, 2)):
    for _ in range(8):
        matrix = rng.normal(size=shape)
        operator_norm = np.linalg.svd(matrix, compute_uv=False)[0]
        previous = math.inf
        for copies in range(1, 4):
            formula = matrix_multicopy_upper(matrix, copies)
            direct = direct_multicopy_upper(matrix, copies)
            check(
                math.isclose(formula, direct, rel_tol=2e-12, abs_tol=2e-12),
                "complete-homogeneous multicopy formula failed",
            )
            check(formula + 1e-12 >= operator_norm, "multicopy bound fell below norm")
            check(formula <= previous + 1e-12, "finite-copy hierarchy did not decrease")
            previous = formula


# At perfect arithmetic/model agreement, an orthogonal branch lift retains a
# positive norm although the centered residual is exactly zero.
for dimension in range(1, 17):
    model = rng.normal(size=(dimension, dimension))
    model = 0.5 * (model + model.T)
    arithmetic = model.copy()
    residual = arithmetic - model
    branch_lower = max(
        np.linalg.norm(arithmetic, ord=2), np.linalg.norm(model, ord=2)
    )
    check(np.linalg.norm(residual, ord=2) == 0.0, "perfect centering did not vanish")
    check(branch_lower > 0.0, "orthogonal branch leakage unexpectedly vanished")


# The hierarchy converges slowly when many singular directions tie.  This
# guards against interpreting a low fixed copy number as an exact norm.
for rank in range(1, 65):
    identity = np.eye(rank)
    for copies in (1, 2, 3, 5, 10):
        observed = matrix_multicopy_upper(identity, copies)
        expected = math.comb(rank + copies - 1, copies) ** (1.0 / (2 * copies))
        check(
            math.isclose(observed, expected, rel_tol=2e-12, abs_tol=2e-12),
            "identity hierarchy formula failed",
        )
        check(observed >= 1.0, "identity hierarchy violated operator lower limit")


print(f"verified {checks} Hankel multicopy diagnostic identities")
