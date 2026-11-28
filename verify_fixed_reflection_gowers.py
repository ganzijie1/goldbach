#!/usr/bin/env python3
"""Finite checks for the fixed-reflection Gowers obstruction."""

from __future__ import annotations

import cmath
import math


PRIMES = (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97)


def legendre(x: int, p: int) -> int:
    x %= p
    if x == 0:
        return 0
    value = pow(x, (p - 1) // 2, p)
    return 1 if value == 1 else -1


def dft(values: list[int]) -> list[complex]:
    p = len(values)
    return [
        sum(values[x] * cmath.exp(-2j * math.pi * xi * x / p) for x in range(p)) / p
        for xi in range(p)
    ]


def convolution(values: list[int], target: int) -> float:
    p = len(values)
    return sum(values[x] * values[(target - x) % p] for x in range(p)) / p


def close(a: complex, b: complex, tol: float = 2e-10) -> bool:
    return abs(a - b) <= tol


def main() -> None:
    checks = 0
    for p in PRIMES:
        assert p % 4 == 1
        inv2 = pow(2, -1, p)
        for target in range(p):
            center = target * inv2 % p
            values = [legendre(x - center, p) for x in range(p)]

            assert sum(values) == 0
            checks += 1

            for x in range(p):
                assert values[(target - x) % p] == values[x]
                checks += 1

            reflected = convolution(values, target)
            assert close(reflected, (p - 1) / p)
            checks += 1

            spectrum = dft(values)
            assert abs(spectrum[0]) < 2e-10
            checks += 1
            for xi in range(1, p):
                assert close(abs(spectrum[xi]), 1 / math.sqrt(p))
                checks += 1

            u2_fourth = sum(abs(z) ** 4 for z in spectrum)
            assert close(u2_fourth, (p - 1) / (p * p))
            checks += 1

            all_convolutions = [convolution(values, n) for n in range(p)]
            target_mean_square = sum(abs(z) ** 2 for z in all_convolutions) / p
            assert close(target_mean_square, u2_fourth)
            checks += 1

            # The linear parts of x and target-x are nonzero scalar multiples.
            linear_part_1 = (1,)
            linear_part_2 = (-1,)
            assert linear_part_2 == tuple(-entry for entry in linear_part_1)
            checks += 1

    print(f"fixed-reflection Gowers checks passed: {checks:,}")


if __name__ == "__main__":
    main()
