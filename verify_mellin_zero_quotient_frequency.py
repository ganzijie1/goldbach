#!/usr/bin/env python3
"""Finite checks for the Mellin-zero to quotient-frequency interface."""

from __future__ import annotations

import cmath
import math


TOL = 5.0e-9
checks = 0


def close(left: complex | float, right: complex | float, factor: float = 1.0) -> None:
    global checks
    checks += 1
    if abs(left - right) > TOL * factor * max(1.0, abs(left), abs(right)):
        raise AssertionError((left, right))


def check(condition: bool, payload: object) -> None:
    global checks
    checks += 1
    if not condition:
        raise AssertionError(payload)


def phase(value: float) -> complex:
    return cmath.exp(2j * math.pi * value)


def mellin_wave(size: int, height: float) -> list[complex]:
    return [cmath.exp(1j * height * math.log(1.0 + index / size)) for index in range(size)]


def dft(values: list[complex]) -> list[complex]:
    size = len(values)
    if size < 1 or size & (size - 1):
        raise ValueError("radix-2 verification requires a power-of-two block")
    result = list(values)
    target = 0
    for source in range(1, size):
        bit = size >> 1
        while target & bit:
            target ^= bit
            bit >>= 1
        target ^= bit
        if source < target:
            result[source], result[target] = result[target], result[source]
    width = 2
    while width <= size:
        step = phase(-1.0 / width)
        half = width // 2
        for start in range(0, size, width):
            twiddle = 1 + 0j
            for offset in range(half):
                even = result[start + offset]
                odd = result[start + offset + half] * twiddle
                result[start + offset] = even + odd
                result[start + offset + half] = even - odd
                twiddle *= step
        width *= 2
    root = size**-0.5
    return [root * value for value in result]


def signed_frequency(size: int, frequency: int) -> int:
    return frequency if frequency <= size // 2 else frequency - size


def peak_frequency(values: list[complex]) -> int:
    transform = dft(values)
    peak = max(range(len(transform)), key=lambda index: abs(transform[index]))
    return signed_frequency(len(transform), peak)


def stationary_band(height: float) -> tuple[int, int]:
    sign = 1 if height >= 0 else -1
    low = max(0, math.floor(abs(height) / (4.0 * math.pi)) - 3)
    high = math.ceil(abs(height) / (2.0 * math.pi)) + 3
    if sign > 0:
        return low, high
    return -high, -low


def test_stationary_localization() -> None:
    for size in (512, 1024, 2048):
        for height in (-240.0, -160.0, -80.0, -40.0, 40.0, 80.0, 160.0, 240.0):
            peak = peak_frequency(mellin_wave(size, height))
            low, high = stationary_band(height)
            check(low <= peak <= high, (size, height, peak, (low, high)))


def test_product_and_resonance() -> None:
    for size in (256, 512, 1024):
        for large_height in (100.0, 300.0, 700.0, 1300.0):
            for effective_height in (-7.0, -2.0, 0.0, 3.0, 9.0):
                left = mellin_wave(size, large_height)
                right = mellin_wave(size, -large_height + effective_height)
                effective = mellin_wave(size, effective_height)
                product = [a * b for a, b in zip(left, right)]
                for actual, expected in zip(product, effective):
                    close(actual, expected, factor=size)
                if large_height == 700.0:
                    check(
                        peak_frequency(product) == peak_frequency(effective),
                        (size, large_height, effective_height),
                    )


def test_coherent_amplification() -> None:
    for size in (256, 512, 1024):
        base = mellin_wave(size, 5.0)
        base_energy = sum(abs(value) ** 2 for value in dft(base))
        for multiplicity in (2, 4, 8, 16):
            coherent = [multiplicity * value for value in base]
            coherent_energy = sum(abs(value) ** 2 for value in dft(coherent))
            close(coherent_energy, multiplicity**2 * base_energy, factor=size)


if __name__ == "__main__":
    test_stationary_localization()
    test_product_and_resonance()
    test_coherent_amplification()
    print(f"Mellin-zero quotient frequency: {checks:,} checks passed")
