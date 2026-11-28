"""Finite checks of the root-of-unity target projection and its sharpness."""

from __future__ import annotations

import cmath
import random


def evaluate(coeffs: dict[int, complex], alpha: float) -> complex:
    return sum(c * cmath.exp(2j * cmath.pi * m * alpha) for m, c in coeffs.items())


def projected_value(coeffs: dict[int, complex], modulus: int, alpha: float) -> complex:
    return sum(evaluate(coeffs, alpha + a / modulus) for a in range(modulus)) / modulus


def selected_value(coeffs: dict[int, complex], modulus: int, alpha: float) -> complex:
    return evaluate({m: c for m, c in coeffs.items() if m % modulus == 0}, alpha)


def coefficient_energy(coeffs: dict[int, complex]) -> float:
    return sum(abs(c) ** 2 for c in coeffs.values())


rng = random.Random(20261126)
checks = 0

for modulus in range(2, 14):
    for _ in range(40):
        coeffs = {
            m: complex(rng.randint(-9, 9), rng.randint(-9, 9))
            for m in range(-24, 25)
        }
        selected = {m: c for m, c in coeffs.items() if m % modulus == 0}

        for _ in range(8):
            alpha = rng.random()
            assert abs(projected_value(coeffs, modulus, alpha) - selected_value(coeffs, modulus, alpha)) < 1e-10
            checks += 1

        assert coefficient_energy(selected) <= coefficient_energy(coeffs) + 1e-12
        checks += 1

    # Sharpness within the class of exact squares: (e(N alpha))^2 survives.
    square = {2 * modulus: 1.0 + 0.0j}
    for _ in range(8):
        alpha = rng.random()
        assert abs(projected_value(square, modulus, alpha) - evaluate(square, alpha)) < 1e-12
        checks += 1
    assert coefficient_energy(square) == 1.0
    checks += 1

print(f"verified {checks} sparse-target projection identities and sharpness checks")
