#!/usr/bin/env python3
"""Finite checks for the tropical/log-curvature reduction."""

from __future__ import annotations

import cmath
import random

import numpy as np


def rectangular_differences(x: np.ndarray) -> np.ndarray:
    return (
        x[:, None, :, None]
        + x[None, :, None, :]
        - x[:, None, None, :]
        - x[None, :, :, None]
    )


def main() -> None:
    rng = random.Random(20261126)
    checks = 0

    for m in range(2, 10):
        for n in range(2, 10):
            for _ in range(50):
                x = np.array(
                    [[rng.uniform(-4.0, 4.0) for _ in range(n)] for _ in range(m)]
                )
                row_mean = np.mean(x, axis=1, keepdims=True)
                column_mean = np.mean(x, axis=0, keepdims=True)
                grand_mean = float(np.mean(x))
                interaction = x - row_mean - column_mean + grand_mean
                distance = float(np.mean(interaction**2))
                delta = rectangular_differences(x)
                curvature = float(np.mean(delta**2))
                assert abs(curvature - 4 * distance) < 1e-10
                assert np.max(np.abs(np.mean(interaction, axis=0))) < 1e-12
                assert np.max(np.abs(np.mean(interaction, axis=1))) < 1e-12
                checks += 3

                anchor_errors = []
                for a in range(m):
                    for b in range(n):
                        approximation = x[:, b, None] + x[a, :][None, :] - x[a, b]
                        error = float(np.mean((x - approximation) ** 2))
                        anchored_delta = float(np.mean(delta[:, a, :, b] ** 2))
                        assert abs(error - anchored_delta) < 1e-11
                        anchor_errors.append(error)
                        checks += 1
                assert abs(float(np.mean(anchor_errors)) - curvature) < 1e-11
                assert distance <= min(anchor_errors) + 1e-11
                checks += 2

    for _ in range(100_000):
        rho = [rng.uniform(0.03, 4.0) for _ in range(4)]
        theta = [rng.uniform(-3.14, 3.14) for _ in range(4)]
        values = [rho[k] * cmath.exp(1j * theta[k]) for k in range(4)]
        minor = values[0] * values[3] - values[1] * values[2]
        p = rho[0] * rho[3]
        q = rho[1] * rho[2]
        delta_x = np.log(p / q)
        delta_theta = theta[0] + theta[3] - theta[1] - theta[2]
        polar = 4 * p * q * (
            np.sinh(delta_x / 2) ** 2 + np.sin(delta_theta / 2) ** 2
        )
        assert abs(abs(minor) ** 2 - polar) < 1e-9
        lower = min(rho) ** 4 * delta_x**2
        assert abs(minor) ** 2 + 1e-10 >= lower
        checks += 2

    # Tropical leading terms: unequal valuations cannot cancel; equal
    # valuations reduce exactly to the initial-coefficient determinant.
    for _ in range(50_000):
        valuations = [rng.randrange(7) for _ in range(4)]
        coefficients = [
            rng.uniform(0.2, 2.0) * cmath.exp(1j * rng.uniform(-3.14, 3.14))
            for _ in range(4)
        ]
        p = valuations[0] + valuations[3]
        q = valuations[1] + valuations[2]
        terms: dict[int, complex] = {}
        terms[p] = terms.get(p, 0j) + coefficients[0] * coefficients[3]
        terms[q] = terms.get(q, 0j) - coefficients[1] * coefficients[2]
        nonzero = {power: value for power, value in terms.items() if abs(value) > 1e-12}
        if p != q:
            assert min(nonzero) == min(p, q)
        else:
            expected = coefficients[0] * coefficients[3] - coefficients[1] * coefficients[2]
            assert abs(terms[p] - expected) < 1e-12
        checks += 1

    for m in range(2, 12):
        for n in range(2, 12):
            row_potential = np.array([rng.randrange(-8, 9) for _ in range(m)])
            column_potential = np.array([rng.randrange(-8, 9) for _ in range(n)])
            valuation = row_potential[:, None] + column_potential[None, :]
            assert np.all(rectangular_differences(valuation) == 0)
            recovered = valuation[:, 0, None] + valuation[0, :][None, :] - valuation[0, 0]
            assert np.array_equal(valuation, recovered)
            checks += 2

    print(f"tropical log-curvature checks passed: {checks:,}")


if __name__ == "__main__":
    main()
