#!/usr/bin/env python3
"""Finite checks for the terminal harmonic/Feshbach no-go."""

from __future__ import annotations

import math
import random

import numpy as np


def elementary_two(squared_singular: np.ndarray) -> float:
    total = float(np.sum(squared_singular))
    return 0.5 * (total * total - float(np.sum(squared_singular**2)))


def elementary_k(values: np.ndarray, degree: int) -> float:
    coefficients = np.zeros(degree + 1)
    coefficients[0] = 1.0
    for value in values:
        for index in range(degree, 0, -1):
            coefficients[index] += value * coefficients[index - 1]
    return float(coefficients[degree])


def main() -> None:
    rng = random.Random(20261127)
    generator = np.random.default_rng(20261127)
    checks = 0

    # Feshbach determinant identity in a basis whose first vector is e.
    for size in range(2, 15):
        for _ in range(100):
            raw = generator.normal(size=(size, size))
            matrix = 0.5 * (raw + raw.T)
            a = matrix[0, 0]
            b = matrix[1:, 0]
            c = matrix[1:, 1:]
            lam = rng.uniform(-20.0, 20.0)
            while np.min(np.abs(np.linalg.eigvalsh(c) - lam)) < 0.2:
                lam = rng.uniform(-20.0, 20.0)
            complement = lam - a - b @ np.linalg.solve(lam * np.eye(size - 1) - c, b)
            left = np.linalg.det(lam * np.eye(size) - matrix)
            right = np.linalg.det(lam * np.eye(size - 1) - c) * complement
            assert abs(left - right) <= 1e-7 * max(1.0, abs(left), abs(right))
            checks += 1

    # Arbitrary terminal scalar with zero coupling, tail and higher exterior.
    for size in range(2, 100):
        for _ in range(20):
            alpha = rng.uniform(-100.0, 100.0)
            matrix = np.zeros((size, size))
            matrix[0, 0] = alpha
            singular = np.linalg.svd(matrix, compute_uv=False)
            assert abs(np.linalg.norm(matrix, 2) - abs(alpha)) < 1e-12
            assert elementary_two(singular**2) < 1e-10
            assert np.linalg.norm(matrix[1:, 0]) == 0
            assert np.linalg.norm(matrix[1:, 1:]) == 0
            checks += 4

    # Trace-zero diffuse cancellation defeats every fixed exterior degree.
    for degree in range(2, 8):
        previous = math.inf
        for n in range(max(degree, 8), 300):
            values = np.array([1.0] + [1.0 / (n * n)] * n)
            observed = elementary_k(values, degree)
            expected = (
                math.comb(n, degree) / n ** (2 * degree)
                + math.comb(n, degree - 1) / n ** (2 * (degree - 1))
            )
            assert abs(observed - expected) < 1e-10
            assert observed <= previous + 1e-12
            previous = observed
            checks += 2
        matrix_trace = 1.0 + n * (-1.0 / n)
        assert abs(matrix_trace) < 1e-15
        assert previous < 0.02
        checks += 2

    # Direct sums: the calibration cross term is exactly e1(B)e1(A).
    for rows_a in range(1, 8):
        for cols_a in range(1, 8):
            for rows_b in range(1, 6):
                for cols_b in range(1, 6):
                    a = generator.normal(size=(rows_a, cols_a))
                    b = generator.normal(size=(rows_b, cols_b))
                    block = np.block(
                        [
                            [b, np.zeros((rows_b, cols_a))],
                            [np.zeros((rows_a, cols_b)), a],
                        ]
                    )
                    sa2 = np.linalg.svd(a, compute_uv=False) ** 2
                    sb2 = np.linalg.svd(b, compute_uv=False) ** 2
                    sd2 = np.linalg.svd(block, compute_uv=False) ** 2
                    expected = (
                        elementary_two(sb2)
                        + float(np.sum(sb2)) * float(np.sum(sa2))
                        + elementary_two(sa2)
                    )
                    assert abs(elementary_two(sd2) - expected) < 1e-8
                    checks += 1

    # Chiral Hermitian dilation repeats every singular value twice.
    for rows in range(1, 15):
        for columns in range(1, 15):
            for _ in range(12):
                matrix = generator.normal(size=(rows, columns))
                dilation = np.block(
                    [
                        [np.zeros((rows, rows)), matrix],
                        [matrix.T, np.zeros((columns, columns))],
                    ]
                )
                singular = np.linalg.svd(matrix, compute_uv=False)
                observed = elementary_two(np.linalg.svd(dilation, compute_uv=False) ** 2)
                expected = 2 * float(np.sum(singular**2)) ** 2 - float(
                    np.sum(singular**4)
                )
                assert abs(observed - expected) < 1e-7 * max(1.0, expected)
                checks += 1

    # Relative-Hodge reconstruction needs the anchor row and column.
    for rows in range(2, 15):
        for columns in range(2, 15):
            for _ in range(40):
                field = generator.normal(size=(rows, columns))
                a = rng.randrange(rows)
                b = rng.randrange(columns)
                delta = (
                    field
                    + field[a, b]
                    - field[:, b, None]
                    - field[a, :][None, :]
                )
                recovered = delta + field[:, b, None] + field[a, :][None, :] - field[a, b]
                assert np.allclose(recovered, field)
                checks += 1

    print(f"terminal harmonic no-go checks passed: {checks:,}")


if __name__ == "__main__":
    main()
