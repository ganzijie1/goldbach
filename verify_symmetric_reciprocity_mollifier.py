#!/usr/bin/env python3
"""Verify the local mollifier linearization used in the reciprocity audit."""

from __future__ import annotations

import cmath
import random
from fractions import Fraction


def hecke_values(alpha: complex, length: int) -> list[complex]:
    lam = [1.0 + 0.0j, alpha + 1 / alpha]
    for _ in range(2, length + 1):
        lam.append(lam[1] * lam[-1] - lam[-2])
    return lam[: length + 1]


def modified_values(lam: list[complex], p: int) -> list[complex]:
    out: list[complex] = []
    for k, value in enumerate(lam):
        out.append(value if k < 2 else value - lam[k - 2] / p)
    return out


def expand_mollifier_square(
    coeffs: list[complex], p: int
) -> list[complex]:
    max_exp = 2 * (len(coeffs) - 1)
    weights = [0.0 + 0.0j for _ in range(max_exp + 1)]
    for i, ai in enumerate(coeffs):
        for j, aj in enumerate(coeffs):
            for d in range(min(i, j) + 1):
                k = i + j - 2 * d
                for e in range(k // 2 + 1):
                    weights[k - 2 * e] += ai * aj.conjugate() * p ** (-e)
    return weights


def main() -> None:
    rng = random.Random(20261127)
    checks = 0

    for p in (2, 3, 5, 7, 11, 17, 29):
        for sample in range(37):
            angle = 2.0 * cmath.pi * (sample + 0.37) / 37
            alpha = cmath.exp(1j * angle)
            lam = hecke_values(alpha, 14)
            star = modified_values(lam, p)

            for k in range(15):
                reconstructed = sum(
                    p ** (-j) * star[k - 2 * j] for j in range(k // 2 + 1)
                )
                assert abs(reconstructed - lam[k]) < 2e-11
                checks += 1

            assert abs(abs(star[1]) ** 2 - (star[2] + 1 + 1 / p)) < 2e-11
            checks += 1

            for degree in range(1, 7):
                coeffs = [
                    complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
                    for _ in range(degree + 1)
                ]
                direct = abs(sum(a * lam[k] for k, a in enumerate(coeffs))) ** 2
                weights = expand_mollifier_square(coeffs, p)
                spectral = sum(weight * star[k] for k, weight in enumerate(weights))
                assert abs(direct - spectral) < 2e-9, (p, degree, direct, spectral)
                checks += 1

    theta = Fraction(7, 64)
    rho0 = Fraction(143, 277)
    scalar_dual = Fraction(1, 2) + theta + 2 * rho0
    assert scalar_dual > 1
    assert Fraction(24, 47) < rho0 < Fraction(12, 23)
    checks += 3

    print(f"symmetric reciprocity mollifier audit verified: {checks} checks")


if __name__ == "__main__":
    main()
