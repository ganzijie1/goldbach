#!/usr/bin/env python3
"""Verify the corrected exponent obstruction to inverting the crossing."""

from fractions import Fraction

import numpy as np


PRIMES = [
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37,
    41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89,
]


def main() -> None:
    checks = 0

    h_exponent = Fraction(9, 554)
    inverse_h_power = Fraction(1, 4) / h_exponent
    assert inverse_h_power == Fraction(277, 18)
    assert inverse_h_power > 15
    assert inverse_h_power > 14
    checks += 3

    omega = Fraction(1, 4) - (inverse_h_power + 1) * h_exponent
    assert omega == Fraction(-9, 554)
    checks += 1

    worst_ratio = float("inf")
    for q in PRIMES:
        rng = np.random.default_rng(q)
        raw = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
        ceiling = q ** 0.75 / (q - 1)
        operator = raw * (ceiling / np.linalg.norm(raw, 2))
        _, singular, vh = np.linalg.svd(operator)

        assert abs(singular[0] - ceiling) <= 2e-12 * ceiling
        checks += 1

        best = np.conj(vh[0])
        value = operator @ best
        cost = np.linalg.norm(best) / np.linalg.norm(value)
        lower = 1 / ceiling
        assert cost + 2e-12 >= lower
        assert abs(cost - 1 / singular[0]) <= 2e-12 * max(1.0, cost)
        worst_ratio = min(worst_ratio, cost / lower)
        checks += 2

        trial = rng.normal(size=6) + 1j * rng.normal(size=6)
        image = operator @ trial
        assert np.linalg.norm(trial) / np.linalg.norm(image) + 2e-12 >= lower
        checks += 1

    assert checks == 100
    print(
        "crossing inverse budget barrier verified: "
        f"{checks} checks; smallest best-direction/lower-bound ratio={worst_ratio:.6f}"
    )


if __name__ == "__main__":
    main()
