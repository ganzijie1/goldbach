#!/usr/bin/env python3
"""Finite checks for odd-trace and exterior arithmetic diagrams."""

from __future__ import annotations

import itertools

import numpy as np


def exterior_two_hs_sq(matrix: np.ndarray) -> float:
    squared = np.linalg.svd(matrix, compute_uv=False) ** 2
    return max(
        0.0,
        0.5 * (float(np.sum(squared)) ** 2 - float(np.sum(squared**2))),
    )


def gram_det(
    left: np.ndarray, first: int, second: int, third: int, fourth: int
) -> float:
    return float(
        (left[first] @ left[third]) * (left[second] @ left[fourth])
        - (left[first] @ left[fourth]) * (left[second] @ left[third])
    )


def main() -> None:
    generator = np.random.default_rng(20261127)
    checks = 0

    for dimension in range(2, 9):
        for atoms in range(1, 8):
            for _ in range(30):
                x = generator.normal(size=(atoms, dimension))
                y = generator.normal(size=(atoms, dimension))
                weights = generator.normal(size=atoms)
                matrix = sum(
                    weights[index] * np.outer(x[index], y[index])
                    for index in range(atoms)
                )

                cubic = 0.0
                for i, j, k in itertools.product(range(atoms), repeat=3):
                    cubic += (
                        weights[i]
                        * weights[j]
                        * weights[k]
                        * (y[i] @ x[j])
                        * (y[j] @ x[k])
                        * (y[k] @ x[i])
                    )
                assert abs(cubic - np.trace(matrix @ matrix @ matrix)) < 1e-7
                checks += 1

                exterior_diagram = 0.0
                for i, j, k, ell in itertools.product(range(atoms), repeat=4):
                    exterior_diagram += (
                        weights[i]
                        * weights[j]
                        * weights[k]
                        * weights[ell]
                        * gram_det(x, i, j, k, ell)
                        * gram_det(y, i, j, k, ell)
                    )
                exterior_diagram *= 0.25
                observed = exterior_two_hs_sq(matrix)
                assert abs(exterior_diagram - observed) < 1e-6 * max(1.0, observed)
                checks += 1

    # Reflection-symmetric weights produce a self-adjoint reflected frame.
    for dimension in range(2, 15):
        for pair_count in range(1, 8):
            for _ in range(30):
                features = generator.normal(size=(2 * pair_count, dimension))
                weights_half = generator.normal(size=pair_count)
                weights = np.concatenate((weights_half, weights_half[::-1]))
                reflection = np.arange(2 * pair_count - 1, -1, -1)
                matrix = sum(
                    weights[index]
                    * np.outer(features[index], features[reflection[index]])
                    for index in range(2 * pair_count)
                )
                assert np.allclose(matrix, matrix.T)
                eigenvalues = np.linalg.eigvalsh(matrix)
                assert abs(np.trace(matrix @ matrix @ matrix) - np.sum(eigenvalues**3)) < 1e-7
                checks += 2

    # The 2^q arithmetic/model branch expansion cancels exactly at equality.
    for branch_order in (3, 4):
        for _ in range(10_000):
            values = generator.normal(size=branch_order)
            total = 0.0
            for choices in itertools.product((0, 1), repeat=branch_order):
                sign = (-1.0) ** sum(choices)
                total += sign * float(np.prod(values))
            assert abs(total) < 1e-10
            checks += 1

    print(f"odd-trace/exterior diagram checks passed: {checks:,}")


if __name__ == "__main__":
    main()
