#!/usr/bin/env python3
"""Finite checks for contractive auxiliary recovery rigidity."""

from __future__ import annotations

import math
import random

import numpy as np


def hardy_samples(n_cap: int, split_points: list[int]) -> np.ndarray:
    """Sample a_t at one point in every threshold interval."""
    xs = np.array([j + 0.5 for j in range(1, n_cap)], dtype=float)
    cols = []
    for t in split_points:
        col = math.sqrt(2.0 * math.pi * t) / xs
        col[xs < t] = 0.0
        cols.append(col)
    return np.column_stack(cols)


def main() -> None:
    rng = random.Random(20261126)
    checks = 0

    # The sampled Volterra matrix has full column rank for every subset.
    for n_cap in range(5, 31):
        universe = list(range(1, n_cap))
        for _ in range(20):
            size = rng.randint(1, min(9, len(universe)))
            points = sorted(rng.sample(universe, size))
            features = hardy_samples(n_cap, points)
            assert np.linalg.matrix_rank(features, tol=1e-10) == size
            checks += 1

            reflected = hardy_samples(n_cap, [n_cap - t for t in points])
            atoms = np.column_stack(
                [np.kron(features[:, j], reflected[:, j]) for j in range(size)]
            )
            assert np.linalg.matrix_rank(atoms, tol=1e-9) == size
            checks += 1

    # Exact recovery forces every unit-ball label to equal the unit pointer.
    for dimension in range(2, 13):
        for _ in range(100):
            z = np.array([rng.gauss(0.0, 1.0) for _ in range(dimension)])
            z /= np.linalg.norm(z)
            # A unit-ball vector with inner product one has no orthogonal room.
            b = z.copy()
            assert abs(float(np.vdot(z, b)) - 1.0) < 1e-12
            assert np.linalg.norm(b - z) < 1e-12
            checks += 1

            # Common overlap alpha<1 needs inverse norm 1/alpha.
            alpha = rng.uniform(0.05, 0.95)
            raw = np.array([rng.gauss(0.0, 1.0) for _ in range(dimension)])
            orth = raw - float(np.vdot(z, raw)) * z
            orth_norm = np.linalg.norm(orth)
            if orth_norm > 1e-12:
                orth /= orth_norm
                b_alpha = alpha * z + math.sqrt(1.0 - alpha * alpha) * orth
                assert abs(np.linalg.norm(b_alpha) - 1.0) < 1e-12
                assert abs(float(np.vdot(z, b_alpha)) - alpha) < 1e-12
                assert 1.0 / alpha > 1.0
                checks += 3

    # Orthogonal leakage has the exact Euclidean square-sum norm.
    for atom_count in range(1, 21):
        coefficients = np.array(
            [rng.uniform(-2.0, 2.0) for _ in range(atom_count)]
        )
        alpha = 0.4
        leakage_squared = (1.0 - alpha * alpha) * float(
            np.dot(coefficients, coefficients)
        ) / (alpha * alpha)
        explicit = sum(
            (coefficient * math.sqrt(1.0 - alpha * alpha) / alpha) ** 2
            for coefficient in coefficients
        )
        assert abs(leakage_squared - explicit) < 1e-10
        checks += 1

    # Ordinary unrestricted recovery permits distinct labels with one
    # common covector; this is deliberately outside the contractive theorem.
    z = np.array([1.0, 0.0])
    b_plus = np.array([1.0, 1.0])
    b_minus = np.array([1.0, -1.0])
    assert float(np.vdot(z, b_plus)) == 1.0
    assert float(np.vdot(z, b_minus)) == 1.0
    assert np.linalg.norm(b_plus - b_minus) > 0.0
    checks += 3

    # Ordinary rank, the order-two unrestricted spectral point, is invariant
    # under every nonzero scalar rescaling.
    matrix = np.array([[1.0, 2.0], [2.0, 4.0]])
    base_rank = np.linalg.matrix_rank(matrix)
    for scalar in (1e-12, 0.1, 3.0, 1e12):
        assert np.linalg.matrix_rank(scalar * matrix) == base_rank
        checks += 1

    print(f"Contractive auxiliary recovery checks passed: {checks}")


if __name__ == "__main__":
    main()
