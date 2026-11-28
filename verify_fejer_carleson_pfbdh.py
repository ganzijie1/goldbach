#!/usr/bin/env python3
"""Finite checks for the Fejer--Carleson PFBDH interface."""

from __future__ import annotations

import cmath
import math
import random


TOL = 5.0e-8
checks = 0


def close(left: complex | float, right: complex | float, factor: float = 1.0) -> None:
    global checks
    checks += 1
    if abs(left - right) > TOL * factor * max(1.0, abs(left), abs(right)):
        raise AssertionError((left, right))


def assert_le(left: float, right: float) -> None:
    global checks
    checks += 1
    if left > right + TOL * max(1.0, abs(left), abs(right)):
        raise AssertionError((left, right))


def phase(value: float) -> complex:
    return cmath.exp(2j * math.pi * value)


def dft(values: list[complex]) -> list[complex]:
    size = len(values)
    root = size**-0.5
    return [root * sum(value * phase(-k * q / size) for q, value in enumerate(values)) for k in range(size)]


def sliding(values: list[complex], length: int) -> list[complex]:
    size = len(values)
    return [sum(values[(q + h) % size] for h in range(length)) for q in range(size)]


def correlation(values: list[complex], shift: int) -> complex:
    size = len(values)
    return sum(values[(q + shift) % size] * values[q].conjugate() for q in range(size))


def kernel(size: int, length: int, frequency: int) -> float:
    return abs(sum(phase(frequency * h / size) for h in range(length))) ** 2 / length


def spectral_mass(transform: list[complex], radius: float) -> float:
    size = len(transform)
    return sum(
        abs(value) ** 2
        for k, value in enumerate(transform)
        if min(k, size - k) / size <= radius + 1.0e-15
    )


def test_exact_identities() -> None:
    rng = random.Random(613357)
    for size in (32, 48, 64, 96, 128, 192):
        for _ in range(20):
            values = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(size)]
            transform = dft(values)
            for length in sorted({1, 2, 3, size // 16, size // 8, size // 4, size // 2}):
                if length < 1:
                    continue
                direct = sum(abs(value) ** 2 for value in sliding(values, length))
                shifted = 0j
                for difference in range(-(length - 1), length):
                    shifted += (length - abs(difference)) * correlation(values, difference)
                close(direct, shifted, factor=size)

                spectral = sum(
                    length * kernel(size, length, frequency) * abs(value) ** 2
                    for frequency, value in enumerate(transform)
                )
                close(direct, spectral, factor=size)

                variance = direct / length
                local = spectral_mass(transform, 1.0 / (2.0 * length))
                assert_le(local, math.pi**2 * variance / (4.0 * length))

                for difference in (-5, -2, -1, 0, 1, 3, 7):
                    direct_correlation = correlation(values, difference)
                    spectral_correlation = sum(
                        abs(value) ** 2 * phase(frequency * difference / size)
                        for frequency, value in enumerate(transform)
                    )
                    close(direct_correlation, spectral_correlation, factor=size)


def test_carleson_upper_bound() -> None:
    rng = random.Random(119033)
    for size in (32, 64, 96, 128, 192, 256):
        for _ in range(30):
            values = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(size)]
            transform = dft(values)
            for length in sorted({2, 3, 4, size // 16, size // 8, size // 4}):
                if not 2 <= length <= size // 2:
                    continue
                # The smallest A for M(u) <= A*u on the finite frequency grid.
                carleson = 0.0
                for radius_index in range(max(1, math.ceil(size / length)), size // 2 + 1):
                    radius = radius_index / size
                    carleson = max(carleson, spectral_mass(transform, radius) / radius)
                carleson = max(carleson, length * spectral_mass(transform, 1.0 / length))
                variance = sum(abs(value) ** 2 for value in sliding(values, length)) / length
                assert_le(variance, 2.0 * carleson)


def test_first_mode_concentration() -> None:
    for size in (32, 64, 128, 256, 512):
        values = [phase(q / size) for q in range(size)]
        transform = dft(values)
        total = sum(abs(value) ** 2 for value in transform)
        close(total, size)
        length = size // 8
        local = spectral_mass(transform, 1.0 / (2.0 * length))
        close(local, total)
        variance = sum(abs(value) ** 2 for value in sliding(values, length)) / length
        global_average = total / size
        global checks
        checks += 1
        if variance <= 10.0 * global_average:
            raise AssertionError("first-mode concentration did not inflate sliding variance")


if __name__ == "__main__":
    test_exact_identities()
    test_carleson_upper_bound()
    test_first_mode_concentration()
    print(f"Fejer--Carleson PFBDH: {checks:,} checks passed")
