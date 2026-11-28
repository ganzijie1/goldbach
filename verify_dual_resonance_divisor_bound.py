#!/usr/bin/env python3
"""Exact exponent and finite counting checks for the dual resonance."""

from __future__ import annotations

from fractions import Fraction
import math


def divisor_count(n: int) -> int:
    if n == 0:
        return 0
    n = abs(n)
    return sum(1 for d in range(1, int(math.sqrt(n)) + 1)
               if n % d == 0) * 2 - int(math.isqrt(n) ** 2 == n)


def main() -> None:
    checks = 0

    alpha = Fraction(7, 10)
    beta = Fraction(2, 15)
    prefactor = 1 - alpha - beta
    unrestricted = 2 * alpha + 2 * beta
    resonant = unrestricted - 1

    nonresonant_total = prefactor + 1 + unrestricted
    resonant_total = prefactor + 2 + resonant
    assert nonresonant_total == 2 + alpha + beta
    assert resonant_total == 2 + alpha + beta
    assert nonresonant_total < 3
    checks += 3

    assert 1 - Fraction(2, 15) == Fraction(13, 15)
    checks += 1

    # For fixed B,n,t, the number of positive (A,m) factorizations is
    # bounded by the full divisor count of tq-Bn.
    for q in (101, 211):
        for B in range(2, 9):
            for n in range(2, 9):
                for t in range(1, 20):
                    value = t * q - B * n
                    if value <= 0:
                        continue
                    factor_pairs = sum(1 for A in range(1, value + 1)
                                       if value % A == 0)
                    assert factor_pairs == divisor_count(value)
                    checks += 1

    print(f"Dual-resonance divisor bound: {checks:,} checks passed")


if __name__ == "__main__":
    main()
