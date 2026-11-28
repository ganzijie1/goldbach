#!/usr/bin/env python3
"""Exact exponent checks at the three-balanced Type-III point."""

from fractions import Fraction


def main():
    checks = 0
    m = Fraction(1, 3)
    n = Fraction(2, 3)
    theta = Fraction(7, 64)

    f0_first = (
        m / 2
        + (max(Fraction(1), m + n) + max(Fraction(1), 2 * n)) / 4
        - 1
        + min(1 - m, Fraction(1, 2)) / 4
    )
    f0_second_inner = max(
        2 * n - 2,
        n / 2 + m + max(Fraction(1), 2 * n) - Fraction(5, 2),
    )
    f0_second = f0_second_inner / 4
    assert f0_first == -Fraction(1, 8)
    assert f0_second == -Fraction(1, 8)
    checks += 2

    unequal_bad = (max(2 * m, 2 * n) - Fraction(6, 5)) / 6
    unequal_neutral = (
        max(2 * m, 2 * n) + m + n - Fraction(7, 3)
    ) / 6
    assert unequal_bad == Fraction(1, 45)
    assert unequal_neutral == 0
    checks += 2

    shifted = (
        (n - m) / 4 - Fraction(1, 4),
        (n - m) / 2 - Fraction(1, 2),
        -Fraction(1, 2) + 2 * theta,
    )
    assert shifted == (-Fraction(1, 6), -Fraction(1, 3), -Fraction(9, 32))
    assert max(shifted) == -Fraction(1, 6)
    checks += 2

    assert unequal_bad > 0 > max(shifted)
    checks += 1

    print(f"Type-III shifted-convolution gap: {checks:,} checks passed")


if __name__ == "__main__":
    main()
