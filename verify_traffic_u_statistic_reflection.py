#!/usr/bin/env python3
"""Exact finite checks for the fixed-reflection traffic audit."""

from __future__ import annotations

import itertools
import math
import random

import numpy as np


def reflection_matrix(weights: np.ndarray) -> np.ndarray:
    size = len(weights)
    matrix = np.zeros((size, size), dtype=float)
    for index, weight in enumerate(weights):
        matrix[index, index ^ 1] = weight
    return matrix


def perfect_matchings(items: tuple[int, ...]):
    if not items:
        yield ()
        return
    first = items[0]
    for position in range(1, len(items)):
        second = items[position]
        rest = items[1:position] + items[position + 1 :]
        for matching in perfect_matchings(rest):
            yield ((first, second),) + matching


def matching_average(weights: np.ndarray, matching) -> float:
    total = 0.0
    for left, right in matching:
        total += 2.0 * weights[left] * weights[right]
    return total / len(weights)


def main() -> None:
    rng = random.Random(20261126)
    checks = 0

    # Weighted-reflection identities (TR1)--(TR4).
    for size in range(2, 22, 2):
        for _ in range(30):
            weights = np.array([rng.randint(-5, 5) for _ in range(size)], dtype=float)
            matrix = reflection_matrix(weights)
            assert np.allclose(matrix @ matrix.T, np.diag(weights * weights))
            checks += 1
            paired = weights * weights[np.arange(size) ^ 1]
            for power in range(1, 5):
                lhs = np.trace(np.linalg.matrix_power(matrix, 2 * power)) / size
                rhs = float(np.mean(paired**power))
                assert abs(lhs - rhs) < 1e-8
                checks += 1

    # Identical marginal laws can have extremal opposite reflection moments.
    for size in range(4, 42, 4):
        half = size // 2
        same = np.array([1.0, 1.0, -1.0, -1.0] * (size // 4))
        opposite = np.array([1.0, -1.0] * half)
        assert sorted(same.tolist()) == sorted(opposite.tolist())
        for power in range(1, 9):
            assert float(np.mean(same**power)) == float(np.mean(opposite**power))
            checks += 1
        same_moment = np.trace(reflection_matrix(same) @ reflection_matrix(same)) / size
        opposite_moment = (
            np.trace(reflection_matrix(opposite) @ reflection_matrix(opposite)) / size
        )
        assert same_moment == 1.0
        assert opposite_moment == -1.0
        checks += 2

    # Enumerating all perfect matchings verifies the random-matching mean (TR5).
    for size in (2, 4, 6, 8, 10):
        matchings = list(perfect_matchings(tuple(range(size))))
        for _ in range(20):
            weights = np.array([rng.randint(-4, 4) for _ in range(size)], dtype=float)
            empirical = sum(matching_average(weights, m) for m in matchings) / len(matchings)
            formula = ((float(np.sum(weights)) ** 2) - float(np.dot(weights, weights)))
            formula /= size * (size - 1)
            assert abs(empirical - formula) < 1e-10
            checks += 1

    # Rademacher randomization can lose the sharp factor d versus coherence.
    for size in range(1, 101):
        coefficients = np.ones(size)
        randomized_second_moment = float(np.dot(coefficients, coefficients))
        coherent_square = float(np.sum(coefficients) ** 2)
        assert coherent_square == size * randomized_second_moment
        checks += 1

    print(f"Traffic/U-statistic reflection checks passed: {checks}")


if __name__ == "__main__":
    main()
