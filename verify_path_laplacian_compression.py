"""Checks the exact path-Laplacian spectrum and its high-mode bound."""

from __future__ import annotations

import math
import random


def check_once(rng: random.Random, size: int, cutoff: int) -> int:
    values = [rng.uniform(-1.0, 1.0) for _ in range(size)]
    mean = sum(values) / size
    z = [value - mean for value in values]

    cumulative = []
    running = 0.0
    for value in z[:-1]:
        running += value
        cumulative.append(running)

    coefficients = []
    eigenvalues = []
    scale = math.sqrt(2.0 / size)
    for frequency in range(1, size):
        coefficient = sum(
            value * scale * math.sin(math.pi * frequency * (index + 1) / size)
            for index, value in enumerate(cumulative)
        )
        coefficients.append(coefficient)
        eigenvalues.append(4.0 * math.sin(math.pi * frequency / (2.0 * size)) ** 2)

    cumulative_energy = sum(value * value for value in cumulative)
    spectral_energy = sum(value * value for value in coefficients)
    assert math.isclose(cumulative_energy, spectral_energy, rel_tol=1e-10, abs_tol=1e-10)

    gradient_energy = sum(value * value for value in z)
    weighted_spectral_energy = sum(
        eigenvalue * coefficient * coefficient
        for eigenvalue, coefficient in zip(eigenvalues, coefficients)
    )
    assert math.isclose(
        gradient_energy, weighted_spectral_energy, rel_tol=1e-10, abs_tol=1e-10
    )

    high_energy = sum(value * value for value in coefficients[cutoff:])
    threshold = eigenvalues[cutoff]
    assert high_energy <= gradient_energy / threshold + 1e-9

    lower_bound = 4.0 * (cutoff + 1) ** 2 / size**2
    # sin(x)>=2x/pi on [0,pi/2].
    assert threshold + 1e-12 >= lower_bound
    return 4


def main() -> None:
    rng = random.Random(20261127)
    checks = 0
    for size in range(4, 65):
        for _ in range(20):
            cutoff = rng.randint(1, size - 2)
            checks += check_once(rng, size, cutoff)
    print(f"path-Laplacian checks passed: {checks}")


if __name__ == "__main__":
    main()

