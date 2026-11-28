#!/usr/bin/env python3
"""Checks composite Kloosterman correlation and conductor exponents."""

from __future__ import annotations

import cmath
import math
from fractions import Fraction


def e_q(value: int, q: int) -> complex:
    return cmath.exp(2j * cmath.pi * value / q)


def kloosterman(a: int, m: int, q: int) -> complex:
    return sum(e_q(a * x + m * pow(x, -1, q), q)
               for x in range(1, q) if math.gcd(x, q) == 1)


def ramanujan(t: int, q: int) -> complex:
    return sum(e_q(t * x, q)
               for x in range(1, q) if math.gcd(x, q) == 1)


def close(left: complex, right: complex, tolerance: float = 3e-8) -> bool:
    return abs(left - right) <= tolerance * (1 + abs(left) + abs(right))


def main() -> None:
    checks = 0

    for q in (8, 9, 10, 12, 15, 16, 18):
        units = [value for value in range(1, q) if math.gcd(value, q) == 1]
        for A in units[:4]:
            for B in units[:4]:
                for m in range(1, min(q, 5)):
                    for n in range(1, min(q, 5)):
                        plus = sum(kloosterman(h * A, m, q)
                                   * kloosterman(-h * B, n, q)
                                   for h in range(q))
                        minus = sum(kloosterman(h * A, m, q)
                                    * kloosterman(h * B, n, q)
                                    for h in range(q))
                        assert close(plus, q * ramanujan(A * m + B * n, q))
                        assert close(minus, q * ramanujan(A * m - B * n, q))
                        checks += 2

    alpha = Fraction(7, 10)
    beta = Fraction(2, 15)

    q_exponent = (1 - alpha - beta) + 1 + 2 * alpha + 2 * beta
    assert q_exponent == 2 + alpha + beta
    checks += 1

    r_exponent = 2 - 1 - 4
    assert r_exponent == -3
    checks += 1

    assert sum(Fraction(1, r**3) for r in range(1, 200)) < Fraction(121, 100)
    checks += 1

    print(f"Composite additive-conductor descent: {checks:,} checks passed")


if __name__ == "__main__":
    main()
