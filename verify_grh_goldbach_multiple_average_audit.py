#!/usr/bin/env python3
"""Algebra and scale checks for the GRH multiple-average audit."""

from __future__ import annotations

import math
import random


TOL = 1.0e-11
checks = 0


def close(left: float, right: float) -> None:
    global checks
    checks += 1
    if abs(left - right) > TOL * max(1.0, abs(left), abs(right)):
        raise AssertionError((left, right))


def test_centering_decomposition() -> None:
    rng = random.Random(500821)
    for _ in range(5000):
        phi = rng.randrange(1, 500)
        gq = rng.uniform(-1.0e5, 1.0e5)
        gall = rng.uniform(-1.0e5, 1.0e5)
        model = rng.uniform(-1.0e5, 1.0e5)
        left = gq - model
        right = (gq - gall / phi) + (gall / phi - model)
        close(left, right)


def test_dyadic_differencing() -> None:
    rng = random.Random(981137)
    for _ in range(3000):
        phi = rng.randrange(1, 300)
        gq_y = rng.uniform(-1.0e4, 1.0e4)
        gq_2y = rng.uniform(-1.0e4, 1.0e4)
        g_y = rng.uniform(-1.0e4, 1.0e4)
        g_2y = rng.uniform(-1.0e4, 1.0e4)
        endpoint_difference = (gq_2y - gq_y) - (g_2y - g_y) / phi
        difference_of_errors = (gq_2y - g_2y / phi) - (gq_y - g_y / phi)
        close(endpoint_difference, difference_of_errors)


def test_scale_algebra() -> None:
    # Ignore harmless logarithms and Q/phi(Q); GA3 has Q exponent j/2-1.
    for modulus in (101, 1009, 10007, 100003):
        for j in range(1, 13):
            y = float(modulus) ** j
            direct = math.exp(-2 * j) * (y**0.5) / modulus
            exponent_form = math.exp(-2 * j) * float(modulus) ** (j / 2 - 1)
            close(direct, exponent_form)
            if j == 2:
                close(exponent_form, math.exp(-4))
            if j > 2:
                global checks
                checks += 1
                if exponent_form <= math.exp(-2 * j):
                    raise AssertionError("positive Q exponent was lost")

            # GA4 after the Y^{-1} source normalization.
            log_y = j * math.log(modulus)
            gs_direct = math.exp(-2 * j) * (y * log_y**3) / y
            gs_form = math.exp(-2 * j) * log_y**3
            close(gs_direct, gs_form)


def test_first_vs_second_moment() -> None:
    for rows in range(2, 1000):
        amplitude = 1.0 + rows / 101.0
        first = sum(((-1) ** q) * amplitude for q in range(1, rows + 1))
        second = rows * amplitude**2
        global checks
        checks += 2
        if abs(first) > amplitude + TOL:
            raise AssertionError("first moment bound failed")
        if second < rows:
            raise AssertionError("second moment did not grow")


if __name__ == "__main__":
    test_centering_decomposition()
    test_dyadic_differencing()
    test_scale_algebra()
    test_first_vs_second_moment()
    print(f"GRH multiple-average audit: {checks:,} checks passed")
