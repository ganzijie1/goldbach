"""Finite checks for the scaled Hardy feature modulus in the WHL bridge."""

from __future__ import annotations

import math

import numpy as np


def scaled_gram(n: int, u: float, v: float) -> float:
    alpha = 1.0 / math.log(n)
    beta = 0.125
    total = 0.0
    for gamma in (alpha, beta):
        total += n ** (-2.0 * gamma) * (
            max(u, v) ** (-2.0 - 2.0 * gamma) - 1.0
        ) / (2.0 + 2.0 * gamma)
    return 2.0 * math.pi * math.sqrt(u * v) * total


def feature_distance_sq(n: int, u: float, v: float) -> float:
    value = (
        scaled_gram(n, u, u)
        + scaled_gram(n, v, v)
        - 2.0 * scaled_gram(n, u, v)
    )
    return max(0.0, value)


def main() -> None:
    eps = 0.1
    grid = np.linspace(eps, 1.0 - eps, 161)
    worst_holder = 0.0
    worst_norm = 0.0
    checks = 0
    for n in (64, 256, 1024, 10_000, 1_000_000):
        norms = [math.sqrt(scaled_gram(n, u, u)) for u in grid]
        worst_norm = max(worst_norm, max(norms))
        for i, u in enumerate(grid):
            for v in grid[max(0, i - 4) : min(len(grid), i + 5)]:
                if u == v:
                    continue
                ratio = math.sqrt(feature_distance_sq(n, u, v)) / math.sqrt(abs(u - v))
                worst_holder = max(worst_holder, ratio)
                checks += 1
    assert math.isfinite(worst_norm) and worst_norm < 20.0
    assert math.isfinite(worst_holder) and worst_holder < 50.0
    print(
        f"verified {checks} scaled feature pairs "
        f"(max norm={worst_norm:.6f}, max 1/2-Holder ratio={worst_holder:.6f})"
    )


if __name__ == "__main__":
    main()

