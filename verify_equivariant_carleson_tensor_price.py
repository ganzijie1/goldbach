#!/usr/bin/env python3
"""Finite checks for the equivariant Carleson tensor price."""

from __future__ import annotations

import math
import random


TOL = 2.0e-10
checks = 0


def close(left: float, right: float, factor: float = 1.0) -> None:
    global checks
    checks += 1
    if abs(left - right) > TOL * factor * max(1.0, abs(left), abs(right)):
        raise AssertionError((left, right))


def assert_le(left: float, right: float) -> None:
    global checks
    checks += 1
    if left > right + TOL * max(1.0, abs(left), abs(right)):
        raise AssertionError((left, right))


def convolution(left: list[float], right: list[float]) -> list[float]:
    size = len(left)
    return [sum(left[a] * right[(k - a) % size] for a in range(size)) for k in range(size)]


def intervals(size: int):
    for length in range(1, size + 1):
        for start in range(size):
            yield [(start + offset) % size for offset in range(length)]


def density(measure: list[float]) -> float:
    size = len(measure)
    return max(size * sum(measure[index] for index in interval) / len(interval) for interval in intervals(size))


def test_convolution_density() -> None:
    rng = random.Random(884123)
    for size in (5, 7, 8, 11, 16, 23):
        for _ in range(20):
            left = [rng.random() ** 2 for _ in range(size)]
            right = [rng.random() ** 2 for _ in range(size)]
            product = convolution(left, right)
            left_mass = sum(left)
            right_mass = sum(right)
            product_mass = sum(product)
            close(product_mass, left_mass * right_mass, factor=size)
            product_density = density(product)
            assert_le(product_density, density(left) * right_mass)
            assert_le(product_density, density(right) * left_mass)
            assert_le(
                product_density / product_mass,
                min(density(left) / left_mass, density(right) / right_mass),
            )


def test_tagged_energy_and_erasure() -> None:
    rng = random.Random(197731)
    for size in (3, 5, 8, 13, 21, 32):
        for _ in range(40):
            left = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(size)]
            right = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(size)]
            for frequency in range(size):
                tagged_energy = sum(
                    abs(left[a] * right[(frequency - a) % size]) ** 2
                    for a in range(size)
                )
                measure_convolution = sum(
                    abs(left[a]) ** 2 * abs(right[(frequency - a) % size]) ** 2
                    for a in range(size)
                )
                close(tagged_energy, measure_convolution, factor=size)
                erased = sum(left[a] * right[(frequency - a) % size] for a in range(size))
                assert_le(abs(erased) ** 2, size * tagged_energy)


def test_exact_erasure_norm() -> None:
    for size in (2, 3, 5, 8, 13, 21, 34, 55):
        aligned = [1.0 / math.sqrt(size)] * size
        input_norm = math.sqrt(sum(value * value for value in aligned))
        output = sum(aligned)
        close(input_norm, 1.0)
        close(output, math.sqrt(size))
        close(output * output, size * input_norm * input_norm)


if __name__ == "__main__":
    test_convolution_density()
    test_tagged_energy_and_erasure()
    test_exact_erasure_norm()
    print(f"equivariant Carleson tensor price: {checks:,} checks passed")
