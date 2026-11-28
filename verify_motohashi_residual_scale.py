#!/usr/bin/env python3
"""Verify the residual-scale Motohashi exponent and level geometry."""

from fractions import Fraction
from math import gcd


def is_squarefree(n: int) -> bool:
    p = 2
    while p * p <= n:
        if n % (p * p) == 0:
            return False
        p += 1
    return True


def main() -> None:
    checks = 0
    rho = Fraction(143, 277)
    h = rho - Fraction(1, 2)
    assert h == Fraction(9, 554)
    checks += 1
    assert h < Fraction(1, 22) < Fraction(1, 4)
    checks += 1

    # After scaling a dyadic critical coefficient by M^(-1/2), the two
    # terms in q^(1/2) M^2 (M+q^(1/4)) lose one power of M.
    first = Fraction(1, 2) + 2 * h
    second = Fraction(3, 4) + h
    assert first == Fraction(1, 2) + Fraction(9, 277)
    checks += 1
    assert second > first
    checks += 1
    saving = 1 - second
    assert saving == Fraction(259, 1108) > 0
    checks += 1
    assert 2 * h == Fraction(9, 277) < Fraction(1, 2)
    checks += 1
    assert rho < Fraction(3, 4)  # exactly the range H<q^(1/4)
    checks += 1
    assert rho > Fraction(1, 4)  # the original length X is not admissible
    checks += 1
    assert 2 * h < Fraction(1, 4)  # the grouped Poisson product is short
    checks += 1

    # Opening a squarefree polynomial and removing the gcd leaves coprime,
    # squarefree, comparable twist indices with level product at most M^2.
    for scale in range(2, 65):
        lo, hi = scale, 2 * scale
        for m1 in range(lo, hi):
            if not is_squarefree(m1):
                continue
            for m2 in range(lo, hi):
                if not is_squarefree(m2):
                    continue
                d = gcd(m1, m2)
                a, b = m1 // d, m2 // d
                assert gcd(a, b) == 1
                checks += 1
                assert is_squarefree(a) and is_squarefree(b)
                checks += 1
                assert a * b <= m1 * m2 < 4 * scale * scale
                checks += 1
                assert Fraction(1, 2) < Fraction(a, b) < 2
                checks += 1

    print(f"Motohashi residual scale verified: {checks} checks")


if __name__ == "__main__":
    main()
