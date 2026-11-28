#!/usr/bin/env python3
"""Verify exterior-power spectral identities and the rank-one escape."""

import itertools
import math

import numpy as np

from explore_hankel_compression import matrix_exterior_hs_scale


checks = 0


def check(condition, message):
    global checks
    checks += 1
    if not condition:
        raise AssertionError(message)


def compound_matrix(matrix, degree):
    row_sets = list(itertools.combinations(range(matrix.shape[0]), degree))
    column_sets = list(itertools.combinations(range(matrix.shape[1]), degree))
    result = np.empty((len(row_sets), len(column_sets)))
    for i, rows in enumerate(row_sets):
        for j, columns in enumerate(column_sets):
            result[i, j] = np.linalg.det(matrix[np.ix_(rows, columns)])
    return result


def elementary(values, degree):
    coefficients = np.zeros(degree + 1)
    coefficients[0] = 1.0
    for value in values:
        for index in range(degree, 0, -1):
            coefficients[index] += value * coefficients[index - 1]
    return coefficients[degree]


rng = np.random.default_rng(2026112608)


# Cauchy--Binet: the fermionic Hilbert norm is an elementary symmetric
# polynomial, while its operator norm is the product of the leading values.
for shape in ((2, 2), (2, 3), (3, 2), (3, 3), (4, 3)):
    for _ in range(16):
        matrix = rng.normal(size=shape)
        singular = np.linalg.svd(matrix, compute_uv=False)
        for degree in range(1, min(shape) + 1):
            compound = compound_matrix(matrix, degree)
            compound_singular = np.linalg.svd(compound, compute_uv=False)
            expected_products = sorted(
                (
                    math.prod(singular[index] for index in indices)
                    for indices in itertools.combinations(range(len(singular)), degree)
                ),
                reverse=True,
            )
            check(
                np.allclose(compound_singular, expected_products, rtol=2e-10, atol=2e-10),
                "compound singular-value products failed",
            )
            frobenius_sq = np.linalg.norm(compound) ** 2
            expected_frobenius_sq = elementary(singular**2, degree)
            check(
                math.isclose(
                    frobenius_sq,
                    expected_frobenius_sq,
                    rel_tol=2e-10,
                    abs_tol=2e-10,
                ),
                "exterior Cauchy--Binet identity failed",
            )
            scale = matrix_exterior_hs_scale(matrix, degree)
            check(
                math.isclose(
                    scale,
                    frobenius_sq ** (1.0 / (2 * degree)),
                    rel_tol=2e-10,
                    abs_tol=2e-10,
                ),
                "exterior scale implementation failed",
            )


# The determinant generating function packages all fermionic sectors.
for rows, columns in ((2, 2), (2, 4), (4, 2), (4, 4)):
    for _ in range(32):
        matrix = rng.normal(size=(rows, columns))
        singular_sq = np.linalg.svd(matrix, compute_uv=False) ** 2
        for parameter in (0.01, 0.2, 1.0, 7.0):
            generating = 0.0
            for degree in range(len(singular_sq) + 1):
                generating += parameter**degree * elementary(singular_sq, degree)
            determinant = np.linalg.det(
                np.eye(columns) + parameter * matrix.T @ matrix
            )
            check(
                math.isclose(generating, determinant, rel_tol=2e-10, abs_tol=2e-10),
                "fermionic determinant generating identity failed",
            )
            operator_sq = singular_sq[0]
            check(
                operator_sq <= (determinant - 1.0) / parameter + 1e-10,
                "determinant upper extraction failed",
            )


# Every sector of degree at least two misses an arbitrarily large rank-one
# spike. This is the exact low-rank escape in any proposed fermionic proof.
for dimension in range(2, 65):
    for magnitude in (1.0, 10.0, 1e4):
        rank_one = np.zeros((dimension, dimension))
        rank_one[0, 0] = magnitude
        check(
            math.isclose(np.linalg.norm(rank_one, ord=2), magnitude),
            "rank-one operator norm failed",
        )
        for degree in (2, min(3, dimension), dimension):
            check(
                matrix_exterior_hs_scale(rank_one, degree) == 0.0,
                "higher exterior sector saw a rank-one spike",
            )


# Quantitative dichotomy: the exterior square controls the top value only
# when a second singular direction or a nontrivial Frobenius tail is present.
for rows, columns in ((2, 2), (3, 5), (6, 4)):
    for _ in range(128):
        matrix = rng.normal(size=(rows, columns))
        singular = np.linalg.svd(matrix, compute_uv=False)
        wedge_two_op = singular[0] * singular[1]
        ratio = singular[1] / singular[0]
        check(
            singular[0] <= math.sqrt(wedge_two_op / ratio) + 1e-11,
            "two-direction exterior dichotomy failed",
        )
        tail = np.linalg.norm(singular[1:])
        exterior_hs_sq = elementary(singular**2, 2)
        check(
            exterior_hs_sq + 1e-10 >= singular[0] ** 2 * tail**2,
            "Frobenius-tail exterior dichotomy failed",
        )


print(f"verified {checks} exterior/fermionic spectral identities")
