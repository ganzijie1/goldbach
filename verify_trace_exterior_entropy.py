#!/usr/bin/env python3
"""Finite checks for the trace--exterior--entropy connector."""

from __future__ import annotations

import math

import numpy as np


def exterior_two(eigenvalues: np.ndarray) -> float:
    squared = np.abs(eigenvalues) ** 2
    return 0.5 * (float(np.sum(squared)) ** 2 - float(np.sum(squared**2)))


def connector_data(eigenvalues: np.ndarray) -> tuple[float, float, float, float, float]:
    ordered = eigenvalues[np.argsort(-np.abs(eigenvalues))]
    norm = float(abs(ordered[0])) if len(ordered) else 0.0
    tail = np.abs(ordered[1:])
    tail_two = float(np.sum(tail**2))
    effective_rank = (
        float(np.sum(tail)) ** 2 / tail_two if tail_two > 1e-30 else 0.0
    )
    e2 = max(0.0, exterior_two(ordered))
    trace = abs(float(np.sum(ordered)))
    bound = 0.5 * (
        trace + math.sqrt(trace * trace + 4 * math.sqrt(effective_rank) * math.sqrt(e2))
    )
    return norm, trace, effective_rank, e2, bound


def main() -> None:
    generator = np.random.default_rng(20261127)
    checks = 0

    for size in range(1, 80):
        for _ in range(100):
            raw = generator.normal(size=(size, size))
            matrix = 0.5 * (raw + raw.T)
            eigenvalues = np.linalg.eigvalsh(matrix)
            norm, trace, effective_rank, e2, bound = connector_data(eigenvalues)
            assert norm <= bound + 1e-9
            if size == 1:
                assert effective_rank == 0
                assert abs(bound - norm) < 1e-10
            else:
                ordered = eigenvalues[np.argsort(-np.abs(eigenvalues))]
                tail_two = float(np.sum(ordered[1:] ** 2))
                assert norm * norm * tail_two <= e2 + 1e-7
                assert norm <= trace + float(np.sum(np.abs(ordered[1:]))) + 1e-10
            checks += 3

    for n in range(2, 10_000):
        eigenvalues = np.array([1.0] + [-1.0 / n] * n)
        norm, trace, effective_rank, e2, bound = connector_data(eigenvalues)
        expected_e2 = 1.0 / n + (n - 1) / (2 * n**3)
        assert abs(trace) < 1e-12
        assert abs(effective_rank - n) < 1e-8
        assert abs(e2 - expected_e2) < 1e-10
        assert norm <= bound + 1e-12
        assert abs(bound - (n * expected_e2) ** 0.25) < 1e-10
        assert bound < 1.04
        checks += 6

    # Direct sums combine singular-value elementary polynomials exactly.
    for size_a in range(1, 20):
        for size_b in range(1, 20):
            a = generator.normal(size=size_a)
            b = generator.normal(size=size_b)
            combined = np.concatenate((a, b))
            expected = (
                exterior_two(a)
                + float(np.sum(a**2)) * float(np.sum(b**2))
                + exterior_two(b)
            )
            assert abs(exterior_two(combined) - expected) < 1e-9
            checks += 1

    print(f"trace-exterior-entropy checks passed: {checks:,}")


if __name__ == "__main__":
    main()
