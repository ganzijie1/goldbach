#!/usr/bin/env python3
"""Checks for translated unramified GL3 x GL2 Rankin--Selberg samples."""

from __future__ import annotations

import cmath
import math
from fractions import Fraction

import numpy as np


RNG = np.random.default_rng(20261127)
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def complete_h(vars_: tuple[complex, ...], degree: int) -> complex:
    if degree < 0:
        return 0j
    coeff = [0j] * (degree + 1)
    coeff[0] = 1.0 + 0j
    for z in vars_:
        nxt = [0j] * (degree + 1)
        for n in range(degree + 1):
            power = 1.0 + 0j
            for k in range(n, -1, -1):
                nxt[n] += coeff[k] * power
                power *= z
        coeff = nxt
    return coeff[degree]


def schur_two_row(alpha: tuple[complex, complex, complex], a: int,
                  b: int) -> complex:
    # Jacobi--Trudi for partition (a,b,0), a >= b >= 0.
    return (complete_h(alpha, a) * complete_h(alpha, b)
            - complete_h(alpha, a + 1) * complete_h(alpha, b - 1))


def gl3_dim(x: int, y: int) -> int:
    # Partition (x+y,x,0).
    return (x + 1) * (y + 1) * (x + y + 2) // 2


def phase_tuple(n: int) -> tuple[complex, ...]:
    angles = RNG.uniform(-math.pi, math.pi, size=n)
    return tuple(cmath.exp(1j * float(a)) for a in angles)


def reindexed_sum(p: int, v: int, j: int, k: int,
                  alpha: tuple[complex, complex, complex],
                  beta: tuple[complex, complex], cutoff: int) -> complex:
    omega = beta[0] * beta[1]
    total = 0j
    for x in range(cutoff + 1):
        for y in range(max(0, v - k), cutoff + 1):
            d = y + k - v
            total += (p ** (-x - y / 2)
                      * schur_two_row(alpha, x + y, x)
                      * omega ** x * complete_h(beta, d))
    return p ** (-(v + k) / 2) * omega ** (-j) * total


def direct_mu_sum(p: int, v: int, j: int, k: int,
                  alpha: tuple[complex, complex, complex],
                  beta: tuple[complex, complex], cutoff: int) -> complex:
    omega = beta[0] * beta[1]
    total = 0j
    # Enumerate exactly the image of 0 <= x,y <= cutoff.
    for x in range(cutoff + 1):
        for y in range(max(0, v - k), cutoff + 1):
            mu2 = x - j
            mu1 = x + y - v - j
            check(mu1 + v + j >= mu2 + j >= 0, "GL3 support")
            check(mu1 + k >= mu2, "GL2 support")
            a = mu1 + v + j
            b = mu2 + j
            d = mu1 + k - mu2
            measure = p ** (mu1 - mu2)
            w3 = p ** (-a) * schur_two_row(alpha, a, b)
            w2 = p ** (-d / 2) * omega ** mu2 * complete_h(beta, d)
            total += measure * w3 * w2
    return total


def cauchy_coeff(alpha: tuple[complex, complex, complex],
                 beta: tuple[complex, complex], degree: int) -> complex:
    # Coefficient of z^degree in prod_(i,r)(1-z alpha_i beta_r)^(-1).
    variables = tuple(a * b for a in alpha for b in beta)
    return complete_h(variables, degree)


def local_checks() -> None:
    for p in (2, 3, 5, 11):
        for _ in range(5):
            alpha = phase_tuple(3)
            beta = phase_tuple(2)
            omega = beta[0] * beta[1]
            for v in range(5):
                for j in range(4):
                    for k in range(5):
                        lhs = direct_mu_sum(p, v, j, k, alpha, beta, 5)
                        rhs = reindexed_sum(p, v, j, k, alpha, beta, 5)
                        check(abs(lhs - rhs) < 2e-8,
                              "direct/reindexed Whittaker sum")
                        base_j0 = reindexed_sum(p, v, 0, k, alpha, beta, 5)
                        check(abs(rhs - omega ** (-j) * base_j0) < 2e-8,
                              "J is a central unit phase")

            for x in range(7):
                for y in range(7):
                    sval = schur_two_row(alpha, x + y, x)
                    check(abs(sval) <= gl3_dim(x, y) + 1e-8,
                          "GL3 character bounded by dimension")
                    check(abs(complete_h(beta, y)) <= y + 1 + 1e-8,
                          "GL2 character bounded by dimension")

            # Homogeneous Cauchy identity degree by degree.
            for degree in range(11):
                partitions = 0j
                for x in range(degree // 2 + 1):
                    y = degree - 2 * x
                    partitions += (schur_two_row(alpha, x + y, x)
                                   * omega ** x * complete_h(beta, y))
                check(abs(partitions - cauchy_coeff(alpha, beta, degree))
                      < 2e-8, "Cauchy coefficient identity")


def exponent_checks() -> None:
    for v in range(80):
        for k in range(80):
            y0 = max(0, v - k)
            sigma = Fraction(v + k + y0, 2)
            expected = Fraction(v, 1) if v >= k else Fraction(v + k, 2)
            check(sigma == expected, "piecewise local exponent")
            check(sigma >= Fraction(v + k, 2), "baseline square-root decay")

    omega = Fraction(1, 4) - Fraction(3, 2) * Fraction(9, 554)
    check(omega == Fraction(125, 554), "generic wrapper exponent")
    check(omega > 0, "generic wrapper leaves a power saving")


def finite_global_energy_checks() -> None:
    # The exact majorant sum factorizes and is O(H) on dyadic boxes.
    for xscale in (8, 16, 32, 64):
        for hscale in (4, 8, 16, 32):
            vs = range(xscale, 2 * xscale)
            js = range(hscale, 2 * hscale)
            ks = range(hscale, 2 * hscale)
            energy = sum(1.0 / (v * k) for v in vs for _j in js for k in ks)
            check(energy <= 2.0 * hscale, "dyadic global sample energy")


def main() -> None:
    local_checks()
    exponent_checks()
    finite_global_energy_checks()
    print(f"translated Rankin--Selberg energy: {CHECKS} checks passed")


if __name__ == "__main__":
    main()
