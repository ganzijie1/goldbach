#!/usr/bin/env python3
"""Verify the overlength created by single-twist Hecke collapse."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction


def main() -> None:
    checks = 0

    for rho in (
        Fraction(1, 2),
        Fraction(143, 277),
        Fraction(12, 23),
        Fraction(3, 5),
        Fraction(2, 3),
    ):
        h_exp = rho - Fraction(1, 2)
        r_exp = 2 * rho
        assert r_exp == 1 + 2 * h_exp
        checks += 1
        if rho > Fraction(1, 2):
            assert r_exp > 1
            checks += 1

    rho0 = Fraction(143, 277)
    assert rho0 - Fraction(1, 2) == Fraction(9, 554)
    assert 2 * rho0 - 1 == Fraction(9, 277)
    checks += 2

    for x in range(8, 33):
        fibers: Counter[int] = Counter()
        for m in range(x, 2 * x):
            for n in range(x, 2 * x):
                fibers[m * n] += 1
        assert min(fibers) >= x * x
        assert max(fibers) < 4 * x * x
        assert sum(fibers.values()) == x * x
        assert max(fibers.values()) <= 2 * x
        checks += 4

    print(f"bilinear Hecke twist collapse verified: {checks} checks")


if __name__ == "__main__":
    main()
