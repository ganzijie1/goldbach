#!/usr/bin/env python3
"""Finite checks for the odd-trace--exterior terminal connector."""

from __future__ import annotations

import math

import numpy as np


def exterior_two(eigenvalues: np.ndarray) -> float:
    squared = np.abs(eigenvalues) ** 2
    return max(
        0.0,
        0.5 * (float(np.sum(squared)) ** 2 - float(np.sum(squared**2))),
    )


def connector_bound(eigenvalues: np.ndarray, order: int) -> float:
    moment = abs(float(np.sum(eigenvalues**order)))
    e2 = exterior_two(eigenvalues)
    root = 0.5 * (
        moment + math.sqrt(moment * moment + 4 * e2 ** (order / 2))
    )
    return root ** (1.0 / order)


def main() -> None:
    generator = np.random.default_rng(20261127)
    checks = 0

    for order in (3, 5, 7, 9):
        for size in range(1, 65):
            for _ in range(80):
                raw = generator.normal(size=(size, size))
                matrix = 0.5 * (raw + raw.T)
                eigenvalues = np.linalg.eigvalsh(matrix)
                norm = float(np.max(np.abs(eigenvalues)))
                bound = connector_bound(eigenvalues, order)
                assert norm <= bound + 1e-8 * max(1.0, norm, bound)

                ordered = eigenvalues[np.argsort(-np.abs(eigenvalues))]
                tail_two = float(np.sum(ordered[1:] ** 2))
                e2 = exterior_two(ordered)
                assert norm * norm * tail_two <= e2 + 1e-7 * max(1.0, e2)
                assert float(np.sum(np.abs(ordered[1:]) ** order)) <= (
                    tail_two ** (order / 2) + 1e-7 * max(1.0, tail_two ** (order / 2))
                )
                checks += 3

        # Equality on rank one.
        for value in generator.normal(size=500):
            eigenvalues = np.array([value, 0.0, 0.0, 0.0])
            assert abs(connector_bound(eigenvalues, order) - abs(value)) < 1e-10
            checks += 1

        # Equality on a sign-paired top spectrum.
        for value in np.abs(generator.normal(size=500)):
            eigenvalues = np.array([value, -value])
            assert abs(connector_bound(eigenvalues, order) - value) < 1e-9
            checks += 1

        # Diffuse ordinary-trace cancellation is detected by every odd q>=3.
        for n in range(2, 2000):
            eigenvalues = np.array([1.0] + [-1.0 / n] * n)
            moment = float(np.sum(eigenvalues**order))
            assert abs(moment - (1.0 - n ** (1 - order))) < 1e-12
            assert 1.0 <= connector_bound(eigenvalues, order) < 1.2
            checks += 2

    print(f"odd-trace--exterior checks passed: {checks:,}")


if __name__ == "__main__":
    main()
