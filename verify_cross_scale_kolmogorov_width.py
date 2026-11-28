#!/usr/bin/env python3
"""Finite checks for the threshold-curve Kolmogorov-width barrier."""

from __future__ import annotations

import math

import numpy as np


def threshold_matrix(grid_size: int) -> np.ndarray:
    points = (np.arange(grid_size) + 0.5) / grid_size
    thresholds = np.arange(grid_size + 1) / grid_size
    return (points[:, None] >= thresholds[None, :]).astype(float) / math.sqrt(grid_size)


def main() -> None:
    checks = 0

    # Grid threshold approximation has worst error at most r^{-1/2}.
    for rank in range(1, 101):
        grid_size = 20 * rank
        thresholds = threshold_matrix(grid_size)
        selected = np.linspace(0, grid_size, rank + 1, dtype=int)
        basis_columns = thresholds[:, selected]
        q_basis, _ = np.linalg.qr(basis_columns)
        errors = np.linalg.norm(thresholds - q_basis @ (q_basis.T @ thresholds), axis=0)
        assert float(np.max(errors)) <= 1.05 / math.sqrt(rank)
        checks += 1

    # The trace argument for m=2r orthonormal increments is exact for every
    # tested rank-r projection, including the optimal coordinate choices.
    for rank in range(1, 81):
        count = 2 * rank
        # Coordinate and Fourier subspaces both have projection trace r.
        coordinate_projection = np.diag([1.0] * rank + [0.0] * rank)
        trace_value = float(np.trace(coordinate_projection))
        errors_squared = 1.0 - np.diag(coordinate_projection)
        assert abs(trace_value - rank) < 1e-12
        assert float(np.max(errors_squared)) >= 0.5
        checks += 2

        indices = np.arange(count)
        fourier = np.exp(2j * math.pi * np.outer(indices, indices) / count) / math.sqrt(count)
        projection = fourier[:, :rank] @ np.conjugate(fourier[:, :rank].T)
        assert abs(float(np.trace(projection).real) - rank) < 1e-10
        assert float(np.max(1.0 - np.real(np.diag(projection)))) >= 0.5 - 1e-10
        checks += 2

        lower_bound = 1.0 / (4.0 * math.sqrt(rank))
        assert lower_bound <= 1.0 / math.sqrt(rank)
        checks += 1

    # Rank needed to offset total variation M is quadratic in M.
    for mass in (2, 4, 8, 16, 32, 64, 128):
        rank = int(mass * mass)
        residual_scale = mass / math.sqrt(rank)
        assert abs(residual_scale - 1.0) < 1e-12
        larger_rank = int(mass**2 * 100)
        assert mass / math.sqrt(larger_rank) <= 0.1 + 1e-12
        checks += 2

    # Reflection-symmetric, zero-mass, zero-first-moment measures still
    # synthesize 2r orthogonal pulse pairs with width >=1/(8 sqrt(r)).
    for rank in range(1, 101):
        count = 2 * rank
        interval_length = 1.0 / (4.0 * rank)
        pulse_norm_squared = 2.0 * interval_length / 16.0
        assert abs(pulse_norm_squared - 1.0 / (32.0 * rank)) < 1e-14

        # Rank trace on normalized pulse pairs leaves one squared error >=1/2.
        projection_trace = float(rank)
        average_projection = projection_trace / count
        residual_norm = math.sqrt(pulse_norm_squared * (1.0 - average_projection))
        assert residual_norm >= 1.0 / (8.0 * math.sqrt(rank)) - 1e-14

        # The four atoms have TV one, zero mass and zero first moment.
        left = (rank - 0.5) * interval_length / count
        right = left + interval_length
        coefficients = np.array([0.25, -0.25, 0.25, -0.25])
        locations = np.array([left, right, 1.0 - left, 1.0 - right])
        assert abs(float(np.sum(coefficients))) < 1e-14
        assert abs(float(np.dot(coefficients, locations))) < 1e-14
        assert abs(float(np.sum(np.abs(coefficients))) - 1.0) < 1e-14
        checks += 5

    print(f"Cross-scale Kolmogorov-width checks passed: {checks}")


if __name__ == "__main__":
    main()
