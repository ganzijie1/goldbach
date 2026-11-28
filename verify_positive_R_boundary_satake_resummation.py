#!/usr/bin/env python3
"""Checks for the positive-R radial Casselman--Shalika resummation."""

from __future__ import annotations

import cmath
import math

import numpy as np


RNG = np.random.default_rng(20261127)
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def h2(m: int, g1: complex, g2: complex) -> complex:
    return sum(g1 ** (m - j) * g2 ** j for j in range(m + 1))


def radial_partial(p: int, g1: complex, g2: complex, z: complex,
                   cutoff: int) -> complex:
    return sum(z ** m * p ** (-m / 2) * h2(m, g1, g2)
               for m in range(1, cutoff + 1))


def local_checks() -> None:
    for p in (2, 3, 5, 7, 11, 29, 101):
        a = p ** -0.5
        for _ in range(50):
            g1 = cmath.exp(1j * float(RNG.uniform(-math.pi, math.pi)))
            g2 = cmath.exp(1j * float(RNG.uniform(-math.pi, math.pi)))
            z = cmath.exp(1j * float(RNG.uniform(-math.pi, math.pi)))
            exact = 1 / ((1 - a * g1 * z) * (1 - a * g2 * z)) - 1
            approx = radial_partial(p, g1, g2, z, 160)
            check(abs(approx - exact) < (3e-8 if p == 2 else 1e-10),
                  "Casselman--Shalika radial generating function")
            full = exact + 1
            check(abs(full) <= (1 - a) ** -2 + 1e-10,
                  "upper unitary multiplier bound")
            check(abs(full) >= (1 + a) ** -2 - 1e-10,
                  "lower unitary multiplier bound")


def subpower_checks() -> None:
    # Primorial products: log multiplier / log conductor tends to zero.
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
              53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107]
    log_u = 0.0
    log_cost = 0.0
    ratios = []
    for index, p in enumerate(primes):
        log_u += math.log(p)
        log_cost += -2 * math.log(1 - p ** -0.5)
        ratios.append(log_cost / log_u)
        if index >= 8:
            check(ratios[index] <= ratios[index - 1] + 1e-12,
                  "primorial effective exponent decreases")
    check(ratios[-1] < 0.5 * ratios[3],
          "small-prime constant is diluted asymptotically")


def modulation_checks() -> None:
    for n in (3, 5, 8, 13):
        phases = np.exp(2j * math.pi * np.arange(n) / n)
        for shift in range(n):
            matrix = np.zeros((n, n), dtype=complex)
            for i in range(n):
                matrix[(i + shift) % n, i] = phases[i] ** shift
            singular = np.linalg.svd(matrix, compute_uv=False)
            check(np.allclose(singular, np.ones(n)),
                  "character modulation/translation is unitary")


def main() -> None:
    local_checks()
    subpower_checks()
    modulation_checks()
    print(f"positive-R Satake resummation: {CHECKS} checks passed")


if __name__ == "__main__":
    main()
