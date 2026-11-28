#!/usr/bin/env python3
"""Checks for the GL(3) Casselman--Shalika interpolation identity."""

from __future__ import annotations

import cmath
import math


def complete_symmetric(roots: tuple[complex, ...], max_degree: int) -> list[complex]:
    coefficients = [0j] * (max_degree + 1)
    coefficients[0] = 1.0 + 0j
    for root in roots:
        updated = [0j] * (max_degree + 1)
        for degree in range(max_degree + 1):
            power = 1.0 + 0j
            for exponent in range(degree + 1):
                updated[degree] += coefficients[degree - exponent] * power
                power *= root
        coefficients = updated
    return coefficients


def polynomial_from_roots(roots: tuple[complex, ...]) -> list[complex]:
    coefficients = [1.0 + 0j]
    for root in roots:
        updated = [0j] * (len(coefficients) + 1)
        for degree, coefficient in enumerate(coefficients):
            updated[degree] += coefficient
            updated[degree + 1] -= root * coefficient
        coefficients = updated
    return coefficients


def divisor_count(n: int) -> int:
    answer = 1
    p = 2
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            exponent += 1
            n //= p
        answer *= exponent + 1
        p += 1
    if n > 1:
        answer *= 2
    return answer


def main() -> None:
    checks = 0
    worst = 0.0
    max_degree = 11

    # At alpha_i=1, CSI4 gives the exact A_2 dimension formula.
    trivial = (1.0 + 0j, 1.0 + 0j, 1.0 + 0j)
    h = complete_symmetric(trivial, max_degree)
    for a in range(max_degree + 1):
        for b in range(max_degree + 1):
            previous = h[a - 1] * h[b - 1] if a and b else 0j
            coefficient = h[a] * h[b] - previous
            dimension = (a + 1) * (b + 1) * (a + b + 2) // 2
            assert abs(coefficient - dimension) < 1e-10
            checks += 1

    for i in range(1, 18):
        for j in range(1, 14):
            theta_1 = 2 * math.pi * i / 37
            theta_2 = 2 * math.pi * j / 31
            roots = (
                cmath.exp(1j * theta_1),
                cmath.exp(1j * theta_2),
                cmath.exp(-1j * (theta_1 + theta_2)),
            )
            dual_roots = tuple(1 / root for root in roots)
            h_std = complete_symmetric(roots, max_degree)
            h_dual = complete_symmetric(dual_roots, max_degree)
            p_std = polynomial_from_roots(roots)
            p_dual = polynomial_from_roots(dual_roots)

            whittaker = {}
            for a in range(max_degree + 1):
                for b in range(max_degree + 1):
                    previous = (
                        h_std[a - 1] * h_dual[b - 1] if a and b else 0j
                    )
                    whittaker[a, b] = h_std[a] * h_dual[b] - previous

            for a in range(7):
                for b in range(7):
                    filtered = 0j
                    for da, coefficient_a in enumerate(p_std):
                        for db, coefficient_b in enumerate(p_dual):
                            if a >= da and b >= db:
                                filtered += (
                                    coefficient_a
                                    * coefficient_b
                                    * whittaker[a - da, b - db]
                                )
                    expected = 1.0 if (a, b) == (0, 0) else 0.0
                    if (a, b) == (1, 1):
                        expected = -1.0
                    error = abs(filtered - expected)
                    worst = max(worst, error)
                    assert error < 2e-9
                    checks += 1

    for m in range(1, 121):
        for n in range(1, 121):
            lifts = sum(1 for d in range(1, min(m, n) + 1) if m % d == n % d == 0)
            assert lifts == divisor_count(math.gcd(m, n))
            checks += 1

    print(
        "GL(3) Casselman--Shalika interpolation verified: "
        f"{checks:,} checks; worst filtered error={worst:.3e}"
    )


if __name__ == "__main__":
    main()
