"""Deterministic checks for critical-model-second-chaos-projection.md."""

from __future__ import annotations

import cmath
import math
import random


TAU = 2.0 * math.pi
TOL = 2.0e-9


def dft(values: list[complex]) -> list[complex]:
    size = len(values)
    return [
        sum(value * cmath.exp(-1j * TAU * frequency * index / size)
            for index, value in enumerate(values))
        for frequency in range(size)
    ]


def close(left: complex, right: complex, scale: float = 1.0) -> bool:
    return abs(left - right) <= TOL * max(scale, abs(left), abs(right))


def check_continuous_model_modes() -> int:
    checks = 0
    for size in range(2, 101):
        for frequency in range(-3 * size, 3 * size + 1):
            if frequency == 0:
                integral = float(size)
            else:
                integral = size * (
                    cmath.exp(-1j * TAU * frequency) - 1.0
                ) / (-1j * TAU * frequency)
            expected = float(size) if frequency == 0 else 0.0
            assert close(integral, expected, scale=size)
            checks += 1
    return checks


def check_reflected_product_transform() -> int:
    rng = random.Random(0xC017D)
    checks = 0
    for size in range(2, 42):
        for _ in range(9):
            values = [
                complex(rng.randint(-7, 7), rng.randint(-7, 7))
                for _ in range(size)
            ]
            spectrum = dft(values)
            reflected_product = [
                values[index] * values[(-index) % size]
                for index in range(size)
            ]
            direct = dft(reflected_product)
            for frequency in range(size):
                spectral = sum(
                    spectrum[xi] * spectrum[(xi - frequency) % size]
                    for xi in range(size)
                ) / size
                assert close(direct[frequency], spectral, scale=size**3)
                checks += 1
    return checks


def check_zero_mean_character_obstruction() -> int:
    checks = 0
    for size in range(3, 101):
        for character in range(1, size):
            values = [
                cmath.exp(1j * TAU * character * index / size)
                for index in range(size)
            ]
            spectrum = dft(values)
            assert close(spectrum[0], 0.0, scale=size)
            checks += 1

            reflected_product = [
                values[index] * values[(-index) % size]
                for index in range(size)
            ]
            direct = dft(reflected_product)
            assert close(direct[0], size, scale=size)
            checks += 1
            for frequency in range(1, size):
                assert close(direct[frequency], 0.0, scale=size)
                checks += 1
    return checks


def check_shifted_pair_mode() -> int:
    checks = 0
    for size in range(5, 81):
        for left in range(1, min(size, 9)):
            right = (left + 2) % size
            if right == 0:
                continue
            values = [
                cmath.exp(1j * TAU * left * index / size)
                + (1.0 + 0.3j)
                * cmath.exp(1j * TAU * right * index / size)
                for index in range(size)
            ]
            spectrum = dft(values)
            assert close(spectrum[0], 0.0, scale=size)
            checks += 1
            reflected = dft([
                values[index] * values[(-index) % size]
                for index in range(size)
            ])
            nonzero_energy = sum(abs(value) ** 2 for value in reflected[1:])
            assert nonzero_energy > size**2
            checks += 1
    return checks


def main() -> None:
    checks = 0
    checks += check_continuous_model_modes()
    checks += check_reflected_product_transform()
    checks += check_zero_mean_character_obstruction()
    checks += check_shifted_pair_mode()
    print(f"Critical model second-chaos projection: {checks:,} checks passed")


if __name__ == "__main__":
    main()
