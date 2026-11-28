#!/usr/bin/env python3
"""Finite checks for the low-band sliding-window Cauchy interface."""

from __future__ import annotations

import cmath
import math
import random


TOL = 3.0e-8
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


def e(x: float) -> complex:
    return cmath.exp(2j * math.pi * x)


def dft(values: list[complex]) -> list[complex]:
    size = len(values)
    root = size**-0.5
    return [root * sum(value * e(-k * q / size) for q, value in enumerate(values)) for k in range(size)]


def sliding(values: list[complex], length: int) -> list[complex]:
    size = len(values)
    return [sum(values[(q + h) % size] for h in range(length)) for q in range(size)]


def cauchy_weight(size: int, k: int) -> float:
    return size * size / (2.0 * k * (size - k))


def cauchy_energy(transform: list[complex]) -> float:
    size = len(transform)
    return sum(cauchy_weight(size, k) * abs(transform[k]) ** 2 for k in range(1, size))


def test_random_arrays() -> None:
    rng = random.Random(733109)
    for size in (32, 48, 64, 96, 128, 192, 256):
        for _ in range(20):
            values = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(size)]
            mean = sum(values) / size
            values = [value - mean for value in values]
            transform = dft(values)
            close(transform[0], 0j, factor=size)
            energy = cauchy_energy(transform)

            # SV1 and SV2 for representative window lengths.
            lengths = sorted({1, 2, 3, size // 8, size // 4, size // 2, size - 1, size})
            for length in lengths:
                if not 1 <= length <= size:
                    continue
                block = sliding(values, length)
                direct = sum(abs(value) ** 2 for value in block) / length
                multiplier = 0.0
                for k in range(1, size):
                    kernel = sum(e(k * h / size) for h in range(length))
                    multiplier += abs(kernel) ** 2 / length * abs(transform[k]) ** 2
                close(direct, multiplier, factor=size)
                assert_le(direct, energy)

            # SV3 and SLV.
            cutoff = max(2, size // 16)
            low_energy = sum(
                cauchy_weight(size, k) * abs(transform[k]) ** 2
                for k in range(1, size)
                if min(k, size - k) < cutoff
            )
            window_bound = 0.0
            scale = 1
            while scale < cutoff:
                length = size // (8 * scale)
                if length < 1:
                    break
                shell_energy = sum(
                    cauchy_weight(size, k) * abs(transform[k]) ** 2
                    for k in range(1, size)
                    if scale <= min(k, size - k) < min(2 * scale, cutoff)
                )
                block = sliding(values, length)
                shell_bound = 4 * math.pi**2 / length * sum(abs(value) ** 2 for value in block)
                assert_le(shell_energy, shell_bound)
                window_bound += shell_bound
                scale *= 2
            assert_le(low_energy, window_bound)


def test_zero_mode_and_anchor() -> None:
    rng = random.Random(902117)
    for size in (32, 48, 64, 96, 128, 192, 256):
        for _ in range(30):
            values = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(size)]
            mass = sum(values)
            mean = mass / size
            centered = [value - mean for value in values]
            length = size // 8
            raw_block = sliding(values, length)
            centered_block = sliding(centered, length)
            raw_variance = sum(abs(value) ** 2 for value in raw_block) / length
            centered_variance = sum(abs(value) ** 2 for value in centered_block) / length
            zero_contribution = length * abs(mass) ** 2 / size
            close(raw_variance, zero_contribution + centered_variance, factor=size)
            assert_le(centered_variance, raw_variance)
            assert_le(abs(mass) ** 2, 16.0 * raw_variance)


def test_pure_waves() -> None:
    for size in (64, 96, 128, 192, 256):
        for frequency in (1, 2, 3, 5):
            if 16 * frequency > size:
                continue
            values = [e(frequency * q / size) for q in range(size)]
            close(sum(values), 0j, factor=size)
            transform = dft(values)
            energy = cauchy_energy(transform)
            length = size // (8 * frequency)
            variance = sum(abs(value) ** 2 for value in sliding(values, length)) / length
            assert_le(variance, energy)
            global checks
            checks += 1
            if variance <= size / 100:
                raise AssertionError("zero-mass low wave had artificially small window variance")


def test_physical_scale() -> None:
    for modulus in (101, 1009, 10007):
        for log_factor in (2.0, 5.0, 11.0):
            omega = 0.2
            ratio = log_factor / (modulus * omega**2)
            h_min = 1.0 / ratio
            delta_min = modulus * h_min
            close(delta_min, modulus**2 * omega**2 / log_factor)


if __name__ == "__main__":
    test_random_arrays()
    test_zero_mode_and_anchor()
    test_pure_waves()
    test_physical_scale()
    print(f"low-band sliding variance: {checks:,} checks passed")
